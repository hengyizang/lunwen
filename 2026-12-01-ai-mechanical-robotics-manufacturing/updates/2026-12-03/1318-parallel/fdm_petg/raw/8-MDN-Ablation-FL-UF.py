# -*- coding: utf-8 -*-
"""
8-MDN-Ablation-FL-UF.py
─────────────────────────────────────────────────────────────────────────────
Filament-length ablation for the unified mixture density network: the same
pipeline as 7-MDN-UF.py except the FL feature is removed, isolating how
much point and interval performance depends on filament length. (FL is
deterministic given the print settings, so this tests whether the model
needs it as an explicit input.)
Reads Raw-Data-Set.xlsx from the working folder.

Validation: leave-one-group-out cross-validation grouped by Exp (111
folds, leave-one-experiment-out), with Optuna hyperparameter tuning inside
each fold. Prediction intervals target 90 % coverage (empirical quantiles
of mixture Monte Carlo samples). Completed folds are checkpointed, so an
interrupted run resumes automatically.

Outputs go to a separate folder (Ablation_FL_Output) so the full-feature
and no-FL runs compare side by side via their performance summaries and
out-of-fold predictions.
"""

import os
import copy
import threading
import warnings
import json
import pickle
import time
from pathlib import Path

import numpy as np
import pandas as pd

import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader

from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.preprocessing import OneHotEncoder, RobustScaler
from sklearn.compose import ColumnTransformer

import optuna
from optuna.samplers import TPESampler

try:
    from tqdm.auto import tqdm
except ImportError:
    # Minimal no-op fallback so the script still runs (with plain prints
    # only) if tqdm isn't installed.
    class tqdm:
        def __init__(self, *a, total=0, desc="", position=0, leave=True, **kw):
            self.total, self.n, self.desc = total, 0, desc
        def update(self, n=1):
            self.n += n
        def set_postfix_str(self, s): pass
        def set_postfix(self, *a, **kw): pass
        def close(self): pass
        def __enter__(self): return self
        def __exit__(self, *a): self.close()

warnings.filterwarnings("ignore")
optuna.logging.set_verbosity(optuna.logging.WARNING)


# ─────────────────────────────────────────────────────────────────────────────
# JSON encoder for numpy types
# ─────────────────────────────────────────────────────────────────────────────
class _NumpyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.integer):  return int(obj)
        if isinstance(obj, np.floating): return float(obj)
        if isinstance(obj, np.ndarray):  return obj.tolist()
        return super().default(obj)


# ─────────────────────────────────────────────────────────────────────────────
# User settings
# ─────────────────────────────────────────────────────────────────────────────
RANDOM_STATE    = 42
COVERAGE        = 0.90
ALPHA_LO        = (1 - COVERAGE) / 2       # 0.05
ALPHA_HI        = 1 - (1 - COVERAGE) / 2   # 0.95

N_TRIALS        = 50     # Optuna trials per outer fold
N_INNER_SPLITS  = 5      # inner GroupKFold splits for Optuna
TRAIN_EPOCHS    = 500    # maximum epochs per model fit

# ── Parallelism (threading, matching Script 3's pattern) ─────────────────────
MAX_FOLD_THREADS       = max(1, (os.cpu_count() or 2) - 1)  # concurrent fold threads
CPU_THREADS_PER_WORKER = 2                                    # torch intra-op per thread

# MDN-specific
MDN_N_SAMPLES   = 5_000  # MC samples for empirical PI construction

# Early stopping
EARLY_STOP_PATIENCE  = 30
EARLY_STOP_MIN_DELTA = 1e-4

# Feature importance
N_PERM_REPEATS  = 30

np.random.seed(RANDOM_STATE)
torch.manual_seed(RANDOM_STATE)


# ─────────────────────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────────────────────
script_dir   = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE    = "Raw-Data-Set.xlsx"
OUTPUT_DIR   = Path("Ablation_FL_Output")   # ablation test: FL removed from features
CKPT_DIR     = OUTPUT_DIR / "checkpoints"
OUTPUT_DIR.mkdir(exist_ok=True)
CKPT_DIR.mkdir(exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
# Column constants
# ─────────────────────────────────────────────────────────────────────────────
TARGET_COL = 'UTS'
GROUP_COL  = 'Exp'
OR_COL     = 'OR'   # kept as a feature (OHE), NOT used to split models

# ── Fixed feature specification (matches 3-Stage1-MDN.py) ────────────────────
# Categorical input features → OneHotEncoded. Unlike Stage-1 (where OR is used
# only to split the data and is never a model input), the Unified model keeps
# OR as an additional categorical feature.
CAT_FEATURES = [OR_COL, 'SP', 'IP']

# Numeric input features → RobustScaled.
# ABLATION: FL removed from this list on purpose (ablation test — the
# full-feature version keeps FL; see 5-Stage3-MDN-Unified-Threaded.py).
NUM_FEATURES = ['NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS']

# All model input features, explicitly enumerated. Any other columns present
# in the data file (extra/unexpected columns) are ignored — this is the
# guard rail that was missing before.
ALL_FEATURES = CAT_FEATURES + NUM_FEATURES


# ─────────────────────────────────────────────────────────────────────────────
# 1. Load data
# ─────────────────────────────────────────────────────────────────────────────
def load_data():
    """
    Load the full dataset.  OR is kept as a regular feature column — it will
    be one-hot encoded by the preprocessor, not used to partition the data.

    Feature selection is fixed and explicit (matches 3-Stage1-MDN.py, minus
    FL for this ablation test): only TARGET_COL, GROUP_COL and ALL_FEATURES
    are required/used. FL is intentionally excluded from ALL_FEATURES here
    (see NUM_FEATURES), so it is treated as an "extra column" and ignored
    even though it is present in the raw data file. Any other columns
    present in the data file are likewise ignored, and missing required
    columns raise a clear error instead of silently leaking extra columns
    into the model as features.
    """
    df = pd.read_excel(DATA_FILE)

    # Validate required columns
    required_cols = [TARGET_COL, GROUP_COL] + ALL_FEATURES
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns in data file: {missing}")

    feature_cols = list(ALL_FEATURES)               # fixed set, explicit order
    X_all  = df[feature_cols].reset_index(drop=True)
    y_all  = df[TARGET_COL].reset_index(drop=True)
    groups = df[GROUP_COL].reset_index(drop=True).values

    extra_cols = [c for c in df.columns
                  if c not in required_cols]
    if extra_cols:
        print(f"[NOTE] Ignoring extra columns not in the fixed feature "
              f"spec: {extra_cols}")

    return df, X_all, y_all, groups, feature_cols


# ─────────────────────────────────────────────────────────────────────────────
# 2. Interval metrics
# ─────────────────────────────────────────────────────────────────────────────
def picp(y_true, y_lo, y_hi):
    return float(((y_true >= y_lo) & (y_true <= y_hi)).mean())

def mwip(y_lo, y_hi):
    return float(np.mean(y_hi - y_lo))

def interval_score(y_true, y_lo, y_hi, alpha=1 - COVERAGE):
    width  = y_hi - y_lo
    pen_lo = (2 / alpha) * np.maximum(0, y_lo - y_true)
    pen_hi = (2 / alpha) * np.maximum(0, y_true - y_hi)
    return float(np.mean(width + pen_lo + pen_hi))

def pinball_loss(y_true, y_pred, q):
    err = y_true - y_pred
    return float(np.mean(np.where(err >= 0, q * err, (q - 1) * err)))

def compute_metrics(y_true, y_lo, y_hi):
    return {
        'PICP'          : picp(y_true, y_lo, y_hi),
        'MWIP'          : mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo'    : pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi'    : pinball_loss(y_true, y_hi, ALPHA_HI),
    }


# ─────────────────────────────────────────────────────────────────────────────
# 3. Build preprocessor
#    OR_COL is treated as a categorical feature alongside SP and IP.
# ─────────────────────────────────────────────────────────────────────────────
def build_preprocessor(X: pd.DataFrame):
    """
    OR is one-hot encoded (with drop='first') alongside SP and IP.
    All remaining columns are passed through as numeric and scaled separately.

    Uses the fixed CAT_FEATURES / NUM_FEATURES spec (matches 3-Stage1-MDN.py)
    rather than inferring categorical/numeric columns from whatever happens
    to be in X, so behavior is stable even if X's column set changes.
    """
    CAT_COLS = [c for c in CAT_FEATURES if c in X.columns]
    NUM_COLS = [c for c in NUM_FEATURES if c in X.columns]
    pre = ColumnTransformer(
        transformers=[
            ('ohe', OneHotEncoder(
                sparse_output=False,
                handle_unknown='ignore',
                drop='first',
            ), CAT_COLS),
            ('num', 'passthrough', NUM_COLS),
        ],
        remainder='drop',
    )
    return pre, CAT_COLS, NUM_COLS


# ─────────────────────────────────────────────────────────────────────────────
# 4. Dataset
# ─────────────────────────────────────────────────────────────────────────────
class UTSDataset(Dataset):
    def __init__(self, X, y):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32).view(-1, 1)
    def __len__(self):          return len(self.X)
    def __getitem__(self, idx): return self.X[idx], self.y[idx]


# ─────────────────────────────────────────────────────────────────────────────
# 5. Mixture Density Network
# ─────────────────────────────────────────────────────────────────────────────
class MixtureDensityNetwork(nn.Module):
    """
    Feed-forward MDN:
      • backbone   : Linear → ReLU → Dropout (repeated per hidden layer)
      • pi_head    : mixture weights (softmax → K values summing to 1)
      • mu_head    : mixture means   (K unconstrained values)
      • sigma_head : mixture std devs (softplus → K strictly positive values)

    Forward returns (pi, mu, sigma), each of shape (batch, K).
    """
    def __init__(self, input_dim, hidden_dims, dropout_rate, n_components):
        super().__init__()
        self.n_components = n_components
        layers, in_dim = [], input_dim
        for h_dim in hidden_dims:
            layers += [nn.Linear(in_dim, h_dim), nn.ReLU(), nn.Dropout(dropout_rate)]
            in_dim = h_dim
        self.backbone   = nn.Sequential(*layers)
        self.pi_head    = nn.Linear(in_dim, n_components)
        self.mu_head    = nn.Linear(in_dim, n_components)
        self.sigma_head = nn.Linear(in_dim, n_components)

    def forward(self, x):
        h     = self.backbone(x)
        pi    = F.softmax(self.pi_head(h),   dim=-1)          # (B, K)
        mu    = self.mu_head(h)                                # (B, K)
        sigma = F.softplus(self.sigma_head(h)) + 1e-6         # (B, K) > 0
        return pi, mu, sigma


def mdn_nll_loss(pi, mu, sigma, y):
    """
    Negative log-likelihood for a Gaussian mixture.
    Computed via log-sum-exp for numerical stability.

    pi, mu, sigma : (B, K)
    y             : (B, 1)
    Returns scalar mean NLL.
    """
    y         = y.expand_as(mu)
    log_gauss = (-0.5 * ((y - mu) / sigma) ** 2
                 - torch.log(sigma)
                 - 0.5 * np.log(2 * np.pi))
    log_mix   = torch.log(pi + 1e-8) + log_gauss   # (B, K)
    return -torch.logsumexp(log_mix, dim=-1).mean()


# ─────────────────────────────────────────────────────────────────────────────
# 6. Train one MDN
# ─────────────────────────────────────────────────────────────────────────────
def train_model(X_tr_arr, y_tr_arr, X_va_arr, y_va_arr,
                params, seed=RANDOM_STATE, early_stopping=True,
                show_progress=False, progress_desc=None, progress_position=0):
    """
    Train a MixtureDensityNetwork on numpy arrays (already scaled).

    Early stopping
    ──────────────
    When early_stopping=True, halts if val NLL does not improve by
    EARLY_STOP_MIN_DELTA for EARLY_STOP_PATIENCE consecutive epochs.
    Best-epoch weights are restored before returning.

    Set early_stopping=False for the final all-data refit.

    Progress display
    ─────────────────
    When show_progress=True, an epoch-level tqdm bar is shown (val NLL,
    best NLL-so-far and patience counter in the postfix). Intended for the
    single-threaded final refit — leave False for per-fold training inside
    worker threads, where a per-fold Optuna-trial bar already covers it.

    Returns
    ───────
    model   : trained MDN (eval mode, best-epoch weights restored)
    val_nll : validation NLL at best (or final) epoch
    """
    hidden_dims  = [params[f"n_units_l{i}"] for i in range(params["n_layers"])]
    n_components = params["n_components"]

    torch.manual_seed(seed)

    loader = DataLoader(
        UTSDataset(X_tr_arr, y_tr_arr),
        batch_size=params['batch_size'],
        shuffle=True,
    )
    model = MixtureDensityNetwork(
        X_tr_arr.shape[1], hidden_dims,
        params['dropout'], n_components)
    optimizer = optim.Adam(model.parameters(),
                           lr=params['lr'], weight_decay=params['wd'])

    vx = torch.tensor(X_va_arr, dtype=torch.float32)
    vy = torch.tensor(y_va_arr, dtype=torch.float32).view(-1, 1)

    best_val_nll     = float('inf')
    best_weights     = None
    patience_counter = 0

    epoch_pbar = None
    if show_progress:
        epoch_pbar = tqdm(
            total=TRAIN_EPOCHS,
            desc=progress_desc or "Training epochs",
            position=progress_position,
            leave=True,
            ncols=110,
        )

    epoch_ran = 0
    for _ in range(TRAIN_EPOCHS):
        epoch_ran += 1
        # ── Training step ──────────────────────────────────────────────────
        model.train()
        for bx, by in loader:
            optimizer.zero_grad()
            pi, mu, sigma = model(bx)
            loss = mdn_nll_loss(pi, mu, sigma, by)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()

        # ── Validation NLL ─────────────────────────────────────────────────
        model.eval()
        with torch.no_grad():
            pi_v, mu_v, sigma_v = model(vx)
            val_nll = mdn_nll_loss(pi_v, mu_v, sigma_v, vy).item()

        # ── Early stopping ─────────────────────────────────────────────────
        improved = False
        if early_stopping:
            if val_nll < best_val_nll - EARLY_STOP_MIN_DELTA:
                best_val_nll     = val_nll
                best_weights     = copy.deepcopy(model.state_dict())
                patience_counter = 0
                improved         = True
            else:
                patience_counter += 1
        else:
            if val_nll < best_val_nll:
                best_val_nll = val_nll
                improved     = True

        if epoch_pbar is not None:
            epoch_pbar.set_postfix_str(
                f"val_nll={val_nll:.4f}  best={best_val_nll:.4f}"
                + (f"  patience={patience_counter}/{EARLY_STOP_PATIENCE}"
                   if early_stopping else "")
                + ("  ↓" if improved else "")
            )
            epoch_pbar.update(1)

        if early_stopping and patience_counter >= EARLY_STOP_PATIENCE:
            break

    if epoch_pbar is not None:
        epoch_pbar.close()

    if early_stopping and best_weights is not None:
        model.load_state_dict(best_weights)

    model.eval()
    return model, best_val_nll


# ─────────────────────────────────────────────────────────────────────────────
# 7. MDN prediction helpers
# ─────────────────────────────────────────────────────────────────────────────
def predict_mixture_params(model, X_arr):
    """Returns (pi, mu, sigma) as numpy arrays, each shape (N, K)."""
    model.eval()
    with torch.no_grad():
        pi, mu, sigma = model(torch.tensor(X_arr, dtype=torch.float32))
    return pi.numpy(), mu.numpy(), sigma.numpy()


def predict_intervals(model, X_arr, n_samples=MDN_N_SAMPLES, rng=None):
    """
    Derives prediction intervals via Monte-Carlo sampling from the mixture.

    For each input x_i:
      1. Sample component index k ~ Categorical(π_i)
      2. Draw y ~ N(μ_{i,k}, σ_{i,k})
    Then use empirical ALPHA_LO / ALPHA_HI quantiles as interval bounds.

    Returns
    ───────
    mu_mix : mixture mean  (N,)
    y_lo   : lower PI bound (N,)
    y_hi   : upper PI bound (N,)
    """
    if rng is None:
        rng = np.random.default_rng(RANDOM_STATE)

    pi_np, mu_np, sigma_np = predict_mixture_params(model, X_arr)
    N, K = pi_np.shape

    mu_mix   = (pi_np * mu_np).sum(axis=1)

    comp_idx  = np.array([rng.choice(K, size=n_samples, p=pi_np[i]) for i in range(N)])
    mu_sel    = mu_np[np.arange(N)[:, None], comp_idx]
    sigma_sel = sigma_np[np.arange(N)[:, None], comp_idx]
    samples   = rng.standard_normal((N, n_samples)) * sigma_sel + mu_sel

    y_lo = np.quantile(samples, ALPHA_LO, axis=1)
    y_hi = np.quantile(samples, ALPHA_HI, axis=1)
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)
    return mu_mix, y_lo, y_hi


# ─────────────────────────────────────────────────────────────────────────────
# 8. Permutation feature importance
# ─────────────────────────────────────────────────────────────────────────────
def compute_permutation_importance(model, X_arr, y_arr, feature_names,
                                   n_repeats=N_PERM_REPEATS, rng_seed=RANDOM_STATE):
    """
    Model-agnostic permutation importance for MixtureDensityNetwork.

    Algorithm
    ─────────
    1. Compute baseline MSE of µ_mix on the full dataset.
    2. For each feature j:
         For repeat r in 1..n_repeats:
           - Shuffle column j in a copy of X_arr.
           - Predict µ_mix with the shuffled input.
           - Compute permuted MSE.
         importance_j = mean(permuted_MSE − baseline_MSE)
    3. Normalise to [0, 1] by dividing by the range of importance values.
    """
    rng = np.random.default_rng(rng_seed)
    model.eval()
    pi_b, mu_b, _ = predict_mixture_params(model, X_arr)
    mu_mix_base   = (pi_b * mu_b).sum(axis=1)
    baseline_mse  = float(np.mean((y_arr - mu_mix_base) ** 2))

    importances, importances_std = [], []
    feat_pbar = tqdm(total=X_arr.shape[1], desc="Permutation importance", ncols=110)
    for j in range(X_arr.shape[1]):
        repeat_scores = []
        for _ in range(n_repeats):
            X_perm       = X_arr.copy()
            perm_idx     = rng.permutation(len(X_perm))
            X_perm[:, j] = X_perm[perm_idx, j]
            pi_p, mu_p, _ = predict_mixture_params(model, X_perm)
            mu_mix_p       = (pi_p * mu_p).sum(axis=1)
            repeat_scores.append(float(np.mean((y_arr - mu_mix_p) ** 2)))
        delta = np.array(repeat_scores) - baseline_mse
        importances.append(float(np.mean(delta)))
        importances_std.append(float(np.std(delta)))
        feat_pbar.set_postfix_str(f"{feature_names[j]}: ΔMSE={importances[-1]:+.4f}")
        feat_pbar.update(1)
    feat_pbar.close()

    imp_arr  = np.array(importances)
    imp_norm = (imp_arr - imp_arr.min()) / (imp_arr.max() - imp_arr.min() + 1e-12)
    df_imp = pd.DataFrame({
        'feature'        : feature_names,
        'importance'     : imp_arr,
        'importance_std' : importances_std,
        'importance_norm': imp_norm,
    }).sort_values('importance', ascending=False).reset_index(drop=True)
    df_imp['rank'] = range(1, len(df_imp) + 1)
    return df_imp


# ─────────────────────────────────────────────────────────────────────────────
# 9. Inner CV objective for Optuna
# ─────────────────────────────────────────────────────────────────────────────
def inner_cv_objective(params, X_tr_enc, y_tr, groups_tr,
                       num_col_indices, fold_seed):
    """
    GroupKFold CV on the LOGO training fold to tune MDN hyperparameters.
    Returns mean interval score across inner folds (lower = better).
    """
    gkf    = GroupKFold(n_splits=min(N_INNER_SPLITS, len(np.unique(groups_tr))))
    scores = []
    for split_seed, (in_tr_idx, in_val_idx) in enumerate(
            gkf.split(X_tr_enc, y_tr, groups=groups_tr)):
        X_in_tr = X_tr_enc[in_tr_idx].copy()
        X_in_va = X_tr_enc[in_val_idx].copy()
        y_in_tr = y_tr[in_tr_idx]
        y_in_va = y_tr[in_val_idx]
        if num_col_indices:
            sc = RobustScaler()
            X_in_tr[:, num_col_indices] = sc.fit_transform(X_in_tr[:, num_col_indices])
            X_in_va[:, num_col_indices] = sc.transform(X_in_va[:, num_col_indices])
        model, _ = train_model(
            X_in_tr, y_in_tr, X_in_va, y_in_va,
            params, seed=fold_seed + split_seed,
        )
        rng = np.random.default_rng(fold_seed + split_seed)
        _, y_lo, y_hi = predict_intervals(model, X_in_va, rng=rng)
        scores.append(interval_score(y_in_va, y_lo, y_hi))
    return float(np.mean(scores))


# ─────────────────────────────────────────────────────────────────────────────
# 10. Checkpoint helpers
# ─────────────────────────────────────────────────────────────────────────────
def _ckpt_path(fold_idx: int, held_out_group) -> Path:
    return CKPT_DIR / f"fold_{fold_idx:03d}_Exp{held_out_group}.pkl"


def _save_checkpoint(fold_idx, held_out_group, oof_records, fold_metric,
                     best_params, model):
    """Atomically persist fold results + model weights to a pickle file."""
    payload = {
        'fold_idx'       : fold_idx,
        'held_out_group' : held_out_group,
        'oof_records'    : oof_records,
        'fold_metric'    : fold_metric,
        'best_params'    : best_params,
        'model_state'    : model.state_dict(),
    }
    path = _ckpt_path(fold_idx, held_out_group)
    tmp  = path.with_suffix('.tmp')
    with open(tmp, 'wb') as f:
        pickle.dump(payload, f)
    tmp.replace(path)    # atomic overwrite — works on POSIX *and* Windows,
                          # unlike Path.rename() which raises on Windows if
                          # the destination already exists.


def _load_checkpoint(fold_idx, held_out_group):
    path = _ckpt_path(fold_idx, held_out_group)
    if path.exists():
        with open(path, 'rb') as f:
            return pickle.load(f)
    return None


# ─────────────────────────────────────────────────────────────────────────────
# 11. Per-fold worker — runs in its own thread
#     Mirrors train_or_group() from Script 3, adapted for per-fold rather than
#     per-OR-group execution.
# ─────────────────────────────────────────────────────────────────────────────
def run_fold_thread(fold_idx: int,
                    tr_idx: np.ndarray,
                    te_idx: np.ndarray,
                    X_all: pd.DataFrame,
                    y_all_values: np.ndarray,
                    groups: np.ndarray,
                    held_out_group,
                    results_store: dict,
                    print_lock: threading.Lock,
                    semaphore: threading.Semaphore,
                    n_groups: int,
                    overall_pbar=None,
                    timing_store: dict = None) -> None:
    """
    Full LOGO processing for a single fold, executed inside a threading.Thread.

    CPU pinning
    ───────────
    torch.set_num_threads(CPU_THREADS_PER_WORKER) is called at the very start
    so every PyTorch op in this thread uses exactly CPU_THREADS_PER_WORKER
    intra-op threads.  OMP/MKL env vars are set for the same reason.

    Semaphore
    ─────────
    A threading.Semaphore(MAX_FOLD_THREADS) is acquired on entry and released
    on exit, limiting the number of folds that run concurrently.
    """
    with semaphore:
        # ── Pin CPU threads (mirrors Script 3's train_or_group) ────────────
        torch.set_num_threads(CPU_THREADS_PER_WORKER)
        os.environ["OMP_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
        os.environ["MKL_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
        os.environ["OPENBLAS_NUM_THREADS"] = str(CPU_THREADS_PER_WORKER)

        try:
            _run_fold_body(
                fold_idx, tr_idx, te_idx, X_all, y_all_values, groups,
                held_out_group, results_store, print_lock, n_groups,
                overall_pbar, timing_store,
            )
        except Exception as exc:
            import traceback
            with print_lock:
                print(f"  ✗ Fold {fold_idx+1:2d}/{n_groups}  (Exp={held_out_group})"
                      f"  FAILED — no checkpoint written for this fold: {exc}")
                traceback.print_exc()
            results_store[fold_idx] = {
                'fold_idx'      : fold_idx,
                'held_out_group': held_out_group,
                'error'         : str(exc),
            }
            if overall_pbar is not None:
                overall_pbar.set_postfix_str(f"FAILED: Exp={held_out_group}")
                overall_pbar.update(1)


def _run_fold_body(fold_idx, tr_idx, te_idx, X_all, y_all_values, groups,
                   held_out_group, results_store, print_lock, n_groups,
                   overall_pbar, timing_store):
    """The actual per-fold work, called inside a try/except by run_fold_thread
    so an exception here is caught, logged clearly, and recorded as a failed
    fold instead of silently vanishing (the default behavior of an unhandled
    exception in a threading.Thread target)."""
    # ── Check checkpoint ───────────────────────────────────────────────
    ckpt = _load_checkpoint(fold_idx, held_out_group)
    if ckpt is not None:
        results_store[fold_idx] = {
            'fold_idx'       : fold_idx,
            'held_out_group' : held_out_group,
            'oof_records'    : ckpt['oof_records'],
            'fold_metric'    : ckpt['fold_metric'],
            'best_params'    : ckpt['best_params'],
            'from_checkpoint': True,
        }
        with print_lock:
            fm = ckpt['fold_metric']
            print(f"  ↻ Fold {fold_idx+1:2d}/{n_groups}"
                  f"  (Exp={held_out_group})"
                  f"  PICP={fm['PICP']:.3f}"
                  f"  IS={fm['Interval_Score']:.2f}"
                  f"  [from checkpoint]")
            if overall_pbar is not None:
                overall_pbar.set_postfix_str(f"last: Exp={held_out_group} (cached)")
                overall_pbar.update(1)
        return

    t0 = time.time()
    fold_slot = (fold_idx % MAX_FOLD_THREADS) + 1   # tqdm bar row for this fold

    with print_lock:
        print(f"  ▶ Fold {fold_idx+1:2d}/{n_groups}  (Exp={held_out_group})"
              f"  started — tuning {N_TRIALS} Optuna trial(s) on this thread ...")

    # ── Slice train / test ─────────────────────────────────────────────
    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all_values[tr_idx]
    y_te     = y_all_values[te_idx]
    grp_tr   = groups[tr_idx]

    # ── Preprocess (fit on train fold only) ───────────────────────────
    pre, CAT_COLS, NUM_COLS = build_preprocessor(X_tr_raw)
    X_tr_enc = pre.fit_transform(X_tr_raw).astype(np.float64)
    X_te_enc = pre.transform(X_te_raw).astype(np.float64)

    n_ohe_cols      = X_tr_enc.shape[1] - len(NUM_COLS)
    num_col_indices = list(range(n_ohe_cols, X_tr_enc.shape[1]))

    # ── Scale numeric portion on outer training fold ───────────────────
    outer_scaler = RobustScaler()
    X_tr_scaled  = X_tr_enc.copy()
    X_te_scaled  = X_te_enc.copy()
    if num_col_indices:
        X_tr_scaled[:, num_col_indices] = outer_scaler.fit_transform(
            X_tr_enc[:, num_col_indices])
        X_te_scaled[:, num_col_indices] = outer_scaler.transform(
            X_te_enc[:, num_col_indices])

    # ── Inner Optuna tuning ───────────────────────────────────────────
    def optuna_obj(trial):
        n_layers     = trial.suggest_int("n_layers",     1, 3)
        n_components = trial.suggest_int("n_components", 2, 6)
        hidden_dims  = [trial.suggest_int(f"n_units_l{i}", 16, 128, step=16)
                        for i in range(n_layers)]
        p = {
            'n_layers'    : n_layers,
            'n_components': n_components,
            'dropout'     : trial.suggest_float("dropout",    0.0,  0.4),
            'lr'          : trial.suggest_float("lr",         1e-4, 1e-2, log=True),
            'wd'          : trial.suggest_float("wd",         1e-5, 1e-2, log=True),
            'batch_size'  : trial.suggest_categorical("batch_size", [8, 16, 32]),
        }
        for i in range(n_layers):
            p[f"n_units_l{i}"] = hidden_dims[i]
        return inner_cv_objective(
            p, X_tr_scaled, y_tr, grp_tr,
            num_col_indices=[],          # already scaled at outer level
            fold_seed=RANDOM_STATE + fold_idx * 1000,
        )

    # Each fold gets its OWN sqlite file (not one shared db) so concurrent
    # fold-threads never contend for the same sqlite file/lock — trials
    # within a fold are already sequential (single-threaded study.optimize).
    # Because trials are persisted to disk as they complete, an interrupted
    # run resumes mid-fold too, not just at fold boundaries.
    study_db = OUTPUT_DIR / f"optuna_fold{fold_idx:03d}.db"
    study = optuna.create_study(
        direction='minimize',
        sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
        study_name=f"unified_fold{fold_idx}",
        storage=f"sqlite:///{study_db.resolve()}",
        load_if_exists=True,   # resume trials already recorded for this fold
    )
    n_done      = len(study.trials)
    n_remaining = max(0, N_TRIALS - n_done)
    if n_done:
        with print_lock:
            print(f"    ↻ Fold {fold_idx+1:2d}/{n_groups}  (Exp={held_out_group})"
                  f"  resuming Optuna study — {n_done}/{N_TRIALS} trial(s)"
                  f" already recorded, {n_remaining} to go")

    trial_pbar = tqdm(
        total=N_TRIALS,
        desc=f"Fold {fold_idx+1:2d}/{n_groups} (Exp={held_out_group}) Optuna",
        position=fold_slot,
        leave=False,
        ncols=110,
    )
    trial_pbar.update(n_done)

    def _optuna_progress_cb(study, trial):
        best = study.best_value if study.best_trial is not None else float('nan')
        trial_pbar.set_postfix_str(f"trial={trial.number+1}/{N_TRIALS}  best_IS={best:.3f}")
        trial_pbar.update(1)

    if n_remaining > 0:
        study.optimize(optuna_obj, n_trials=n_remaining, show_progress_bar=False,
                       callbacks=[_optuna_progress_cb])
    trial_pbar.close()
    best_p = study.best_params

    n_layers = best_p['n_layers']
    for i in range(n_layers):
        key = f"n_units_l{i}"
        if key not in best_p:
            best_p[key] = study.best_trial.params[key]

    # ── Train fold model with best params ─────────────────────────────
    with print_lock:
        print(f"    … Fold {fold_idx+1:2d}/{n_groups}  (Exp={held_out_group})"
              f"  best params found — training final fold model"
              f"  (K={best_p['n_components']}, layers={best_p['n_layers']}) ...")

    model, fold_nll = train_model(
        X_tr_scaled, y_tr,
        X_te_scaled, y_te,
        best_p,
        seed=RANDOM_STATE + fold_idx,
        show_progress=True,
        progress_desc=f"Fold {fold_idx+1:2d}/{n_groups} (Exp={held_out_group}) epochs",
        progress_position=fold_slot,
    )

    rng = np.random.default_rng(RANDOM_STATE + fold_idx)
    mu_te, y_lo, y_hi = predict_intervals(model, X_te_scaled, rng=rng)

    # ── Collect OOF predictions ───────────────────────────────────────
    oof_records = []
    for i, orig_idx in enumerate(te_idx):
        oof_records.append({
            'orig_idx'      : int(orig_idx),
            'Exp_group'     : held_out_group,
            'OR'            : X_all.iloc[orig_idx][OR_COL],
            'y_true'        : float(y_te[i]),
            'y_pred_mu'     : float(mu_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        })

    fm = compute_metrics(y_te, y_lo, y_hi)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))
    fm['val_nll']     = float(fold_nll)
    fm['elapsed_s']   = round(time.time() - t0, 1)

    # ── Save checkpoint (atomic write — safe across threads) ──────────
    _save_checkpoint(fold_idx, held_out_group, oof_records, fm, best_p, model)

    results_store[fold_idx] = {
        'fold_idx'       : fold_idx,
        'held_out_group' : held_out_group,
        'oof_records'    : oof_records,
        'fold_metric'    : fm,
        'best_params'    : best_p,
        'from_checkpoint': False,
    }

    with print_lock:
        tag = f"⏱ {fm['elapsed_s']}s"
        print(f"  ✓ Fold {fold_idx+1:2d}/{n_groups}"
              f"  (Exp={held_out_group})"
              f"  PICP={fm['PICP']:.3f}"
              f"  IS={fm['Interval_Score']:.2f}"
              f"  NLL={fold_nll:.4f}"
              f"  K={best_p['n_components']}"
              f"  [{tag}]")
        if timing_store is not None:
            timing_store[fold_idx] = fm['elapsed_s']
            done_times = list(timing_store.values())
            avg_s      = sum(done_times) / len(done_times)
            remaining  = n_groups - len(done_times)
            eta_s      = avg_s * remaining / max(1, MAX_FOLD_THREADS)
            print(f"      avg/fold≈{avg_s:.1f}s   "
                  f"remaining≈{remaining} fold(s)   "
                  f"rough ETA≈{eta_s/60:.1f} min")
        if overall_pbar is not None:
            overall_pbar.set_postfix_str(f"last: Exp={held_out_group}")
            overall_pbar.update(1)


# ─────────────────────────────────────────────────────────────────────────────
# 12. Main entry point
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == '__main__':

    # ── Load data ──────────────────────────────────────────────────────────
    df, X_all, y_all, groups, feature_cols = load_data()
    n_groups = len(np.unique(groups))

    print(f"Dataset : {len(y_all)} rows, {n_groups} Exp groups")
    print(f"Features ({len(feature_cols)}): {feature_cols}  [ABLATION: FL excluded]")
    print(f"  Categorical  : {CAT_FEATURES}  → OneHotEncoded (drop='first')")
    print(f"  Numeric      : {NUM_FEATURES}  → RobustScaler")
    print(f"OR categories: {sorted(df[OR_COL].unique())}  "
          f"← encoded as OHE feature, NOT used to split models")
    print(f"\n{'='*60}")
    print("Unified MDN — Ablation test (FL removed) — LOGO cross-validation (threaded)")
    print(f"Parallelism : threading, up to {MAX_FOLD_THREADS} concurrent fold thread(s)")
    print(f"              {CPU_THREADS_PER_WORKER} torch intra-op thread(s) per fold thread")
    print(f"Checkpoints : {CKPT_DIR.resolve()}/")
    print(f"Outer CV    : LeaveOneGroupOut  ({n_groups} folds)")
    print(f"Inner CV    : GroupKFold(k={N_INNER_SPLITS})")
    print(f"Optuna      : {N_TRIALS} trials per fold")
    print(f"Coverage    : {COVERAGE*100:.0f}%  (MC PI via {MDN_N_SAMPLES:,} samples)")
    print(f"Early stop  : patience={EARLY_STOP_PATIENCE}, "
          f"min_delta={EARLY_STOP_MIN_DELTA}")
    print('='*60)

    # ── Build fold list ────────────────────────────────────────────────────
    logo      = LeaveOneGroupOut()
    fold_list = []
    for fold_idx, (tr_idx, te_idx) in enumerate(
            logo.split(X_all, y_all, groups=groups)):
        held_out = np.unique(groups[te_idx])[0]
        fold_list.append((fold_idx, tr_idx, te_idx, held_out))

    # ── Report cached folds ────────────────────────────────────────────────
    n_cached = sum(
        1 for fold_idx, _, __, held_out in fold_list
        if _ckpt_path(fold_idx, held_out).exists()
    )
    if n_cached:
        print(f"  ↻ {n_cached}/{n_groups} fold(s) found in checkpoints — will be skipped.\n")

    # ── Limit global inter-op threads (intra-op set per thread) ───────────
    torch.set_num_interop_threads(1)

    # ── Launch fold threads ────────────────────────────────────────────────
    #    A Semaphore caps the number of concurrently running fold threads at
    #    MAX_FOLD_THREADS, preventing memory/CPU oversubscription while still
    #    starting all threads upfront (matching Script 3's style of launching
    #    all threads then joining them).
    results_store = {}                               # fold_idx → result dict
    timing_store  = {}                               # fold_idx → elapsed_s (freshly trained only)
    print_lock    = threading.Lock()
    semaphore     = threading.Semaphore(MAX_FOLD_THREADS)
    threads       = []

    # ── Overall progress bar (position 0; per-fold bars use rows 1..N) ──────
    overall_pbar = tqdm(
        total=n_groups,
        desc="Overall LOGO folds",
        position=0,
        leave=True,
        ncols=110,
    )
    for fold_idx, tr_idx, te_idx, held_out in fold_list:
        t = threading.Thread(
            target=run_fold_thread,
            args=(
                fold_idx, tr_idx, te_idx,
                X_all, y_all.values, groups, held_out,
                results_store, print_lock, semaphore, n_groups,
                overall_pbar, timing_store,
            ),
            name=f"Thread-Fold{fold_idx:03d}-Exp{held_out}",
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    overall_pbar.close()
    print(f"\nAll {n_groups} LOGO fold(s) complete "
          f"({n_cached} from checkpoint, {n_groups - n_cached} freshly trained).")

    # ── Verify every fold actually succeeded ────────────────────────────────
    # A fold that raised inside _run_fold_body is caught in run_fold_thread and
    # recorded with an 'error' key instead of real results — surface that
    # loudly here rather than silently aggregating metrics over fewer folds.
    failed = {fi: r['error'] for fi, r in results_store.items() if 'error' in r}
    missing = [fi for fi, *_ in fold_list if fi not in results_store]
    if failed or missing:
        print(f"\n{'!'*60}")
        print("STOPPING — not all LOGO folds completed successfully:")
        for fi, err in failed.items():
            held = next(h for i, _, __, h in fold_list if i == fi)
            print(f"  ✗ Fold {fi+1}/{n_groups} (Exp={held}): {err}")
        for fi in missing:
            held = next(h for i, _, __, h in fold_list if i == fi)
            print(f"  ✗ Fold {fi+1}/{n_groups} (Exp={held}): no result recorded "
                  f"(thread likely crashed before storing anything)")
        print("Fix the underlying error and re-run — completed folds are")
        print(f"already checkpointed in {CKPT_DIR.resolve()}/ and will be skipped.")
        print('!'*60)
        raise RuntimeError(
            f"{len(failed) + len(missing)}/{n_groups} fold(s) failed — see errors above.")

    # ── Collect results in fold order ──────────────────────────────────────
    oof_records  = []
    fold_metrics = []
    fold_params  = []
    for fold_idx in sorted(results_store):
        r = results_store[fold_idx]
        oof_records.extend(r['oof_records'])
        fold_metrics.append(r['fold_metric'])
        fold_params.append(r['best_params'])

    # ── Aggregate OOF metrics ──────────────────────────────────────────────
    oof_df      = pd.DataFrame(oof_records).sort_values('orig_idx').reset_index(drop=True)
    oof_y_true  = oof_df['y_true'].values
    oof_y_lo    = oof_df['y_pred_lo'].values
    oof_y_hi    = oof_df['y_pred_hi'].values
    oof_metrics = compute_metrics(oof_y_true, oof_y_lo, oof_y_hi)

    print(f"\n── OOF (overall LOGO, all OR groups combined) ──")
    for k, v in oof_metrics.items():
        print(f"  {k:20s}: {v:.4f}")

    # ── OOF breakdown by OR group (informational — model is single/unified) ─
    print(f"\n── OOF breakdown by OR group ──")
    for or_val in sorted(oof_df['OR'].unique()):
        sub = oof_df[oof_df['OR'] == or_val]
        m   = compute_metrics(sub['y_true'].values,
                              sub['y_pred_lo'].values,
                              sub['y_pred_hi'].values)
        print(f"  OR={or_val}  n={len(sub):3d}"
              f"  PICP={m['PICP']:.3f}"
              f"  IS={m['Interval_Score']:.2f}"
              f"  MWIP={m['MWIP']:.2f}")

    # ── Aggregate best params (median floats, mode categoricals) ──────────
    int_keys  = ['n_layers', 'n_components', 'batch_size']
    all_keys  = list(fold_params[0].keys())
    final_params = {}
    for key in all_keys:
        vals = [p[key] for p in fold_params if key in p]
        if not vals:
            continue
        if key == 'batch_size':
            final_params[key] = int(max(set(vals), key=vals.count))
        elif key in int_keys or key.startswith('n_units_l'):
            final_params[key] = int(round(float(np.median(vals))))
        else:
            final_params[key] = float(np.median(vals))

    final_n_layers = final_params['n_layers']
    for i in range(final_n_layers):
        k = f"n_units_l{i}"
        if k not in final_params:
            vals = [p[k] for p in fold_params if k in p]
            final_params[k] = int(round(float(np.median(vals)))) if vals else 64

    print(f"\nFinal model params (median across folds): {final_params}")

    # ── Retrain final model on ALL data ───────────────────────────────────
    pre_final, CAT_COLS_f, NUM_COLS_f = build_preprocessor(X_all)
    X_all_enc = pre_final.fit_transform(X_all).astype(np.float64)

    n_ohe_final   = X_all_enc.shape[1] - len(NUM_COLS_f)
    num_idx_final = list(range(n_ohe_final, X_all_enc.shape[1]))

    sc_final     = RobustScaler()
    X_all_scaled = X_all_enc.copy()
    if num_idx_final:
        X_all_scaled[:, num_idx_final] = sc_final.fit_transform(
            X_all_enc[:, num_idx_final])

    # Use all available threads for the final single-model refit
    torch.set_num_threads(MAX_FOLD_THREADS * CPU_THREADS_PER_WORKER)
    print("\nRetraining final model on ALL data …")
    final_model, _ = train_model(
        X_all_scaled, y_all.values,
        X_all_scaled, y_all.values,   # val = train (NLL logging only)
        final_params,
        seed=RANDOM_STATE,
        early_stopping=False,          # no held-out set; train full TRAIN_EPOCHS
        show_progress=True,
        progress_desc="Final refit (all data) epochs",
        progress_position=0,
    )

    ohe_names = []
    if CAT_COLS_f:
        ohe_names = list(
            pre_final.named_transformers_['ohe'].get_feature_names_out(CAT_COLS_f))
    feature_names_enc = ohe_names + NUM_COLS_f
    print(f"Encoded features ({len(feature_names_enc)}): {feature_names_enc}")

    # ── Save outputs ───────────────────────────────────────────────────────
    oof_df.to_csv(OUTPUT_DIR / "oof_predictions.csv", index=False)
    pd.DataFrame(fold_metrics).to_csv(OUTPUT_DIR / "fold_metrics.csv", index=False)

    torch.save(final_model.state_dict(), str(OUTPUT_DIR / "model_mdn.pt"))

    import joblib
    joblib.dump(pre_final, OUTPUT_DIR / "preprocessor.pkl")
    joblib.dump(sc_final,  OUTPUT_DIR / "scaler_numeric.pkl")

    arch = {
        'input_dim'             : int(X_all_scaled.shape[1]),
        'hidden_dims'           : [final_params[f"n_units_l{i}"]
                                   for i in range(final_n_layers)],
        'dropout'               : float(final_params['dropout']),
        'n_components'          : int(final_params['n_components']),
        'feature_names_enc'     : feature_names_enc,
        'cat_cols'              : CAT_COLS_f,
        'num_cols'              : NUM_COLS_f,
        'num_col_indices_in_enc': num_idx_final,
        'ohe_drop'              : 'first',
        'or_encoding'           : 'OHE (included as feature)',
    }
    with open(OUTPUT_DIR / "model_arch.json", 'w') as f:
        json.dump(arch, f, indent=2, cls=_NumpyEncoder)

    perf_summary = {
        'n_rows'      : int(len(y_all)),
        'n_groups'    : int(n_groups),
        'final_params': final_params,
        'oof_metrics' : oof_metrics,
        'fold_metrics': fold_metrics,
        'coverage'    : COVERAGE,
        'alpha_lo'    : ALPHA_LO,
        'alpha_hi'    : ALPHA_HI,
    }
    with open(OUTPUT_DIR / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    print(f"\n✓ Outputs saved → {OUTPUT_DIR}/")

    # ── Feature importance ─────────────────────────────────────────────────
    print("\nComputing permutation feature importance …")
    fi_df = compute_permutation_importance(
        final_model, X_all_scaled, y_all.values, feature_names_enc,
        n_repeats=N_PERM_REPEATS, rng_seed=RANDOM_STATE,
    )
    fi_df.to_csv(OUTPUT_DIR / "feature_importance.csv", index=False)

    fi_dict = {
        'n_repeats'   : N_PERM_REPEATS,
        'baseline_ref': 'MSE of µ_mix (mixture mean) on full training data',
        'features'    : fi_df.to_dict(orient='records'),
    }
    with open(OUTPUT_DIR / "feature_importance.json", 'w') as f:
        json.dump(fi_dict, f, indent=2, cls=_NumpyEncoder)

    print("Top-5 features by permutation importance:")
    for _, row in fi_df.head(5).iterrows():
        print(f"  #{int(row['rank']):2d}  {row['feature']:<25s}"
              f"  Δ MSE={row['importance']:+.4f}"
              f"  (norm={row['importance_norm']:.3f})")

    # ── Done ───────────────────────────────────────────────────────────────
    print(f"\n{'='*60}")
    print(f"Done.  All outputs saved under  {OUTPUT_DIR}/  (ablation test: FL excluded)")
    print("    model_mdn.pt              ← MDN state-dict (final, trained on ALL data, no FL)")
    print("    model_arch.json           ← architecture + OR-as-feature metadata")
    print("    preprocessor.pkl          ← fitted OHE encoder (OR + SP + IP)")
    print("    scaler_numeric.pkl        ← fitted RobustScaler for numeric columns")
    print("    oof_predictions.csv       ← LOGO OOF predictions (μ_mix, lo, hi per row)")
    print("    fold_metrics.csv          ← per-fold PICP, MWIP, IS, Pinball, NLL")
    print("    performance.json          ← full summary including final params")
    print("    feature_importance.csv    ← permutation importance (all features, ranked)")
    print("    feature_importance.json   ← same data as JSON with metadata")
    print(f"    checkpoints/              ← one .pkl per completed LOGO fold")
    print('='*60)