# -*- coding: utf-8 -*-
"""
2-MDN-OR.py
─────────────────────────────────────────────────────────────────────────────
Mixture density network (MDN) for UTS prediction with uncertainty intervals,
trained separately per print orientation (X, Y, Z).
Reads Raw-Data-Set.xlsx from the working folder.

Data
────
Model features: SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL (SP and IP
categorical, one-hot encoded; remaining 9 numeric with robust scaling). OR
(print orientation) is used only to split the data into groups (X, Y, Z)
and is never a model input. Target is UTS (ultimate tensile strength, MPa).
Experiment IDs (Exp) define the leave-one-group-out folds.

Validation: leave-one-experiment-out cross-validation (all 3 replicates of
the held-out condition excluded from training), with Optuna hyperparameter
tuning inside each fold. Prediction intervals target 90 % coverage
(quantiles 0.05 and 0.95). Point metrics are R2, RMSE, MAE, MAPE, and
Max_Error; interval metrics are PICP, MWIP, Interval_Score, and pinball
losses at both interval bounds.

Outputs (per orientation): out-of-fold predictions, per-fold metrics, an
aggregate performance summary, and per-fold model artefacts (trained
weights, preprocessor, scaler, architecture metadata) for downstream SHAP
analysis.

Uncertainty quantification
──────────────────────────
The MDN outputs a K-component Gaussian mixture (π_k, μ_k, σ_k):

    p(y | x) = Σ_k  π_k · N(y; μ_k, σ_k²)

Point estimate  : μ̂  = Σ_k π_k · μ_k              (mixture mean)
Total variance  : σ̂² = Σ_k π_k·(σ_k² + μ_k²) − μ̂²  (law of total variance)
Prediction interval : Monte-Carlo samples → empirical quantiles

Training
────────
Early stopping on validation negative log-likelihood with best weights
restored; the final full-data refit trains a fixed epoch budget. Folds
within each orientation group run in parallel.
"""

import os
import copy
import threading
import warnings
import json
import joblib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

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
RANDOM_STATE = 42
COVERAGE     = 0.90
ALPHA_LO     = (1 - COVERAGE) / 2        # 0.05  → 5th-percentile
ALPHA_HI     = 1 - (1 - COVERAGE) / 2    # 0.95  → 95th-percentile

N_TRIALS       = 50    # Optuna trials per outer fold (n_jobs=1 enforced)
N_INNER_SPLITS = 5     # inner GroupKFold splits for Optuna
TRAIN_EPOCHS   = 500   # maximum epochs per model fit

# MDN
MDN_N_SAMPLES = 5_000  # MC samples for empirical PI

# Early stopping
EARLY_STOP_PATIENCE  = 30
EARLY_STOP_MIN_DELTA = 1e-4

# Feature importance
N_PERM_REPEATS = 30

# Threading
_physical_cores     = os.cpu_count() or 2
MAX_LOGO_THREADS    = max(1, _physical_cores - 1)   # for LOGO fold parallelism
# Ensure we don't oversubscribe on low-core systems
CPU_THREADS_PER_WORKER = max(1, min(2, _physical_cores // max(1, MAX_LOGO_THREADS)))

# ── Fixed feature specification ──────────────────────────────────────────────
SPLIT_COL   = 'OR'       # used only for group splitting
TARGET_COL  = 'UTS'
GROUP_COL   = 'Exp'

# Categorical input features → OneHotEncoded
CAT_FEATURES = ['SP', 'IP']

# Numeric input features → RobustScaled
NUM_FEATURES = ['NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS', 'FL']

# All model input features (OR excluded)
ALL_FEATURES = CAT_FEATURES + NUM_FEATURES   # order: OHE cols first

OR_TARGETS = ['X', 'Y', 'Z']

np.random.seed(RANDOM_STATE)
torch.manual_seed(RANDOM_STATE)


# ─────────────────────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
# Store original directory to restore later if needed
_original_dir = os.getcwd()
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("6-MDN_Output")
OUTPUT_DIR.mkdir(exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Load & validate data
# ─────────────────────────────────────────────────────────────────────────────
df = pd.read_excel(DATA_FILE)

# Validate required columns
required_cols = [SPLIT_COL, TARGET_COL, GROUP_COL] + ALL_FEATURES
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in data file: {missing}")

print(f"Loaded {len(df)} rows.  Features: {ALL_FEATURES}")
print(f"Target: {TARGET_COL}   Group: {GROUP_COL}   Split: {SPLIT_COL}")


# ─────────────────────────────────────────────────────────────────────────────
# 2. Partition into OR groups  (OR column never enters the model)
# ─────────────────────────────────────────────────────────────────────────────
Z  = {}    # full sub-DataFrame per OR value
XY = {}    # (X_features_df, y_series) per OR value

for or_value, group_df in df.groupby(SPLIT_COL):
    group_df     = group_df.reset_index(drop=True)
    Z[or_value]  = group_df
    XY[or_value] = (group_df[ALL_FEATURES], group_df[TARGET_COL])

print(f"\nFound {len(Z)} OR groups: {list(Z.keys())}")

# Validate that all required OR groups exist
missing_or = [or_val for or_val in OR_TARGETS if or_val not in XY]
if missing_or:
    raise ValueError(f"Missing required OR groups: {missing_or}")

for or_val in OR_TARGETS:
    X, y = XY[or_val]
    grp  = Z[or_val][GROUP_COL]
    print(f"  OR={or_val}: {len(y)} rows, {grp.nunique()} Exp groups")


# ─────────────────────────────────────────────────────────────────────────────
# 3. Performance metrics  (point  +  uncertainty)
# ─────────────────────────────────────────────────────────────────────────────
def mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """
    Mean Absolute Percentage Error.
    Returns 0.0 if all y_true values are zero to avoid NaN propagation.
    """
    mask = y_true != 0
    if not mask.any():
        return 0.0  # Fixed: return 0.0 instead of nan
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)


def picp(y_true: np.ndarray, y_lo: np.ndarray, y_hi: np.ndarray) -> float:
    return float(((y_true >= y_lo) & (y_true <= y_hi)).mean())


def mwip(y_lo: np.ndarray, y_hi: np.ndarray) -> float:
    return float(np.mean(y_hi - y_lo))


def interval_score(y_true: np.ndarray,
                   y_lo:   np.ndarray,
                   y_hi:   np.ndarray,
                   alpha:  float = 1 - COVERAGE) -> float:
    width  = y_hi - y_lo
    pen_lo = (2 / alpha) * np.maximum(0, y_lo - y_true)
    pen_hi = (2 / alpha) * np.maximum(0, y_true - y_hi)
    return float(np.mean(width + pen_lo + pen_hi))


def pinball_loss(y_true: np.ndarray, y_pred: np.ndarray, q: float) -> float:
    err = y_true - y_pred
    return float(np.mean(np.where(err >= 0, q * err, (q - 1) * err)))


def compute_all_metrics(y_true: np.ndarray,
                        y_pred: np.ndarray,
                        y_lo:   np.ndarray,
                        y_hi:   np.ndarray) -> dict:
    """
    Returns a dict with both point-estimate and uncertainty metrics.

    Point metrics
    ─────────────
    R2        : coefficient of determination
    RMSE      : root mean squared error
    MAE       : mean absolute error
    MAPE      : mean absolute percentage error (%)
    Max_Error : maximum absolute residual

    Uncertainty / interval metrics
    ──────────────────────────────
    PICP          : prediction interval coverage probability
    MWIP          : mean width of prediction interval
    Interval_Score: Winkler interval score (lower = better)
    Pinball_lo    : pinball loss at ALPHA_LO quantile
    Pinball_hi    : pinball loss at ALPHA_HI quantile
    """
    return {
        # ── Point metrics ────────────────────────────────────────────────────
        'R2'           : float(r2_score(y_true, y_pred)),
        'RMSE'         : float(np.sqrt(mean_squared_error(y_true, y_pred))),
        'MAE'          : float(mean_absolute_error(y_true, y_pred)),
        'MAPE'         : mape(y_true, y_pred),
        'Max_Error'    : float(np.max(np.abs(y_true - y_pred))),
        # ── Uncertainty metrics ──────────────────────────────────────────────
        'PICP'         : picp(y_true, y_lo, y_hi),
        'MWIP'         : mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo'   : pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi'   : pinball_loss(y_true, y_hi, ALPHA_HI),
    }


# ─────────────────────────────────────────────────────────────────────────────
# 4. Preprocessor (fixed feature order: CAT then NUM)
# ─────────────────────────────────────────────────────────────────────────────
def build_preprocessor(X: pd.DataFrame):
    """
    Build a ColumnTransformer that:
      • OneHotEncodes   CAT_FEATURES present in X
      • RobustScales    NUM_FEATURES present in X

    Returns
    -------
    pre          : fitted (or unfitted) ColumnTransformer
    cat_cols     : list of cat columns actually in X
    num_cols     : list of num columns actually in X
    ohe_names    : list of one-hot encoded column names (if any)
    num_indices  : indices of numeric columns in the transformed array
    """
    cat_cols = [c for c in CAT_FEATURES if c in X.columns]
    num_cols = [c for c in NUM_FEATURES if c in X.columns]

    transformers = []
    if cat_cols:
        transformers.append(
            ('ohe', OneHotEncoder(sparse_output=False,
                                  handle_unknown='ignore',
                                  drop='first'), cat_cols)
        )
    if num_cols:
        transformers.append(('num', 'passthrough', num_cols))

    pre = ColumnTransformer(transformers=transformers, remainder='drop')
    
    # Pre-fit to get column names and indices
    pre.fit(X)
    
    ohe_names = []
    if cat_cols:
        ohe_names = list(pre.named_transformers_['ohe'].get_feature_names_out(cat_cols))
    
    # Get indices for numeric columns
    # ColumnTransformer with 'passthrough' puts numeric columns after OHE columns
    n_ohe_cols = len(ohe_names)
    num_indices = list(range(n_ohe_cols, n_ohe_cols + len(num_cols)))
    
    return pre, cat_cols, num_cols, ohe_names, num_indices


# ─────────────────────────────────────────────────────────────────────────────
# 5. Dataset
# ─────────────────────────────────────────────────────────────────────────────
class UTSDataset(Dataset):
    def __init__(self, X: np.ndarray, y: np.ndarray):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32).view(-1, 1)

    def __len__(self):          return len(self.X)
    def __getitem__(self, idx): return self.X[idx], self.y[idx]


# ─────────────────────────────────────────────────────────────────────────────
# 6. Mixture Density Network
# ─────────────────────────────────────────────────────────────────────────────
class MixtureDensityNetwork(nn.Module):
    """
    Feed-forward MDN:
      backbone   : Linear → ReLU → Dropout  (one block per hidden layer)
      pi_head    : softmax  → mixture weights  (K values, sum to 1)
      mu_head    : unconstrained mixture means (K values)
      sigma_head : softplus mixture std devs   (K values, strictly > 0)
    """

    def __init__(self, input_dim: int, hidden_dims: list,
                 dropout_rate: float, n_components: int):
        super().__init__()
        self.n_components = n_components

        layers, in_dim = [], input_dim
        for h_dim in hidden_dims:
            layers += [nn.Linear(in_dim, h_dim), nn.ReLU(),
                       nn.Dropout(dropout_rate)]
            in_dim = h_dim
        self.backbone   = nn.Sequential(*layers)
        self.pi_head    = nn.Linear(in_dim, n_components)
        self.mu_head    = nn.Linear(in_dim, n_components)
        self.sigma_head = nn.Linear(in_dim, n_components)

    def forward(self, x):
        features = self.backbone(x)
        pi    = F.softmax(self.pi_head(features),    dim=-1)           # (B, K)
        mu    = self.mu_head(features)                                  # (B, K)
        sigma = F.softplus(self.sigma_head(features)) + 1e-6           # (B, K)
        return pi, mu, sigma


def mdn_nll_loss(pi: torch.Tensor,
                 mu: torch.Tensor,
                 sigma: torch.Tensor,
                 y: torch.Tensor) -> torch.Tensor:
    """Mean negative log-likelihood of a Gaussian mixture (log-sum-exp stable)."""
    y         = y.expand_as(mu)
    log_gauss = (-0.5 * ((y - mu) / sigma) ** 2
                 - torch.log(sigma)
                 - 0.5 * np.log(2 * np.pi))
    log_mix   = torch.log(pi + 1e-8) + log_gauss
    log_prob  = torch.logsumexp(log_mix, dim=-1)
    return -log_prob.mean()


# ─────────────────────────────────────────────────────────────────────────────
# 7. Train one MDN
# ─────────────────────────────────────────────────────────────────────────────
def train_model(X_tr_arr: np.ndarray,
                y_tr_arr: np.ndarray,
                X_va_arr: np.ndarray,
                y_va_arr: np.ndarray,
                params: dict,
                seed: int = RANDOM_STATE,
                early_stopping: bool = True):
    """
    Train a MixtureDensityNetwork on pre-scaled numpy arrays.

    Returns
    -------
    model   : trained MDN (eval mode, best-epoch weights restored when ES active)
    val_nll : best validation NLL (or final NLL if early_stopping=False)
    """
    torch.manual_seed(seed)

    hidden_dims  = [params[f"n_units_l{i}"] for i in range(params["n_layers"])]
    n_components = params["n_components"]

    train_loader = DataLoader(
        UTSDataset(X_tr_arr, y_tr_arr),
        batch_size=params['batch_size'],
        shuffle=True,
    )
    model     = MixtureDensityNetwork(
                    X_tr_arr.shape[1], hidden_dims,
                    params['dropout'], n_components)
    optimizer = optim.Adam(model.parameters(),
                           lr=params['lr'],
                           weight_decay=params['wd'])

    vx = torch.tensor(X_va_arr, dtype=torch.float32)
    vy = torch.tensor(y_va_arr, dtype=torch.float32).view(-1, 1)

    best_val_nll     = float('inf')
    best_weights     = None
    patience_counter = 0

    for epoch in range(TRAIN_EPOCHS):
        model.train()
        for bx, by in train_loader:
            optimizer.zero_grad()
            pi, mu, sigma = model(bx)
            loss = mdn_nll_loss(pi, mu, sigma, by)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()

        model.eval()
        with torch.no_grad():
            pi_v, mu_v, sigma_v = model(vx)
            val_nll = mdn_nll_loss(pi_v, mu_v, sigma_v, vy).item()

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
            # When not using early stopping, still track the best performance
            if val_nll < best_val_nll:
                best_val_nll = val_nll
                best_weights = copy.deepcopy(model.state_dict())

    # Restore best weights if they exist (for both early_stopping cases)
    if best_weights is not None:
        model.load_state_dict(best_weights)

    model.eval()
    return model, best_val_nll


# ─────────────────────────────────────────────────────────────────────────────
# 8. MDN prediction helpers
# ─────────────────────────────────────────────────────────────────────────────
def predict_mixture_params(model: MixtureDensityNetwork,
                           X_arr: np.ndarray):
    """Returns (pi, mu, sigma) numpy arrays, each shape (N, K)."""
    model.eval()
    with torch.no_grad():
        tx = torch.tensor(X_arr, dtype=torch.float32)
        pi, mu, sigma = model(tx)
    return pi.numpy(), mu.numpy(), sigma.numpy()


def predict_intervals(model: MixtureDensityNetwork,
                      X_arr: np.ndarray,
                      n_samples: int = MDN_N_SAMPLES,
                      rng: np.random.Generator = None):
    """
    Mixture mean + MC prediction intervals.

    Returns
    -------
    mu_mix : mixture mean  (N,)
    y_lo   : lower PI bound (N,)
    y_hi   : upper PI bound (N,)
    """
    if rng is None:
        rng = np.random.default_rng(RANDOM_STATE)

    pi_np, mu_np, sigma_np = predict_mixture_params(model, X_arr)
    N, K = pi_np.shape

    mu_mix = (pi_np * mu_np).sum(axis=1)

    comp_idx  = np.array([rng.choice(K, size=n_samples, p=pi_np[i])
                          for i in range(N)])
    mu_sel    = mu_np[np.arange(N)[:, None], comp_idx]
    sigma_sel = sigma_np[np.arange(N)[:, None], comp_idx]
    samples   = rng.standard_normal((N, n_samples)) * sigma_sel + mu_sel

    y_lo = np.quantile(samples, ALPHA_LO, axis=1)
    y_hi = np.quantile(samples, ALPHA_HI, axis=1)
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)

    return mu_mix, y_lo, y_hi


# ─────────────────────────────────────────────────────────────────────────────
# 8b. Permutation feature importance
# ─────────────────────────────────────────────────────────────────────────────
def compute_permutation_importance(
        model: MixtureDensityNetwork,
        X_arr: np.ndarray,
        y_arr: np.ndarray,
        feature_names: list,
        n_repeats: int = N_PERM_REPEATS,
        rng_seed: int = RANDOM_STATE,
) -> pd.DataFrame:
    """
    Model-agnostic permutation importance using MSE of the mixture mean.

    Returns pd.DataFrame sorted by importance descending with columns:
        feature, importance, importance_std, importance_norm, rank
    """
    # Use a fixed seed for reproducibility
    rng = np.random.default_rng(rng_seed)
    model.eval()

    pi_b, mu_b, _ = predict_mixture_params(model, X_arr)
    mu_mix_base   = (pi_b * mu_b).sum(axis=1)
    baseline_mse  = float(np.mean((y_arr - mu_mix_base) ** 2))

    importances, importances_std = [], []

    for j in range(X_arr.shape[1]):
        repeat_scores = []
        # Set a per-feature seed for reproducibility
        feature_rng = np.random.default_rng(rng_seed + j * 1000)
        for _ in range(n_repeats):
            X_perm       = X_arr.copy()
            perm_idx     = feature_rng.permutation(len(X_perm))
            X_perm[:, j] = X_perm[perm_idx, j]
            pi_p, mu_p, _ = predict_mixture_params(model, X_perm)
            mu_mix_p       = (pi_p * mu_p).sum(axis=1)
            repeat_scores.append(float(np.mean((y_arr - mu_mix_p) ** 2)))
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
# 9. Inner CV objective for Optuna  (n_jobs=1 enforced at study.optimize)
# ─────────────────────────────────────────────────────────────────────────────
def inner_cv_objective(params: dict,
                       X_tr_scaled: np.ndarray,
                       y_tr: np.ndarray,
                       groups_tr: np.ndarray,
                       fold_seed: int) -> float:
    """
    GroupKFold CV on the LOGO training fold; returns mean interval score.
    """
    gkf    = GroupKFold(n_splits=min(N_INNER_SPLITS, len(np.unique(groups_tr))))
    scores = []

    for split_seed, (in_tr_idx, in_val_idx) in enumerate(
            gkf.split(X_tr_scaled, y_tr, groups=groups_tr)):

        X_in_tr = X_tr_scaled[in_tr_idx]
        X_in_va = X_tr_scaled[in_val_idx]
        y_in_tr = y_tr[in_tr_idx]
        y_in_va = y_tr[in_val_idx]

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
# 10. Process one LOGO fold  (designed to run inside a thread)
# ─────────────────────────────────────────────────────────────────────────────
def _process_fold(fold_idx: int,
                  tr_idx: np.ndarray,
                  te_idx: np.ndarray,
                  groups: np.ndarray,
                  X_all: pd.DataFrame,
                  y_all: pd.Series,
                  or_value: str,
                  n_groups: int,
                  or_dir: Path,
                  print_lock: threading.Lock) -> tuple:
    """
    Run one LOGO fold:
      • fit preprocessor + scaler on training split
      • Optuna inner-CV tuning (n_jobs=1)
      • train final fold model
      • compute OOF predictions + ALL metrics (point + uncertainty)
      • save the fold model + preprocessor + scaler + arch metadata
        under or_dir/fold_<kk>/  (for later SHAP analysis on held-out rows)

    Returns
    -------
    (oof_records, fold_metric_dict, best_params)
    """
    # Thread-local PyTorch threading cap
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

    # ── Preprocess (fit on training fold only) ───────────────────────────────
    pre, cat_cols, num_cols, ohe_names, num_indices = build_preprocessor(X_tr_raw)
    X_tr_enc = pre.transform(X_tr_raw)
    X_te_enc = pre.transform(X_te_raw)

    # ── Scale numeric block (fit on outer train fold) ────────────────────────
    outer_scaler = RobustScaler()
    X_tr_scaled  = X_tr_enc.copy()
    X_te_scaled  = X_te_enc.copy()
    if num_indices:
        X_tr_scaled[:, num_indices] = outer_scaler.fit_transform(
            X_tr_enc[:, num_indices])
        X_te_scaled[:, num_indices] = outer_scaler.transform(
            X_te_enc[:, num_indices])

    # ── Optuna inner-CV (n_jobs=1 → single worker) ───────────────────────────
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
            fold_seed=RANDOM_STATE + fold_idx * 1000,
        )

    try:
        study = optuna.create_study(
            direction='minimize',
            sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
            study_name=f"OR_{or_value}_fold{fold_idx}",
        )
        study.optimize(optuna_obj, n_trials=N_TRIALS,
                       n_jobs=1, show_progress_bar=False)
        best_p = dict(study.best_params)
    except Exception as e:
        with print_lock:
            print(f"  [OR={or_value}] Fold {fold_idx} Optuna failed: {e}")
        # Use default parameters as fallback
        best_p = {
            'n_layers': 2,
            'n_components': 3,
            'dropout': 0.1,
            'lr': 0.001,
            'wd': 0.0001,
            'batch_size': 16,
            'n_units_l0': 64,
            'n_units_l1': 32,
        }

    # Ensure n_units_lX keys are present
    n_layers = best_p['n_layers']
    for i in range(n_layers):
        key = f"n_units_l{i}"
        if key not in best_p:
            best_p[key] = study.best_trial.params.get(key, 64) if 'study' in locals() else 64

    # ── Train fold model ─────────────────────────────────────────────────────
    model, fold_nll = train_model(
        X_tr_scaled, y_tr,
        X_te_scaled, y_te,
        best_p,
        seed=RANDOM_STATE + fold_idx,
    )

    rng = np.random.default_rng(RANDOM_STATE + fold_idx)
    mu_te, y_lo, y_hi = predict_intervals(model, X_te_scaled, rng=rng)

    # ── Save fold model + preprocessor + scaler + arch (for SHAP later) ───────
    fold_dir = or_dir / f"fold_{fold_idx:02d}"
    fold_dir.mkdir(parents=True, exist_ok=True)

    torch.save(model.state_dict(), str(fold_dir / "model_fold.pt"))
    joblib.dump(pre,           fold_dir / "preprocessor_fold.pkl")
    joblib.dump(outer_scaler,  fold_dir / "scaler_fold.pkl")

    fold_feature_names_enc = ohe_names + num_cols
    fold_arch = {
        'input_dim'              : int(X_tr_scaled.shape[1]),
        'hidden_dims'            : [best_p[f"n_units_l{i}"] for i in range(n_layers)],
        'dropout'                : float(best_p['dropout']),
        'n_components'           : int(best_p['n_components']),
        'held_out_group'         : str(held_out_group),
        'tr_indices'             : tr_idx.tolist(),
        'te_indices'             : te_idx.tolist(),
        'num_col_indices_in_enc' : num_indices,
        'feature_names_enc'      : fold_feature_names_enc,
        'ohe_names'              : ohe_names,
        'num_features'           : num_cols,
        'cat_features'           : cat_cols,
        'val_nll'                : float(fold_nll),
        'n_train'                : int(len(tr_idx)),
        'n_test'                 : int(len(te_idx)),
    }
    with open(fold_dir / "fold_arch.json", 'w') as f:
        json.dump(fold_arch, f, indent=2, cls=_NumpyEncoder)

    # ── OOF records ──────────────────────────────────────────────────────────
    oof_records = []
    for i, orig_idx in enumerate(te_idx):
        oof_records.append({
            'orig_idx'      : int(orig_idx),
            'Exp_group'     : str(held_out_group),
            'y_true'        : float(y_te[i]),
            'y_pred_mu'     : float(mu_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        })

    # ── Fold metrics: point + uncertainty ────────────────────────────────────
    fm = compute_all_metrics(y_te, mu_te, y_lo, y_hi)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))
    fm['val_nll']     = float(fold_nll)

    with print_lock:
        print(f"  [OR={or_value}] Fold {fold_idx+1:2d}/{n_groups}"
              f"  (group={held_out_group})"
              f"  R2={fm['R2']:.3f}"
              f"  RMSE={fm['RMSE']:.2f}"
              f"  PICP={fm['PICP']:.3f}"
              f"  IS={fm['Interval_Score']:.2f}"
              f"  NLL={fold_nll:.4f}"
              f"  K={best_p['n_components']}"
              f"  → {fold_dir.name}/")

    return oof_records, fm, best_p


# ─────────────────────────────────────────────────────────────────────────────
# 11. Per-OR training function  (sequential over OR; parallel LOGO folds)
# ─────────────────────────────────────────────────────────────────────────────
def train_or_group(or_value: str,
                   results_store: dict,
                   print_lock: threading.Lock) -> None:
    """
    Full LOGO pipeline for one OR group using MDN.

    LOGO folds are dispatched to a ThreadPoolExecutor with up to
    MAX_LOGO_THREADS workers.  Each fold thread is self-contained: it fits
    its own preprocessor/scaler, runs Optuna (n_jobs=1), trains the model,
    and returns predictions + metrics.
    """
    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    X_all  = XY[or_value][0].reset_index(drop=True)
    y_all  = XY[or_value][1].reset_index(drop=True)
    groups = Z[or_value][GROUP_COL].reset_index(drop=True).values
    n_groups = len(np.unique(groups))

    with print_lock:
        print(f"\n[OR={or_value}] Starting LOGO"
              f" ({n_groups} folds, up to {MAX_LOGO_THREADS} parallel threads) …")

    logo = LeaveOneGroupOut()

    # Build fold index list upfront
    fold_splits = list(logo.split(X_all, y_all, groups=groups))

    oof_records_all  = []
    fold_metrics_all = []
    fold_params_all  = []

    # ── Parallelise LOGO folds across N_CORES-1 threads ──────────────────────
    with ThreadPoolExecutor(max_workers=MAX_LOGO_THREADS) as executor:
        future_to_fold = {
            executor.submit(
                _process_fold,
                fold_idx, tr_idx, te_idx,
                groups, X_all, y_all,
                or_value, n_groups, or_dir, print_lock,
            ): fold_idx
            for fold_idx, (tr_idx, te_idx) in enumerate(fold_splits)
        }

        for future in as_completed(future_to_fold):
            fold_idx = future_to_fold[future]
            try:
                oof_recs, fm, best_p = future.result()
                oof_records_all.append((fold_idx, oof_recs))
                fold_metrics_all.append(fm)
                fold_params_all.append(best_p)
            except Exception as exc:
                with print_lock:
                    print(f"  [OR={or_value}] Fold {fold_idx} FAILED: {exc}")

    # ── Aggregate OOF records correctly ──────────────────────────────────────
    # First, collect all records with their original indices
    all_records = []
    for _, recs in oof_records_all:
        all_records.extend(recs)
    
    # Sort by original index to reconstruct the original order
    oof_df = pd.DataFrame(all_records).sort_values('orig_idx').reset_index(drop=True)
    
    oof_y_true = oof_df['y_true'].values
    oof_y_pred = oof_df['y_pred_mu'].values
    oof_y_lo   = oof_df['y_pred_lo'].values
    oof_y_hi   = oof_df['y_pred_hi'].values

    oof_metrics = compute_all_metrics(oof_y_true, oof_y_pred, oof_y_lo, oof_y_hi)

    # ── Print full OOF metric table ───────────────────────────────────────────
    with print_lock:
        print(f"\n[OR={or_value}] ── OOF Performance (LOGO overall) ──")
        print(f"  {'Metric':<20s}  {'Value':>12s}")
        print(f"  {'-'*34}")
        print(f"  {'--- Point metrics ---':<20s}")
        for key in ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']:
            print(f"  {key:<20s}  {oof_metrics[key]:>12.4f}")
        print(f"  {'--- Uncertainty metrics ---':<20s}")
        for key in ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']:
            print(f"  {key:<20s}  {oof_metrics[key]:>12.4f}")
        print(f"  {'-'*34}")

    # ── Aggregate best params (median floats, mode ints/categoricals) ─────────
    if fold_params_all:
        int_keys  = ['n_layers', 'n_components', 'batch_size']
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
    else:
        # Fallback parameters if all folds failed
        final_params = {
            'n_layers': 2,
            'n_components': 3,
            'dropout': 0.1,
            'lr': 0.001,
            'wd': 0.0001,
            'batch_size': 16,
            'n_units_l0': 64,
            'n_units_l1': 32,
        }
        final_n_layers = 2

    with print_lock:
        print(f"[OR={or_value}] Final model params (median across folds):"
              f" {final_params}")

    # ── Retrain final model on ALL data ──────────────────────────────────────
    pre_final, cat_cols_f, num_cols_f, ohe_names_f, num_idx_final = build_preprocessor(X_all)
    X_all_enc = pre_final.transform(X_all)

    sc_final     = RobustScaler()
    X_all_scaled = X_all_enc.copy()
    if num_idx_final:
        X_all_scaled[:, num_idx_final] = sc_final.fit_transform(
            X_all_enc[:, num_idx_final])

    # Use a validation split from the training data (80/20) for monitoring
    n_train = int(0.8 * len(X_all_scaled))
    indices = np.random.permutation(len(X_all_scaled))
    train_idx, val_idx = indices[:n_train], indices[n_train:]
    
    final_model, final_nll = train_model(
        X_all_scaled[train_idx], y_all.values[train_idx],
        X_all_scaled[val_idx], y_all.values[val_idx],
        final_params,
        seed=RANDOM_STATE,
        early_stopping=True,  # Use early stopping for final model too
    )

    # ── Build encoded feature names ───────────────────────────────────────────
    feature_names_enc = ohe_names_f + num_cols_f

    # ── Save outputs ──────────────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)
    if fold_metrics_all:
        pd.DataFrame(fold_metrics_all).to_csv(or_dir / "fold_metrics.csv", index=False)

    torch.save(final_model.state_dict(), str(or_dir / "model_mdn.pt"))

    joblib.dump(pre_final, or_dir / "preprocessor.pkl")
    joblib.dump(sc_final,  or_dir / "scaler_numeric.pkl")

    arch = {
        'input_dim'              : int(X_all_scaled.shape[1]),
        'hidden_dims'            : [final_params[f"n_units_l{i}"]
                                    for i in range(final_n_layers)],
        'dropout'                : float(final_params['dropout']),
        'n_components'           : int(final_params['n_components']),
        'cat_features'           : cat_cols_f,
        'num_features'           : num_cols_f,
        'feature_names_enc'      : feature_names_enc,
        'num_col_indices_in_enc' : num_idx_final,
        'ohe_names'              : ohe_names_f,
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
    }
    with open(or_dir / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    with print_lock:
        print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/")

    # ── Feature importance (permutation, on full dataset) ─────────────────────
    with print_lock:
        print(f"[OR={or_value}] Computing permutation feature importance …")

    fi_df = compute_permutation_importance(
        final_model,
        X_all_scaled,
        y_all.values,
        feature_names_enc,
        n_repeats=N_PERM_REPEATS,
        rng_seed=RANDOM_STATE,
    )
    fi_df.to_csv(or_dir / "feature_importance.csv", index=False)

    fi_dict = {
        'OR'          : or_value,
        'n_repeats'   : N_PERM_REPEATS,
        'baseline_ref': 'MSE of µ_mix (mixture mean) on full training data',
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
# 12. Main: sequential OR loop
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*70}")
print("Stage-1 MDN Pipeline")
print(f"{'='*70}")
print(f"Model          : MixtureDensityNetwork (K Gaussian components)")
print(f"Outer CV       : LeaveOneGroupOut (LOGO)")
print(f"Inner CV       : GroupKFold(k={N_INNER_SPLITS})")
print(f"Optuna trials  : {N_TRIALS} per fold  |  n_jobs=1 (single worker)")
print(f"Coverage target: {COVERAGE*100:.0f}%  (MC PI via {MDN_N_SAMPLES:,} samples)")
print(f"LOGO threads   : up to {MAX_LOGO_THREADS} (= cpu_count − 1 = "
      f"{_physical_cores} − 1)")
print(f"PyTorch threads: {CPU_THREADS_PER_WORKER} per training thread")
print(f"Early stopping : patience={EARLY_STOP_PATIENCE}  "
      f"min_delta={EARLY_STOP_MIN_DELTA}")
print(f"Input features : {ALL_FEATURES}")
print(f"  Categorical  : {CAT_FEATURES}  → OneHotEncoded (drop='first')")
print(f"  Numeric      : {NUM_FEATURES}  → RobustScaler")
print(f"  Excluded     : [OR]  (split only, never in model)")
print(f"OR groups      : {OR_TARGETS}  (trained SEQUENTIALLY)")
print(f"Point metrics  : R², RMSE, MAE, MAPE, Max_Error")
print(f"Interval metrics: PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi")
print('='*70)

torch.set_num_interop_threads(1)

results_store = {}
print_lock    = threading.Lock()

# ── Sequential training: OR groups one after the other ───────────────────────
for or_val in OR_TARGETS:
    if or_val not in XY:
        print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
        continue
    train_or_group(or_val, results_store, print_lock)


# ─────────────────────────────────────────────────────────────────────────────
# 13. Combined OOF summary (all OR groups, all metrics)
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*70}")
print("Combined OOF Performance Summary  (LOGO — MDN)")
print('='*70)

POINT_KEYS    = ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']
INTERVAL_KEYS = ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']

rows = []
for or_val in OR_TARGETS:
    if or_val not in results_store:
        continue
    r  = results_store[or_val]
    om = r['oof_metrics']
    row = {
        'OR'     : or_val,
        'N_rows' : r['n_rows'],
        'N_groups': r['n_groups'],
    }
    for k in POINT_KEYS + INTERVAL_KEYS:
        row[k] = om.get(k, float('nan'))
    rows.append(row)

if rows:
    summary_df = pd.DataFrame(rows)

    # Print with section headers
    print("\n── Point Metrics ──")
    pt_cols = ['OR', 'N_rows', 'N_groups'] + POINT_KEYS
    print(summary_df[pt_cols].to_string(index=False, float_format=lambda x: f"{x:.4f}" if not np.isnan(x) else "NaN"))

    print("\n── Interval / Uncertainty Metrics ──")
    iv_cols = ['OR', 'N_rows', 'N_groups'] + INTERVAL_KEYS
    print(summary_df[iv_cols].to_string(index=False, float_format=lambda x: f"{x:.4f}" if not np.isnan(x) else "NaN"))

    summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
    print(f"\nCombined summary saved → {OUTPUT_DIR / 'combined_performance.csv'}")
else:
    print("No results to summarize.")


# ─────────────────────────────────────────────────────────────────────────────
# 14. Combined feature importance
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
    print(f"\nCombined feature importance → "
          f"{OUTPUT_DIR / 'combined_feature_importance.csv'}")

    try:
        pivot = combined_fi.pivot_table(
            index='feature', columns='OR', values='importance_norm', aggfunc='first'
        ).rename_axis(None, axis=1).rename_axis('feature')
        pivot['mean_norm'] = pivot.mean(axis=1)
        pivot = pivot.sort_values('mean_norm', ascending=False)
        print("\nNormalised permutation importance (0–1) per OR group:")
        print(pivot.round(3).to_string())
    except Exception as e:
        print(f"Could not create pivot table: {e}")
else:
    print("\nNo feature importance files found to combine.")


# Restore original directory
os.chdir(_original_dir)

print(f"\n{'='*70}")
print("Done.  All outputs saved under  6-MDN_Output/")
print("  OR_X/, OR_Y/, OR_Z/  each contain:")
print("    model_mdn.pt              ← MDN state-dict (final, trained on ALL data)")
print("    model_arch.json           ← architecture + features + metadata")
print("    preprocessor.pkl          ← fitted OHE encoder (SP, IP)")
print("    scaler_numeric.pkl        ← fitted RobustScaler (NT … FL)")
print("    oof_predictions.csv       ← LOGO OOF (y_true, y_pred_mu, lo, hi)")
print("    fold_metrics.csv          ← per-fold: R², RMSE, MAE, MAPE, Max_Error,")
print("                                            PICP, MWIP, IS, Pinball, NLL")
print("    performance.json          ← full summary + final params")
print("    feature_importance.csv    ← permutation importance (ranked)")
print("    feature_importance.json   ← same as JSON with metadata")
print("    fold_00/, fold_01/, …     ← per-fold SHAP-ready artefacts:")
print("        model_fold.pt           ← fold MDN state-dict")
print("        preprocessor_fold.pkl   ← OHE fitted on fold training data")
print("        scaler_fold.pkl         ← RobustScaler fitted on fold training data")
print("        fold_arch.json          ← arch + held-out indices + feature names")
print("  combined_performance.csv          ← cross-OR comparison")
print("  combined_feature_importance.csv   ← all OR groups × features")
print()
print("SHAP analysis: use fold_*/ models directly on each fold's held-out rows")
print("  — no separate fold-retraining pass is needed anymore.")
print('='*70)