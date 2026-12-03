# -*- coding: utf-8 -*-
"""
3-PNN-OR.py
─────────────────────────────────────────────────────────────────────────────
Probabilistic neural network (Gaussian likelihood head) for UTS prediction
with uncertainty intervals, trained separately per print orientation
(X, Y, Z). Its training and evaluation protocol matches 2-MDN-OR.py, so the
two models' metrics are directly comparable.
Reads Raw-Data-Set.xlsx from the working folder.

Data: model features are SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL
(SP and IP categorical, one-hot encoded; rest numeric with robust
scaling). OR (print orientation) is used only to split the data and is
never a model input. Target is UTS (ultimate tensile strength, MPa).

Validation: leave-one-group-out cross-validation grouped by Exp
(leave-one-experiment-out: all 3 replicates of the held-out condition are
excluded from training), with Optuna hyperparameter tuning inside each
fold. Prediction intervals target 90 % coverage (quantiles 0.05 and 0.95).

Uncertainty: the network predicts a Gaussian mean and standard deviation
per sample (trained with Gaussian negative log-likelihood); prediction
intervals are empirical quantiles of Monte Carlo samples from the predicted
Gaussian.

Outputs (per orientation): out-of-fold predictions, per-fold metrics, an
aggregate performance summary, and per-fold model artefacts (trained
weights, preprocessor, scaler, architecture metadata) for downstream SHAP
analysis. Point metrics are R2, RMSE, MAE, MAPE, and Max_Error; interval
metrics are PICP, MWIP, Interval_Score, and pinball losses at both interval
bounds.
"""

import os
import copy
import threading
import warnings
import json
from concurrent.futures import ThreadPoolExecutor, as_completed, wait, FIRST_COMPLETED
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.stats as st

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader

from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.preprocessing import OneHotEncoder, RobustScaler
from sklearn.compose import ColumnTransformer
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

import optuna
from optuna.samplers import TPESampler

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
COVERAGE        = 0.90                          # target PI coverage
ALPHA_LO        = (1 - COVERAGE) / 2           # 0.05  → 5th-percentile
ALPHA_HI        = 1 - (1 - COVERAGE) / 2       # 0.95  → 95th-percentile
Z_SCORE         = float(st.norm.ppf(ALPHA_HI)) # ≈ 1.645 for 90 % PI (kept for
                                                # reference only — no longer
                                                # used to build the PI; see
                                                # N_MC_SAMPLES below)
N_MC_SAMPLES    = 5_000  # MC samples for empirical PI (matches MDN_N_SAMPLES
                          # in 3-Stage1-MDN.py, for identical PI methodology)

N_TRIALS        = 50     # Optuna trials per outer fold
N_INNER_SPLITS  = 5      # inner GroupKFold splits for Optuna
TRAIN_EPOCHS    = 500    # maximum epochs per model fit
CPU_THREADS_PER_WORKER = 1   # torch intra-op threads per fold thread

# Parallelism: use N_cores - 1 for LOGO fold workers; minimum 1.
# IMPORTANT: each worker also spins up CPU_THREADS_PER_WORKER intra-op
# threads, so the product (N_FOLD_WORKERS * CPU_THREADS_PER_WORKER) should
# not exceed os.cpu_count(), or workers will contend with each other and
# the whole pipeline will appear to "hang" (it's actually just thrashing).
N_FOLD_WORKERS  = max(1, (os.cpu_count() or 2) - 1)

# Heartbeat: print a "still working" message in the main thread every this
# many seconds so a long-running fold doesn't look like a frozen process.
HEARTBEAT_SECS  = 20

# Early stopping
EARLY_STOP_PATIENCE  = 30    # stop if val NLL does not improve for this many epochs
EARLY_STOP_MIN_DELTA = 1e-4  # minimum improvement in val NLL to count as progress

# Feature importance
N_PERM_REPEATS  = 30   # number of shuffle repeats for permutation importance

# ── Fast-debug toggle ──────────────────────────────────────────────────────
# Set to True to sanity-check that the whole pipeline runs end-to-end (no
# crashes, files written correctly, outputs sane) on a tiny compute budget
# before committing to the full, much heavier run. Leave False for the
# real run.
FAST_DEBUG_MODE = False


if FAST_DEBUG_MODE:
    N_TRIALS             = 3
    N_INNER_SPLITS       = 2
    TRAIN_EPOCHS         = 20
    EARLY_STOP_PATIENCE  = 5
    N_PERM_REPEATS       = 3
    print("[FAST_DEBUG_MODE] Using reduced trials/epochs/repeats for a quick smoke test.")

# ── Column definitions ────────────────────────────────────────────────────────
# OR is the split column: used to partition data, NEVER passed to the model.
SPLIT_COL    = 'OR'
TARGET_COL   = 'UTS'
GROUP_COL    = 'Exp'

# Exactly these columns are the model input features (OR excluded).
FEATURE_COLS = ['SP', 'IP', 'NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS', 'FL']

# OR group labels to process (sequentially) — matches MDN's OR_TARGETS so
# both pipelines are evaluated on the same groups.
OR_TARGETS   = ['X', 'Y', 'Z']

np.random.seed(RANDOM_STATE)
torch.manual_seed(RANDOM_STATE)

# Forced CPU-only execution (no CUDA), matching 3-Stage1-MDN.py, which never
# uses a GPU. This removes device choice as a source of numerical/hardware
# asymmetry between the two pipelines and keeps the ThreadPoolExecutor fold
# parallelism straightforward (no GPU contention across fold threads).
DEVICE = torch.device("cpu")

# ─────────────────────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("4-PNN_Output")
OUTPUT_DIR.mkdir(exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Load data
# ─────────────────────────────────────────────────────────────────────────────
df = pd.read_excel(DATA_FILE)

# Validate that all required columns exist
required_cols = [SPLIT_COL, TARGET_COL, GROUP_COL] + FEATURE_COLS
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing required columns in dataset: {missing}")

print(f"Dataset loaded: {len(df)} rows, {df.shape[1]} columns.")
print(f"Input features ({len(FEATURE_COLS)}): {FEATURE_COLS}")
print(f"Target  : {TARGET_COL}")
print(f"Grouping: {GROUP_COL}")
print(f"Split   : {SPLIT_COL}  (values: {sorted(df[SPLIT_COL].unique())})\n")


# ─────────────────────────────────────────────────────────────────────────────
# 2. Partition into OR groups (OR column is NOT included in X)
# ─────────────────────────────────────────────────────────────────────────────
Z  = {}   # full sub-dataframe per OR group
XY = {}   # (X, y) tuple per OR group  — X contains FEATURE_COLS only

for or_value, group_df in df.groupby(SPLIT_COL):
    group_df          = group_df.reset_index(drop=True)
    Z[or_value]       = group_df
    XY[or_value]      = (group_df[FEATURE_COLS], group_df[TARGET_COL])

print(f"Found {len(Z)} OR groups: {list(Z.keys())}")
for or_val in OR_TARGETS:
    if or_val in XY:
        X, y = XY[or_val]
        grp  = Z[or_val][GROUP_COL]
        print(f"  OR={or_val}: {len(y)} rows, {grp.nunique()} {GROUP_COL} groups")


# ─────────────────────────────────────────────────────────────────────────────
# 3. Performance metrics — point + interval
# ─────────────────────────────────────────────────────────────────────────────

def mape(y_true, y_pred):
    """Mean Absolute Percentage Error (excludes exact-zero targets)."""
    y_true, y_pred = np.asarray(y_true, float), np.asarray(y_pred, float)
    mask = y_true != 0
    if mask.sum() == 0:
        return float('nan')
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)


def compute_point_metrics(y_true, y_pred):
    """
    Returns a dict of point-prediction performance metrics:
        R2, RMSE, MAE, MAPE (%), Max_Error
    """
    y_true = np.asarray(y_true, float)
    y_pred = np.asarray(y_pred, float)
    return {
        'R2'       : float(r2_score(y_true, y_pred)),
        'RMSE'     : float(np.sqrt(mean_squared_error(y_true, y_pred))),
        'MAE'      : float(mean_absolute_error(y_true, y_pred)),
        'MAPE'     : mape(y_true, y_pred),
        'Max_Error' : float(np.max(np.abs(y_true - y_pred))),
    }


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


def compute_interval_metrics(y_true, y_lo, y_hi):
    """
    Returns a dict of interval / uncertainty metrics:
        PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi
    """
    return {
        'PICP'          : picp(y_true, y_lo, y_hi),
        'MWIP'          : mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo'    : pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi'    : pinball_loss(y_true, y_hi, ALPHA_HI),
    }


def compute_all_metrics(y_true, y_pred_mu, y_lo, y_hi):
    """
    Combines point and interval metrics into a single ordered dict.
    Order: R2, RMSE, MAE, MAPE, Max_Error, PICP, MWIP, Interval_Score,
           Pinball_lo, Pinball_hi
    """
    point    = compute_point_metrics(y_true, y_pred_mu)
    interval = compute_interval_metrics(y_true, y_lo, y_hi)
    return {**point, **interval}


# ─────────────────────────────────────────────────────────────────────────────
# 4. Build preprocessor
# ─────────────────────────────────────────────────────────────────────────────
def build_preprocessor(X: pd.DataFrame):
    """
    One-hot-encodes categorical columns (SP, IP) present in X; numeric columns
    use passthrough.
    Returns (ColumnTransformer, cat_cols, num_cols).
    """
    CAT_COLS = [c for c in ['SP', 'IP'] if c in X.columns]
    NUM_COLS = [c for c in X.columns if c not in CAT_COLS]
    pre = ColumnTransformer(
        transformers=[
            ('ohe', OneHotEncoder(sparse_output=False,
                                  handle_unknown='ignore',
                                  drop='first'), CAT_COLS),
            ('num', 'passthrough', NUM_COLS),
        ],
        remainder='drop',
    )
    return pre, CAT_COLS, NUM_COLS


# ─────────────────────────────────────────────────────────────────────────────
# 5. ProbabilisticNN — Gaussian NLL head
# ─────────────────────────────────────────────────────────────────────────────
class UTSDataset(Dataset):
    def __init__(self, X, y):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32).view(-1, 1)
    def __len__(self):          return len(self.X)
    def __getitem__(self, idx): return self.X[idx], self.y[idx]


class ProbabilisticNN(nn.Module):
    """
    Feed-forward network with a Gaussian NLL head:
      • backbone   : Linear → ReLU → Dropout  (repeated per hidden layer)
      • mu_head    : point prediction μ
      • logvar_head: log σ² (clamped for numerical stability)
    """
    def __init__(self, input_dim: int, hidden_dims: list[int], dropout_rate: float):
        super().__init__()
        layers, in_dim = [], input_dim
        for h_dim in hidden_dims:
            layers += [nn.Linear(in_dim, h_dim), nn.ReLU(), nn.Dropout(dropout_rate)]
            in_dim = h_dim
        self.backbone    = nn.Sequential(*layers)
        self.mu_head     = nn.Linear(in_dim, 1)
        self.logvar_head = nn.Linear(in_dim, 1)

    def forward(self, x):
        features = self.backbone(x)
        mu       = self.mu_head(features)
        logvar   = torch.clamp(self.logvar_head(features), min=-10, max=5)
        return mu, logvar


# ─────────────────────────────────────────────────────────────────────────────
# 6. Train one PNN
# ─────────────────────────────────────────────────────────────────────────────
def train_model(X_tr_arr: np.ndarray,
                y_tr_arr: np.ndarray,
                X_va_arr: np.ndarray,
                y_va_arr: np.ndarray,
                params: dict,
                seed: int = RANDOM_STATE,
                early_stopping: bool = True) -> tuple[ProbabilisticNN, float]:
    """
    Train a ProbabilisticNN on numpy arrays (already scaled).

    Returns
    -------
    model   : trained ProbabilisticNN (eval mode, best-epoch weights restored)
    val_nll : best validation NLL (best-epoch weights are always restored,
              matching MDN's train_model — regardless of early_stopping)
    """
    hidden_dims = [params[f"n_units_l{i}"] for i in range(params["n_layers"])]
    torch.manual_seed(seed)

    train_loader = DataLoader(
        UTSDataset(X_tr_arr, y_tr_arr),
        batch_size=params['batch_size'],
        shuffle=True,
    )
    model     = ProbabilisticNN(X_tr_arr.shape[1], hidden_dims, params['dropout']).to(DEVICE)
    optimizer = optim.Adam(model.parameters(),
                           lr=params['lr'],
                           weight_decay=params['wd'])
    criterion = nn.GaussianNLLLoss()

    vx = torch.tensor(X_va_arr, dtype=torch.float32).to(DEVICE)
    vy = torch.tensor(y_va_arr, dtype=torch.float32).view(-1, 1).to(DEVICE)

    best_val_nll     = float('inf')
    best_weights     = None
    patience_counter = 0

    for epoch in range(TRAIN_EPOCHS):
        model.train()
        for bx, by in train_loader:
            bx, by = bx.to(DEVICE), by.to(DEVICE)
            optimizer.zero_grad()
            mu, logvar = model(bx)
            loss = criterion(mu, by, torch.exp(logvar))
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()

        model.eval()
        with torch.no_grad():
            mu, logvar = model(vx)
            std        = torch.exp(0.5 * logvar)
            val_nll    = -torch.distributions.Normal(mu, std).log_prob(vy).mean().item()

        if early_stopping:
            if val_nll < best_val_nll - EARLY_STOP_MIN_DELTA:
                best_val_nll     = val_nll
                best_weights     = copy.deepcopy(model.state_dict())
                patience_counter = 0
            else:
                patience_counter += 1
                if patience_counter >= EARLY_STOP_PATIENCE:
                    break
        else:
            # Matches MDN: even without early stopping, still track and keep
            # the best-epoch weights rather than silently ending on
            # whatever the last epoch happened to produce.
            if val_nll < best_val_nll:
                best_val_nll = val_nll
                best_weights = copy.deepcopy(model.state_dict())

    # Restore best weights if they exist (for both early_stopping cases) —
    # matches MDN's train_model behaviour exactly.
    if best_weights is not None:
        model.load_state_dict(best_weights)

    model.eval()
    model.to("cpu")  # DEVICE is always cpu now; kept for interface stability
    return model, best_val_nll


# ─────────────────────────────────────────────────────────────────────────────
# 7. Predict μ, σ → derive PI bounds
# ─────────────────────────────────────────────────────────────────────────────
def predict_intervals(model: ProbabilisticNN,
                      X_arr: np.ndarray,
                      n_samples: int = N_MC_SAMPLES,
                      rng: np.random.Generator = None,
                      ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Returns (mu, y_lo, y_hi) as numpy arrays.

    PI constructed via Monte-Carlo sampling from N(mu, sigma) and taking
    empirical quantiles — the same procedure 3-Stage1-MDN.py uses for its
    mixture (predict_intervals there samples components then draws from the
    selected Gaussian). For a single Gaussian this converges to the analytic
    Z-score interval, but using an identical estimator here means both
    pipelines' PICP/MWIP/Interval_Score/Pinball metrics are computed with
    the same methodology, rather than one being closed-form and the other
    simulation-based.
    """
    if rng is None:
        rng = np.random.default_rng(RANDOM_STATE)

    model.eval()
    with torch.no_grad():
        tx         = torch.tensor(X_arr, dtype=torch.float32)
        mu, logvar = model(tx)
        sigma      = torch.exp(0.5 * logvar)

    mu_np    = mu.numpy().ravel()
    sigma_np = sigma.numpy().ravel()

    N = mu_np.shape[0]
    samples = rng.standard_normal((N, n_samples)) * sigma_np[:, None] + mu_np[:, None]

    y_lo = np.quantile(samples, ALPHA_LO, axis=1)
    y_hi = np.quantile(samples, ALPHA_HI, axis=1)
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)
    return mu_np, y_lo, y_hi


# ─────────────────────────────────────────────────────────────────────────────
# 8. Permutation Feature Importance
# ─────────────────────────────────────────────────────────────────────────────
def compute_permutation_importance(
        model: ProbabilisticNN,
        X_arr: np.ndarray,
        y_arr: np.ndarray,
        feature_names: list,
        n_repeats: int = N_PERM_REPEATS,
        rng_seed: int = RANDOM_STATE,
) -> pd.DataFrame:
    """
    Model-agnostic permutation importance for ProbabilisticNN.
    Baseline: MSE of µ on the full dataset.
    Importance: mean increase in MSE when a feature column is shuffled.
    """
    rng = np.random.default_rng(rng_seed)
    model.eval()

    with torch.no_grad():
        tx         = torch.tensor(X_arr, dtype=torch.float32)
        mu_base, _ = model(tx)
        mu_base    = mu_base.numpy().ravel()
    baseline_mse = float(np.mean((y_arr - mu_base) ** 2))

    importances     = []
    importances_std = []

    for j in range(X_arr.shape[1]):
        repeat_scores = []
        for _ in range(n_repeats):
            X_perm       = X_arr.copy()
            perm_idx     = rng.permutation(len(X_perm))
            X_perm[:, j] = X_perm[perm_idx, j]
            with torch.no_grad():
                tx_p    = torch.tensor(X_perm, dtype=torch.float32)
                mu_p, _ = model(tx_p)
                mu_p    = mu_p.numpy().ravel()
            repeat_scores.append(float(np.mean((y_arr - mu_p) ** 2)))
        delta = np.array(repeat_scores) - baseline_mse
        importances.append(float(np.mean(delta)))
        importances_std.append(float(np.std(delta)))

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
# 9. Inner CV objective for Optuna  (n_jobs=1 → single Optuna worker)
# ─────────────────────────────────────────────────────────────────────────────
def inner_cv_objective(params: dict,
                       X_tr_enc: np.ndarray,
                       y_tr: np.ndarray,
                       groups_tr: np.ndarray,
                       num_col_indices: list[int],
                       fold_seed: int) -> float:
    """
    GroupKFold CV on the LOGO training fold to tune PNN hyperparameters.
    Returns mean interval score (lower = better).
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
            params,
            seed=fold_seed + split_seed,
        )
        rng = np.random.default_rng(fold_seed + split_seed)
        _, y_lo, y_hi = predict_intervals(model, X_in_va, rng=rng)
        scores.append(interval_score(y_in_va, y_lo, y_hi))

    return float(np.mean(scores))


# ─────────────────────────────────────────────────────────────────────────────
# 10. Single LOGO fold worker (runs inside ThreadPoolExecutor)
# ─────────────────────────────────────────────────────────────────────────────
def _run_single_fold(
    fold_idx: int,
    tr_idx: np.ndarray,
    te_idx: np.ndarray,
    X_all: pd.DataFrame,
    y_all: pd.Series,
    groups: np.ndarray,
    n_groups: int,
    or_value: str,
    or_dir: Path,
    print_lock: threading.Lock,
) -> tuple[list[dict], dict, dict]:
    """
    Executes one LOGO fold:
      - preprocesses and scales data
      - tunes hyperparameters via Optuna (n_jobs=1, try/except + fallback)
      - trains fold model
      - saves fold model + preprocessor + scaler + arch metadata under
        or_dir/fold_<kk>/ (SHAP-ready artefacts, matching MDN)
      - returns (oof_records, fold_metric_dict, best_params)
    """
    # NOTE: torch.set_num_threads() sets a PROCESS-GLOBAL intra-op thread
    # count, not a per-thread one. Calling it here from every fold worker
    # is harmless as long as they all request the same value (which they
    # do), but it does NOT give each thread its own private pool. Real
    # concurrency control comes from keeping
    # N_FOLD_WORKERS * CPU_THREADS_PER_WORKER <= os.cpu_count().
    torch.set_num_threads(CPU_THREADS_PER_WORKER)
    os.environ["OMP_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
    os.environ["MKL_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
    os.environ["OPENBLAS_NUM_THREADS"] = str(CPU_THREADS_PER_WORKER)

    held_out_group = np.unique(groups[te_idx])[0]

    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all.values[tr_idx]
    y_te     = y_all.values[te_idx]
    grp_tr   = groups[tr_idx]

    # Preprocess (fit on train only)
    pre, CAT_COLS, NUM_COLS = build_preprocessor(X_tr_raw)
    X_tr_enc = pre.fit_transform(X_tr_raw)
    X_te_enc = pre.transform(X_te_raw)

    n_ohe_cols      = X_tr_enc.shape[1] - len(NUM_COLS)
    num_col_indices = list(range(n_ohe_cols, X_tr_enc.shape[1]))

    outer_scaler = RobustScaler()
    X_tr_scaled  = X_tr_enc.copy()
    X_te_scaled  = X_te_enc.copy()
    if num_col_indices:
        X_tr_scaled[:, num_col_indices] = outer_scaler.fit_transform(
            X_tr_enc[:, num_col_indices])
        X_te_scaled[:, num_col_indices] = outer_scaler.transform(
            X_te_enc[:, num_col_indices])

    # Optuna tuning — n_jobs=1 (single worker per fold)
    def optuna_obj(trial):
        n_layers    = trial.suggest_int("n_layers", 1, 3)
        hidden_dims = [trial.suggest_int(f"n_units_l{i}", 16, 128, step=16)
                       for i in range(n_layers)]
        p = {
            'n_layers'  : n_layers,
            'dropout'   : trial.suggest_float("dropout",   0.0, 0.4),
            'lr'        : trial.suggest_float("lr",        1e-4, 1e-2, log=True),
            'wd'        : trial.suggest_float("wd",        1e-5, 1e-2, log=True),
            'batch_size': trial.suggest_categorical("batch_size", [8, 16, 32]),
        }
        for i in range(n_layers):
            p[f"n_units_l{i}"] = hidden_dims[i]
        return inner_cv_objective(
            p, X_tr_scaled, y_tr, grp_tr,
            num_col_indices=[],   # already scaled at outer level
            fold_seed=RANDOM_STATE + fold_idx * 1000,
        )

    try:
        study = optuna.create_study(
            direction='minimize',
            sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
            study_name=f"OR_{or_value}_fold{fold_idx}",
        )
        # n_jobs=1 → single Optuna worker
        study.optimize(optuna_obj, n_trials=N_TRIALS, n_jobs=1, show_progress_bar=False)
        best_p = dict(study.best_params)

        # Ensure n_units_lX keys are present
        n_layers = best_p['n_layers']
        for i in range(n_layers):
            key = f"n_units_l{i}"
            if key not in best_p:
                best_p[key] = study.best_trial.params[key]
    except Exception as e:
        with print_lock:
            print(f"  [OR={or_value}] Fold {fold_idx} Optuna failed: {e}")
        # Fallback default parameters, matching MDN's fallback behaviour
        best_p = {
            'n_layers': 2,
            'dropout': 0.1,
            'lr': 0.001,
            'wd': 0.0001,
            'batch_size': 16,
            'n_units_l0': 64,
            'n_units_l1': 32,
        }

    # Train fold model
    n_layers = best_p['n_layers']
    model, fold_nll = train_model(
        X_tr_scaled, y_tr,
        X_te_scaled, y_te,
        best_p,
        seed=RANDOM_STATE + fold_idx,
    )

    rng = np.random.default_rng(RANDOM_STATE + fold_idx)
    mu_te, y_lo, y_hi = predict_intervals(model, X_te_scaled, rng=rng)

    # ── Save fold model + preprocessor + scaler + arch (for SHAP later) ───────
    # Matches MDN's per-fold artefact layout so both pipelines support the
    # same downstream SHAP workflow without a separate retraining pass.
    import joblib
    fold_dir = or_dir / f"fold_{fold_idx:02d}"
    fold_dir.mkdir(parents=True, exist_ok=True)

    torch.save(model.state_dict(), str(fold_dir / "model_fold.pt"))
    joblib.dump(pre,           fold_dir / "preprocessor_fold.pkl")
    joblib.dump(outer_scaler,  fold_dir / "scaler_fold.pkl")

    ohe_names_fold = []
    if CAT_COLS:
        ohe_names_fold = list(pre.named_transformers_['ohe'].get_feature_names_out(CAT_COLS))
    fold_feature_names_enc = ohe_names_fold + NUM_COLS
    fold_arch = {
        'input_dim'              : int(X_tr_scaled.shape[1]),
        'hidden_dims'            : [best_p[f"n_units_l{i}"] for i in range(n_layers)],
        'dropout'                : float(best_p['dropout']),
        'held_out_group'         : str(held_out_group),
        'tr_indices'             : tr_idx.tolist(),
        'te_indices'             : te_idx.tolist(),
        'num_col_indices_in_enc' : num_col_indices,
        'feature_names_enc'      : fold_feature_names_enc,
        'ohe_names'              : ohe_names_fold,
        'num_features'           : NUM_COLS,
        'cat_features'           : CAT_COLS,
        'val_nll'                : float(fold_nll),
        'n_train'                : int(len(tr_idx)),
        'n_test'                 : int(len(te_idx)),
    }
    with open(fold_dir / "fold_arch.json", 'w') as f:
        json.dump(fold_arch, f, indent=2, cls=_NumpyEncoder)

    # OOF records
    oof_records = []
    for i, orig_idx in enumerate(te_idx):
        oof_records.append({
            'orig_idx'      : int(orig_idx),
            'Exp_group'     : held_out_group,
            'y_true'        : float(y_te[i]),
            'y_pred_mu'     : float(mu_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        })

    # Fold metrics: point + interval
    fm = compute_all_metrics(y_te, mu_te, y_lo, y_hi)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))
    fm['val_nll']     = float(fold_nll)

    with print_lock:
        print(f"  [OR={or_value}] Fold {fold_idx+1:2d}/{n_groups}"
              f"  (group={held_out_group})"
              f"  R2={fm['R2']:.3f}  RMSE={fm['RMSE']:.2f}"
              f"  PICP={fm['PICP']:.3f}  IS={fm['Interval_Score']:.2f}"
              f"  NLL={fold_nll:.4f}"
              f"  → {fold_dir.name}/")

    return oof_records, fm, best_p


# ─────────────────────────────────────────────────────────────────────────────
# 11. Per-OR training function  (sequential; LOGO folds run in parallel)
# ─────────────────────────────────────────────────────────────────────────────
def train_or_group(or_value: str,
                   results_store: dict,
                   print_lock: threading.Lock) -> None:
    """
    Full LOGO pipeline for one OR group.

    OR groups are called sequentially from main().
    Within this function, LOGO folds are dispatched to N_FOLD_WORKERS threads.
    """
    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    X_all  = XY[or_value][0].reset_index(drop=True)
    y_all  = XY[or_value][1].reset_index(drop=True)
    groups = Z[or_value][GROUP_COL].reset_index(drop=True).values
    n_groups = len(np.unique(groups))

    with print_lock:
        print(f"\n[OR={or_value}] Starting LOGO ({n_groups} folds)"
              f" — {N_FOLD_WORKERS} parallel fold workers …")

    logo = LeaveOneGroupOut()
    fold_splits = list(logo.split(X_all, y_all, groups=groups))

    oof_records_all  = []
    fold_metrics_all = []
    fold_params_all  = []

    # ── Run LOGO folds in parallel ───────────────────────────────────────────
    futures = {}
    with ThreadPoolExecutor(max_workers=N_FOLD_WORKERS) as executor:
        for fold_idx, (tr_idx, te_idx) in enumerate(fold_splits):
            future = executor.submit(
                _run_single_fold,
                fold_idx, tr_idx, te_idx,
                X_all, y_all, groups, n_groups,
                or_value, or_dir, print_lock,
            )
            futures[future] = fold_idx

        with print_lock:
            print(f"[OR={or_value}] {len(futures)} fold(s) submitted to "
                  f"{N_FOLD_WORKERS} worker thread(s). Each fold runs "
                  f"{N_TRIALS} Optuna trials x {N_INNER_SPLITS} inner CV "
                  f"splits x up to {TRAIN_EPOCHS} epochs — this can take a "
                  f"while; heartbeat below confirms it's still running.")

        pending = set(futures.keys())
        while pending:
            done, pending = wait(pending, timeout=HEARTBEAT_SECS,
                                  return_when=FIRST_COMPLETED)
            if not done:
                with print_lock:
                    n_left = len(pending)
                    print(f"  [OR={or_value}] still running… "
                          f"{n_left}/{len(futures)} fold(s) not yet finished.")
                continue
            for future in done:
                fold_idx = futures[future]
                try:
                    oof_recs, fm, best_p = future.result()
                    oof_records_all.extend(oof_recs)
                    fold_metrics_all.append(fm)
                    fold_params_all.append(best_p)
                except Exception as exc:
                    with print_lock:
                        print(f"  [OR={or_value}] Fold {fold_idx} FAILED: {exc}")
                    raise

    # Sort fold_metrics by fold index for consistent reporting
    fold_metrics_all.sort(key=lambda d: d['fold'])

    # ── Aggregate OOF metrics (point + interval) ─────────────────────────────
    oof_df     = (pd.DataFrame(oof_records_all)
                  .sort_values('orig_idx')
                  .reset_index(drop=True))
    oof_y_true = oof_df['y_true'].values
    oof_y_mu   = oof_df['y_pred_mu'].values
    oof_y_lo   = oof_df['y_pred_lo'].values
    oof_y_hi   = oof_df['y_pred_hi'].values

    oof_metrics = compute_all_metrics(oof_y_true, oof_y_mu, oof_y_lo, oof_y_hi)

    with print_lock:
        print(f"\n[OR={or_value}] ── OOF (overall LOGO) ──")
        print(f"  {'Metric':<22s}  {'Value':>10s}")
        print(f"  {'─'*22}  {'─'*10}")
        for k, v in oof_metrics.items():
            print(f"  {k:<22s}  {v:>10.4f}")

    # ── Final model: aggregate best params (median / mode across folds) ──────
    int_keys = ['n_layers', 'batch_size']
    all_keys  = list(fold_params_all[0].keys())
    final_params = {}
    for key in all_keys:
        vals = [p[key] for p in fold_params_all if key in p]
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
            vals = [p[k] for p in fold_params_all if k in p]
            final_params[k] = int(round(float(np.median(vals)))) if vals else 64

    with print_lock:
        print(f"[OR={or_value}] Final model params (median across folds): {final_params}")

    # ── Retrain final model on ALL data ─────────────────────────────────────
    pre_final, CAT_COLS_f, NUM_COLS_f = build_preprocessor(X_all)
    X_all_enc = pre_final.fit_transform(X_all)

    n_ohe_final   = X_all_enc.shape[1] - len(NUM_COLS_f)
    num_idx_final = list(range(n_ohe_final, X_all_enc.shape[1]))

    sc_final     = RobustScaler()
    X_all_scaled = X_all_enc.copy()
    if num_idx_final:
        X_all_scaled[:, num_idx_final] = sc_final.fit_transform(
            X_all_enc[:, num_idx_final])

    # Use a validation split from the training data (80/20) for monitoring —
    # matches 3-Stage1-MDN.py's actual final-refit procedure (early stopping
    # IS used here, on both pipelines, despite what either script's module
    # docstring may say about the final refit).
    n_train = int(0.8 * len(X_all_scaled))
    indices = np.random.permutation(len(X_all_scaled))
    train_idx, val_idx = indices[:n_train], indices[n_train:]

    final_model, final_nll = train_model(
        X_all_scaled[train_idx], y_all.values[train_idx],
        X_all_scaled[val_idx], y_all.values[val_idx],
        final_params,
        seed=RANDOM_STATE,
        early_stopping=True,  # matches MDN's final refit
    )

    # ── Feature names ─────────────────────────────────────────────────────────
    ohe_names = []
    if CAT_COLS_f:
        ohe_names = list(
            pre_final.named_transformers_['ohe'].get_feature_names_out(CAT_COLS_f))
    feature_names_enc = ohe_names + NUM_COLS_f

    # ── Save outputs ──────────────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)

    fold_metrics_df = pd.DataFrame(fold_metrics_all)
    fold_metrics_df.to_csv(or_dir / "fold_metrics.csv", index=False)

    torch.save(final_model.state_dict(), str(or_dir / "model_pnn.pt"))

    import joblib
    joblib.dump(pre_final, or_dir / "preprocessor.pkl")
    joblib.dump(sc_final,  or_dir / "scaler_numeric.pkl")

    arch = {
        'input_dim'             : int(X_all_scaled.shape[1]),
        'hidden_dims'           : [final_params[f"n_units_l{i}"]
                                   for i in range(final_n_layers)],
        'dropout'               : float(final_params['dropout']),
        'feature_cols'          : FEATURE_COLS,
        'feature_names_enc'     : feature_names_enc,
        'num_col_indices_in_enc': num_idx_final,
    }
    with open(or_dir / "model_arch.json", 'w') as f:
        json.dump(arch, f, indent=2, cls=_NumpyEncoder)

    perf_summary = {
        'OR'          : or_value,
        'n_rows'      : int(len(y_all)),
        'n_groups'    : int(n_groups),
        'final_params': final_params,
        'oof_metrics' : oof_metrics,
        'fold_metrics': fold_metrics_all,
        'final_nll'   : float(final_nll),
        'coverage'    : COVERAGE,
        'alpha_lo'    : ALPHA_LO,
        'alpha_hi'    : ALPHA_HI,
        'mc_n_samples': N_MC_SAMPLES,
    }
    with open(or_dir / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    with print_lock:
        print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/")

    # ── Permutation feature importance ────────────────────────────────────────
    with print_lock:
        print(f"[OR={or_value}] Computing permutation feature importance …")

    fi_df = compute_permutation_importance(
        final_model, X_all_scaled, y_all.values,
        feature_names_enc,
        n_repeats=N_PERM_REPEATS,
        rng_seed=RANDOM_STATE,
    )
    fi_df.to_csv(or_dir / "feature_importance.csv", index=False)

    fi_dict = {
        'OR'          : or_value,
        'n_repeats'   : N_PERM_REPEATS,
        'baseline_ref': 'MSE of µ on full training data',
        'features'    : fi_df.to_dict(orient='records'),
    }
    with open(or_dir / "feature_importance.json", 'w') as f:
        json.dump(fi_dict, f, indent=2, cls=_NumpyEncoder)

    with print_lock:
        print(f"[OR={or_value}] Top-5 features by permutation importance:")
        for _, row in fi_df.head(5).iterrows():
            print(f"  #{int(row['rank']):2d}  {row['feature']:<25s}"
                  f"  Δ MSE={row['importance']:+.4f}"
                  f"  (norm={row['importance_norm']:.3f})")

    results_store[or_value] = perf_summary


# ─────────────────────────────────────────────────────────────────────────────
# 12. Main — sequential OR training
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*65}")
print(f"Stage-1 PNN  —  Sequential OR Training")
print(f"{'='*65}")
print(f"Model         : ProbabilisticNN (Gaussian NLL head)")
print(f"OR groups     : {OR_TARGETS}  (processed sequentially)")
print(f"Outer CV      : LeaveOneGroupOut")
print(f"Inner CV      : GroupKFold(k={N_INNER_SPLITS})")
print(f"Optuna        : {N_TRIALS} trials / fold  |  n_jobs=1 (single worker)")
print(f"Coverage      : {COVERAGE*100:.0f}%  (MC PI via {N_MC_SAMPLES:,} samples)")
print(f"LOGO workers  : {N_FOLD_WORKERS} threads  (cpu_count={os.cpu_count()}, N_cores−1)")
print(f"Threads/worker: {CPU_THREADS_PER_WORKER}  →  total intra-op threads in use ≈ "
      f"{N_FOLD_WORKERS * CPU_THREADS_PER_WORKER} (should be ≤ cpu_count={os.cpu_count()})")
print(f"CPU / thread  : {CPU_THREADS_PER_WORKER} intra-op threads")
print(f"Early stop    : patience={EARLY_STOP_PATIENCE}, min_delta={EARLY_STOP_MIN_DELTA}")
print(f"OOF metrics   : R2, RMSE, MAE, MAPE, Max_Error,")
print(f"                PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi")
print('='*65)

torch.set_num_interop_threads(1)   # global inter-op limit

results_store = {}
print_lock    = threading.Lock()

# ── Sequential loop over OR groups ──────────────────────────────────────────
for or_val in OR_TARGETS:
    if or_val not in XY:
        print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
        continue
    train_or_group(or_val, results_store, print_lock)


# ─────────────────────────────────────────────────────────────────────────────
# 13. Combined OOF performance summary
# ─────────────────────────────────────────────────────────────────────────────
METRIC_ORDER = [
    'R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error',
    'PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi',
]

print(f"\n{'='*65}")
print("Combined OOF Performance Summary (LOGO — PNN)")
print('='*65)

rows = []
for or_val in OR_TARGETS:
    if or_val not in results_store:
        continue
    r   = results_store[or_val]
    om  = r['oof_metrics']
    row = {'OR': or_val, 'N_rows': r['n_rows'], 'N_groups': r['n_groups']}
    for m in METRIC_ORDER:
        row[f"OOF_{m}"] = om.get(m, float('nan'))
    rows.append(row)

summary_df = pd.DataFrame(rows)
print(summary_df.to_string(index=False))
summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
print(f"\nCombined summary saved → {OUTPUT_DIR / 'combined_performance.csv'}")


# ─────────────────────────────────────────────────────────────────────────────
# 14. Combined feature importance summary
# ─────────────────────────────────────────────────────────────────────────────
fi_rows = []
for or_val in OR_TARGETS:
    fi_path = OUTPUT_DIR / f"OR_{or_val}" / "feature_importance.csv"
    if fi_path.exists():
        tmp = pd.read_csv(fi_path)
        tmp.insert(0, 'OR', or_val)
        fi_rows.append(tmp)

if fi_rows:
    combined_fi = pd.concat(fi_rows, ignore_index=True)
    combined_fi.to_csv(OUTPUT_DIR / "combined_feature_importance.csv", index=False)
    print(f"\nCombined feature importance → {OUTPUT_DIR / 'combined_feature_importance.csv'}")

    try:
        pivot = combined_fi.pivot_table(
            index='feature', columns='OR', values='importance_norm', aggfunc='first'
        ).rename_axis(None, axis=1).rename_axis('feature')
        pivot['mean_norm'] = pivot.mean(axis=1)
        pivot = pivot.sort_values('mean_norm', ascending=False)
        print("\nNormalised permutation importance (0–1) per OR group:")
        print(pivot.round(3).to_string())
    except Exception:
        pass


# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*65}")
print("Done.  All outputs saved under  4-PNN_Output/")
print("  OR_X/, OR_Y/, OR_Z/  each contain:")
print("    model_pnn.pt              ← PNN state-dict (final, trained on ALL data)")
print("    model_arch.json           ← architecture + feature metadata for inference")
print("    preprocessor.pkl          ← fitted OHE encoder")
print("    scaler_numeric.pkl        ← fitted RobustScaler for numeric columns")
print("    oof_predictions.csv       ← LOGO OOF predictions (μ, lo, hi per row)")
print("    fold_metrics.csv          ← per-fold point + interval metrics + NLL")
print("    performance.json          ← full summary including final params")
print("    feature_importance.csv    ← permutation importance (all features, ranked)")
print("    feature_importance.json   ← same data as JSON with metadata")
print("    fold_00/, fold_01/, …     ← per-fold SHAP-ready artefacts:")
print("        model_fold.pt           ← fold PNN state-dict")
print("        preprocessor_fold.pkl   ← OHE fitted on fold training data")
print("        scaler_fold.pkl         ← RobustScaler fitted on fold training data")
print("        fold_arch.json          ← arch + held-out indices + feature names")
print("  combined_performance.csv          ← all OR groups, all 10 OOF metrics")
print("  combined_feature_importance.csv   ← all OR groups, features × importance")
print('='*65)