# -*- coding: utf-8 -*-
"""
1-MCD-OR.py
─────────────────────────────────────────────────────────────────────────────
Monte Carlo dropout (MCD) for UTS prediction with uncertainty intervals,
trained separately per print orientation (X, Y, Z).
Reads Raw-Data-Set.xlsx from the working folder.

Input features (fixed, in this exact order)
────────────────────────────────────────────
    SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL

Grouping / splitting column
───────────────────────────
    OR  — splits the dataset into three independent groups (X, Y, Z).
           OR is NEVER passed as a model input feature.

Target
──────
    UTS: ultimate tensile strength in MPa (continuous regression target)

Experiment group column (used for LOGO CV)
──────────────────────────────────────────
    Exp  — integer / string experiment labels used by LeaveOneGroupOut

OOF performance metrics reported
─────────────────────────────────
  Point metrics
    R2            Coefficient of determination
    RMSE          Root mean squared error
    MAE           Mean absolute error
    MAPE          Mean absolute percentage error  (%)
    Max_Error     Maximum absolute error

  Uncertainty / interval metrics  (at the chosen COVERAGE level)
    PICP          Prediction Interval Coverage Probability
    MWIP          Mean Width of Prediction Interval
    Interval_Score  Winkler interval score
    Pinball_lo    Pinball loss at ALPHA_LO quantile (lower bound)
    Pinball_hi    Pinball loss at ALPHA_HI quantile (upper bound)

All ten metrics are produced at three levels
    1. Per LOGO fold          → fold_metrics.csv
    2. OOF aggregate          → performance.json  /  printed to console
    3. Cross-OR summary       → combined_performance.csv

Uncertainty quantification
──────────────────────────
  T stochastic forward passes with dropout active:
    μ      = mean over T samples            (point prediction)
    σ      = std  over T samples            (predictive uncertainty)
    y_lo   = μ - z_{α/2} · σ               (lower PI bound)
    y_hi   = μ + z_{α/2} · σ               (upper PI bound)

  where  z_{α/2} = scipy.stats.norm.ppf(ALPHA_HI)

Validation
──────────
  Leave-one-group-out cross-validation grouped by Exp
  (leave-one-experiment-out: all 3 replicates of the held-out condition
  are excluded from training), with Optuna hyperparameter tuning inside
  each fold. Each orientation group is trained in turn; folds within a
  group run in parallel.
"""

import os
import copy
import time
import threading
import warnings
import json
import joblib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pandas as pd
import scipy.stats as st
from sklearn.metrics import (
    r2_score, mean_squared_error, mean_absolute_error,
    max_error as sklearn_max_error,
)

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader

from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.preprocessing import OneHotEncoder, RobustScaler
from sklearn.compose import ColumnTransformer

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
COVERAGE        = 0.90                           # target PI coverage (90 %)
ALPHA_LO        = (1 - COVERAGE) / 2            # 0.05  → lower tail
ALPHA_HI        = 1 - (1 - COVERAGE) / 2        # 0.95  → upper tail
Z_SCORE         = float(st.norm.ppf(ALPHA_HI))  # ≈ 1.645 for 90 % PI

N_TRIALS        = 50     # Optuna trials per outer fold
N_INNER_SPLITS  = 5      # inner GroupKFold splits for Optuna
TRAIN_EPOCHS    = 500    # maximum epochs per model fit (matches MDN)
MC_SAMPLES      = 100    # stochastic forward passes at inference
CPU_THREADS_PER_WORKER = 2   # torch intra-op threads per training thread

# ── Early stopping (matches MDN) ─────────────────────────────────────────────
EARLY_STOP_PATIENCE  = 30
EARLY_STOP_MIN_DELTA = 1e-4

# ── Status monitoring ────────────────────────────────────────────────────────
LOG_EVERY_N_EPOCHS = 50     # print a status line every N epochs during training

# ── Checkpoint / resume ──────────────────────────────────────────────────────
# If True, an OR group whose performance.json + model_mcd.pt already exist is
# skipped entirely, and any individual LOGO fold whose fold_arch.json already
# exists is loaded from disk instead of being retrained. This lets a crashed /
# interrupted run be restarted without losing completed work.
RESUME = True

# ── Parallelism ──────────────────────────────────────────────────────────────
# LOGO folds within each OR group are parallelised across this many threads.
# Capped at (N_CORES - 1) so the OS scheduler always has one free core.
N_FOLD_WORKERS = max(1, (os.cpu_count() or 1) - 1)

OR_TARGETS      = ['X', 'Y', 'Z']

np.random.seed(RANDOM_STATE)
torch.manual_seed(RANDOM_STATE)


# ─────────────────────────────────────────────────────────────────────────────
# Column definitions  (enforced — not inferred from the file)
# ─────────────────────────────────────────────────────────────────────────────
TARGET_COL  = 'UTS'
GROUP_COL   = 'Exp'
SPLIT_COL   = 'OR'          # used ONLY to partition groups — never a feature

# Ordered list of model input features (OR excluded)
FEATURE_COLS = ['SP', 'IP', 'NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS', 'FL']

# Categorical columns that receive one-hot encoding
CAT_COLS_GLOBAL = ['SP', 'IP']
# Numeric columns (everything else in FEATURE_COLS)
NUM_COLS_GLOBAL = [c for c in FEATURE_COLS if c not in CAT_COLS_GLOBAL]


# ─────────────────────────────────────────────────────────────────────────────
# Paths
# ─────────────────────────────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("5-MCD_Output")
OUTPUT_DIR.mkdir(exist_ok=True)


# ─────────────────────────────────────────────────────────────────────────────
# 1. Load & validate data
# ─────────────────────────────────────────────────────────────────────────────
df = pd.read_excel(DATA_FILE)

required_cols = [TARGET_COL, GROUP_COL, SPLIT_COL] + FEATURE_COLS
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(
        f"The following required columns are absent from '{DATA_FILE}': {missing}\n"
        f"Found columns: {list(df.columns)}"
    )

print("Input features  :", FEATURE_COLS)
print(f"  → Categorical : {CAT_COLS_GLOBAL}  (one-hot encoded)")
print(f"  → Numeric     : {NUM_COLS_GLOBAL}  (RobustScaler)")
print(f"Target          : {TARGET_COL}")
print(f"Group (LOGO)    : {GROUP_COL}")
print(f"Split (OR)      : {SPLIT_COL}  — used for partitioning only, not a feature\n")


# ─────────────────────────────────────────────────────────────────────────────
# 2. Partition dataset into OR groups
#    XY[or_val] = (X_df, y_series)  — features & target only (OR excluded)
#    Z[or_val]  = full group sub-dataframe (includes Exp for LOGO)
# ─────────────────────────────────────────────────────────────────────────────
Z  = {}
XY = {}
for or_value, group_df in df.groupby(SPLIT_COL):
    group_df              = group_df.reset_index(drop=True)
    Z[or_value]           = group_df
    XY[or_value]          = (
        group_df[FEATURE_COLS],   # <-- only the 12 model features
        group_df[TARGET_COL],
    )

print(f"Found {len(Z)} OR groups: {list(Z.keys())}")
for or_val in OR_TARGETS:
    if or_val in XY:
        X, y = XY[or_val]
        grp  = Z[or_val][GROUP_COL]
        print(f"  OR={or_val}: {len(y)} rows, {grp.nunique()} Exp groups, "
              f"{X.shape[1]} input features")


# ─────────────────────────────────────────────────────────────────────────────
# 3. Performance metrics
#    Point metrics  : R2, RMSE, MAE, MAPE, Max_Error
#    Interval metrics: PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi
# ─────────────────────────────────────────────────────────────────────────────
def _mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Mean Absolute Percentage Error (%).  Rows where y_true == 0 are skipped."""
    mask = y_true != 0
    if mask.sum() == 0:
        return float('nan')
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)


def compute_point_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict:
    """
    Compute point-prediction performance metrics.

    Returns
    -------
    dict with keys: R2, RMSE, MAE, MAPE, Max_Error
    """
    return {
        'R2'        : float(r2_score(y_true, y_pred)),
        'RMSE'      : float(np.sqrt(mean_squared_error(y_true, y_pred))),
        'MAE'       : float(mean_absolute_error(y_true, y_pred)),
        'MAPE'      : _mape(y_true, y_pred),
        'Max_Error' : float(sklearn_max_error(y_true, y_pred)),
    }


def picp(y_true: np.ndarray, y_lo: np.ndarray, y_hi: np.ndarray) -> float:
    return float(((y_true >= y_lo) & (y_true <= y_hi)).mean())


def mwip(y_lo: np.ndarray, y_hi: np.ndarray) -> float:
    return float(np.mean(y_hi - y_lo))


def interval_score(y_true: np.ndarray,
                   y_lo: np.ndarray,
                   y_hi: np.ndarray,
                   alpha: float = 1 - COVERAGE) -> float:
    """Winkler interval score (lower is better)."""
    width  = y_hi - y_lo
    pen_lo = (2 / alpha) * np.maximum(0, y_lo - y_true)
    pen_hi = (2 / alpha) * np.maximum(0, y_true - y_hi)
    return float(np.mean(width + pen_lo + pen_hi))


def pinball_loss(y_true: np.ndarray, y_pred: np.ndarray, q: float) -> float:
    err = y_true - y_pred
    return float(np.mean(np.where(err >= 0, q * err, (q - 1) * err)))


def compute_interval_metrics(y_true: np.ndarray,
                             y_lo: np.ndarray,
                             y_hi: np.ndarray) -> dict:
    """
    Compute prediction-interval performance metrics.

    Returns
    -------
    dict with keys: PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi
    """
    return {
        'PICP'          : picp(y_true, y_lo, y_hi),
        'MWIP'          : mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo'    : pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi'    : pinball_loss(y_true, y_hi, ALPHA_HI),
    }


def compute_all_metrics(y_true: np.ndarray,
                        y_pred_mu: np.ndarray,
                        y_lo: np.ndarray,
                        y_hi: np.ndarray) -> dict:
    """
    Merge point metrics (on μ) and interval metrics into one flat dict.
    Ordered as:  R2, RMSE, MAE, MAPE, Max_Error,
                 PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi
    """
    pt  = compute_point_metrics(y_true, y_pred_mu)
    itvl= compute_interval_metrics(y_true, y_lo, y_hi)
    return {**pt, **itvl}   # point first, then interval


# ─────────────────────────────────────────────────────────────────────────────
# 4. Preprocessor builder
#    Fits OHE on SP, IP (categorical) and passes numeric cols through.
#    Only FEATURE_COLS are transformed — OR is never passed in.
# ─────────────────────────────────────────────────────────────────────────────
def build_preprocessor(X: pd.DataFrame):
    """
    Build a ColumnTransformer for the feature DataFrame X.

    Categorical columns (SP, IP) → OneHotEncoder (drop first, ignore unknown).
    Numeric columns               → passthrough (scaled later via RobustScaler).

    Returns
    -------
    pre      : unfitted ColumnTransformer
    cat_cols : list of categorical column names found in X
    num_cols : list of numeric column names found in X
    """
    cat_cols = [c for c in CAT_COLS_GLOBAL if c in X.columns]
    num_cols = [c for c in X.columns if c not in cat_cols]

    transformers = []
    if cat_cols:
        transformers.append((
            'ohe',
            OneHotEncoder(sparse_output=False,
                          handle_unknown='ignore',
                          drop='first'),
            cat_cols,
        ))
    if num_cols:
        transformers.append(('num', 'passthrough', num_cols))

    pre = ColumnTransformer(transformers=transformers, remainder='drop')
    return pre, cat_cols, num_cols


# ─────────────────────────────────────────────────────────────────────────────
# 5. MC-Dropout Network
# ─────────────────────────────────────────────────────────────────────────────
class UTSDataset(Dataset):
    def __init__(self, X: np.ndarray, y: np.ndarray):
        self.X = torch.tensor(X, dtype=torch.float32)
        self.y = torch.tensor(y, dtype=torch.float32).view(-1, 1)

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]


def _enable_dropout(model: nn.Module) -> None:
    """Force every Dropout layer into training mode for MC sampling."""
    for m in model.modules():
        if isinstance(m, nn.Dropout):
            m.train()


class MCDropoutNN(nn.Module):
    """
    Feed-forward regression network with Dropout after every hidden layer.

    Architecture per hidden layer:  Linear → ReLU → Dropout
    Output:                         Linear → scalar

    During inference, _enable_dropout() reactivates dropout so that T
    stochastic forward passes give a distribution over predictions.
    """
    def __init__(self, input_dim: int,
                 hidden_dims: list[int],
                 dropout_rate: float):
        super().__init__()
        layers, in_dim = [], input_dim
        for h_dim in hidden_dims:
            layers += [nn.Linear(in_dim, h_dim), nn.ReLU(), nn.Dropout(dropout_rate)]
            in_dim = h_dim
        self.backbone = nn.Sequential(*layers)
        self.out_head = nn.Linear(in_dim, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.out_head(self.backbone(x))   # shape: (N, 1)


# ─────────────────────────────────────────────────────────────────────────────
# 6. Train one MCDropoutNN → return (model, val_mse)
# ─────────────────────────────────────────────────────────────────────────────
def train_model(X_tr_arr: np.ndarray,
                y_tr_arr: np.ndarray,
                X_va_arr: np.ndarray,
                y_va_arr: np.ndarray,
                params:   dict,
                seed:          int  = RANDOM_STATE,
                early_stopping: bool = True,
                verbose:        bool = False,
                log_every:      int  = LOG_EVERY_N_EPOCHS,
                log_prefix:     str  = "",
                print_lock:    threading.Lock = None,
                checkpoint_path: Path = None,
                ) -> tuple[MCDropoutNN, float]:
    """
    Train MCDropoutNN; return (model, best_val_mse).

    Structure matches MDN's train_model:
      • up to TRAIN_EPOCHS epochs, with early stopping on validation MSE
        (patience=EARLY_STOP_PATIENCE, min_delta=EARLY_STOP_MIN_DELTA)
      • gradient clipping (max_norm=1.0) every step
      • best-epoch weights (lowest val_mse) are restored before returning
      • optional periodic status logging (epoch, val_mse, patience, elapsed)
      • optional checkpointing: whenever validation MSE improves, the best
        weights are written to `checkpoint_path` so training can survive a
        crash without losing progress

    val_mse is evaluated with dropout OFF (deterministic).
    Model is left in eval mode; caller uses _enable_dropout() for MC sampling.
    """
    torch.manual_seed(seed)

    hidden_dims = [params[f"n_units_l{i}"] for i in range(params["n_layers"])]

    loader    = DataLoader(UTSDataset(X_tr_arr, y_tr_arr),
                           batch_size=params['batch_size'], shuffle=True)
    model     = MCDropoutNN(X_tr_arr.shape[1], hidden_dims, params['dropout'])
    optimizer = optim.Adam(model.parameters(),
                           lr=params['lr'], weight_decay=params['wd'])
    criterion = nn.MSELoss()

    vx = torch.tensor(X_va_arr, dtype=torch.float32)
    vy = torch.tensor(y_va_arr, dtype=torch.float32).view(-1, 1)

    best_val_mse     = float('inf')
    best_weights     = None
    patience_counter = 0
    t0 = time.time()

    def _log(msg: str) -> None:
        if print_lock is not None:
            with print_lock:
                print(msg)
        else:
            print(msg)

    for epoch in range(TRAIN_EPOCHS):
        model.train()
        for bx, by in loader:
            optimizer.zero_grad()
            loss = criterion(model(bx), by)
            loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
            optimizer.step()

        # Deterministic validation MSE (dropout disabled)
        model.eval()
        with torch.no_grad():
            val_mse = criterion(model(vx), vy).item()

        improved = val_mse < best_val_mse - EARLY_STOP_MIN_DELTA
        if early_stopping:
            if improved:
                best_val_mse     = val_mse
                best_weights     = copy.deepcopy(model.state_dict())
                patience_counter = 0
            else:
                patience_counter += 1
        else:
            # No early stopping: still track the best epoch seen so far
            if val_mse < best_val_mse:
                best_val_mse = val_mse
                best_weights = copy.deepcopy(model.state_dict())

        # ── Checkpoint: persist best weights to disk on every improvement ────
        if checkpoint_path is not None and best_weights is not None and \
                (improved or (not early_stopping and val_mse == best_val_mse)):
            try:
                torch.save(best_weights, str(checkpoint_path))
            except Exception as e:
                _log(f"{log_prefix}[WARN] checkpoint save failed: {e}")

        # ── Status monitoring ─────────────────────────────────────────────────
        if verbose and (epoch == 0 or (epoch + 1) % log_every == 0):
            _log(f"{log_prefix}epoch {epoch+1:4d}/{TRAIN_EPOCHS}  "
                 f"val_mse={val_mse:.5f}  best={best_val_mse:.5f}  "
                 f"patience={patience_counter:3d}/{EARLY_STOP_PATIENCE}  "
                 f"elapsed={time.time()-t0:6.1f}s")

        if early_stopping and patience_counter >= EARLY_STOP_PATIENCE:
            if verbose:
                _log(f"{log_prefix}early stop @ epoch {epoch+1}  "
                     f"(best val_mse={best_val_mse:.5f}, "
                     f"elapsed={time.time()-t0:6.1f}s)")
            break

    # Restore best weights if they exist (for both early_stopping cases)
    if best_weights is not None:
        model.load_state_dict(best_weights)

    model.eval()
    return model, best_val_mse


# ─────────────────────────────────────────────────────────────────────────────
# 7. MC-Dropout inference → μ, σ → PI bounds
# ─────────────────────────────────────────────────────────────────────────────
def predict_intervals(model:    MCDropoutNN,
                      X_arr:    np.ndarray,
                      n_samples: int = MC_SAMPLES,
                      seed:      int = RANDOM_STATE
                      ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Run n_samples stochastic forward passes with dropout active.

    Returns
    -------
    mu_np  : predictive mean  (N,)
    y_lo   : lower PI bound   (N,)  — μ − Z_SCORE·σ
    y_hi   : upper PI bound   (N,)  — μ + Z_SCORE·σ
    """
    model.eval()
    _enable_dropout(model)

    tx      = torch.tensor(X_arr, dtype=torch.float32)
    samples = []

    torch.manual_seed(seed)
    with torch.no_grad():
        for _ in range(n_samples):
            samples.append(model(tx).squeeze(1))

    samples  = torch.stack(samples, dim=0)    # (T, N)
    mu_np    = samples.mean(dim=0).numpy()    # (N,)
    sigma_np = samples.std(dim=0).numpy()     # (N,)

    y_lo = mu_np - Z_SCORE * sigma_np
    y_hi = mu_np + Z_SCORE * sigma_np
    # ensure lo ≤ hi (numerical safety for near-zero σ)
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)

    model.eval()   # disable dropout outside MC sampling
    return mu_np, y_lo, y_hi


# ─────────────────────────────────────────────────────────────────────────────
# 8. Inner CV objective for Optuna (GroupKFold on training fold)
# ─────────────────────────────────────────────────────────────────────────────
def inner_cv_objective(params:          dict,
                       X_tr_enc:        np.ndarray,
                       y_tr:            np.ndarray,
                       groups_tr:       np.ndarray,
                       num_col_indices: list[int],
                       fold_seed:       int) -> float:
    """
    GroupKFold CV on the LOGO training fold.
    Scales numeric columns within each inner fold independently.
    Minimises mean Interval Score across inner folds.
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
        _, y_lo, y_hi = predict_intervals(
            model, X_in_va, n_samples=MC_SAMPLES, seed=fold_seed + split_seed)
        scores.append(interval_score(y_in_va, y_lo, y_hi))

    return float(np.mean(scores))


# ─────────────────────────────────────────────────────────────────────────────
# Helper: pretty-print a metrics dict
# ─────────────────────────────────────────────────────────────────────────────
_METRIC_LABELS = {
    # Point metrics
    'R2'            : 'R²',
    'RMSE'          : 'RMSE',
    'MAE'           : 'MAE',
    'MAPE'          : 'MAPE (%)',
    'Max_Error'     : 'Max Error',
    # Interval metrics
    'PICP'          : 'PICP',
    'MWIP'          : 'MWIP',
    'Interval_Score': 'Interval Score',
    'Pinball_lo'    : f'Pinball lo (q={ALPHA_LO:.2f})',
    'Pinball_hi'    : f'Pinball hi (q={ALPHA_HI:.2f})',
}

def _print_metrics(metrics: dict, indent: str = "  ") -> None:
    """Print all ten metrics with aligned labels."""
    print(f"{indent}{'─── Point Metrics ──────────────────────────':}")
    for key in ('R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error'):
        lbl = _METRIC_LABELS.get(key, key)
        print(f"{indent}  {lbl:<30s}: {metrics.get(key, float('nan')):.4f}")
    print(f"{indent}{'─── Interval Metrics (PI = {:.0f}%) ─────────────'.format(COVERAGE*100):}")
    for key in ('PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi'):
        lbl = _METRIC_LABELS.get(key, key)
        print(f"{indent}  {lbl:<30s}: {metrics.get(key, float('nan')):.4f}")


# ─────────────────────────────────────────────────────────────────────────────
# 9. Per-LOGO-fold worker  (runs inside the ThreadPoolExecutor)
# ─────────────────────────────────────────────────────────────────────────────
def _load_cached_fold(fold_dir: Path) -> tuple[list[dict], dict, dict] | None:
    """
    Try to reload a previously-completed fold's results from disk.
    Returns None if any of the required checkpoint files are missing/corrupt,
    in which case the fold must be (re)trained.
    """
    oof_path    = fold_dir / "oof_fold.csv"
    metric_path = fold_dir / "fold_metrics.json"
    params_path = fold_dir / "best_params.json"
    model_path  = fold_dir / "model_fold.pt"
    if not (oof_path.exists() and metric_path.exists()
            and params_path.exists() and model_path.exists()):
        return None
    try:
        oof_rows = pd.read_csv(oof_path).to_dict(orient="records")
        with open(metric_path) as f:
            fm = json.load(f)
        with open(params_path) as f:
            best_p = json.load(f)
        return oof_rows, fm, best_p
    except Exception:
        return None


def _run_fold(fold_idx:        int,
              tr_idx:          np.ndarray,
              te_idx:          np.ndarray,
              X_all:           pd.DataFrame,
              y_all:           pd.Series,
              groups:          np.ndarray,
              n_groups:        int,
              or_value:        str,
              or_dir:          Path,
              print_lock:      threading.Lock,
              ) -> tuple[list[dict], dict, dict]:
    """
    Execute one LOGO fold: preprocess → Optuna → train → MC-inference → metrics.

    Checkpoint / resume
    ────────────────────
    Before doing any work, checks whether this fold was already completed in
    a previous run (fold_dir/ contains a full set of saved artefacts). If so,
    the cached results are loaded and returned immediately — no retraining.

    SHAP-ready artefacts (matches MDN)
    ───────────────────────────────────
    Saves, under or_dir/fold_<kk>/:
        model_fold.pt           ← fold MCDropoutNN state-dict
        preprocessor_fold.pkl   ← OHE fitted on fold training data
        scaler_fold.pkl         ← RobustScaler fitted on fold training data
        fold_arch.json          ← architecture + held-out indices + feature names
        oof_fold.csv            ← this fold's OOF rows           (resume cache)
        fold_metrics.json       ← this fold's metric dict        (resume cache)
        best_params.json        ← this fold's tuned hyper-params (resume cache)

    Returns
    -------
    oof_rows   : list of per-observation dicts (appended to OOF after all folds)
    fold_metric: single dict with all ten metrics + fold metadata
    best_params: best Optuna hyper-params for this fold
    """
    fold_dir = or_dir / f"fold_{fold_idx:02d}"
    fold_dir.mkdir(parents=True, exist_ok=True)
    log_prefix = f"  [OR={or_value}][fold {fold_idx+1:02d}/{n_groups}] "

    # ── Resume: reuse a previously-completed fold if available ───────────────
    if RESUME:
        cached = _load_cached_fold(fold_dir)
        if cached is not None:
            oof_rows, fm, best_p = cached
            with print_lock:
                print(f"{log_prefix}✓ resumed from checkpoint "
                      f"(R2={fm.get('R2', float('nan')):.3f}, "
                      f"RMSE={fm.get('RMSE', float('nan')):.3f}) → {fold_dir.name}/")
            return oof_rows, fm, best_p

    t_fold0 = time.time()

    # ── Pin CPU threads for this worker ──────────────────────────────────────
    torch.set_num_threads(CPU_THREADS_PER_WORKER)
    os.environ["OMP_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
    os.environ["MKL_NUM_THREADS"]      = str(CPU_THREADS_PER_WORKER)
    os.environ["OPENBLAS_NUM_THREADS"] = str(CPU_THREADS_PER_WORKER)

    held_out_group = np.unique(groups[te_idx])[0]

    with print_lock:
        print(f"{log_prefix}starting  (held-out group={held_out_group}, "
              f"n_train={len(tr_idx)}, n_test={len(te_idx)}) …")

    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all.values[tr_idx]
    y_te     = y_all.values[te_idx]
    grp_tr   = groups[tr_idx]

    # ── Build & apply preprocessor (fit on training fold only) ───────────────
    pre, cat_cols, num_cols = build_preprocessor(X_tr_raw)
    X_tr_enc = pre.fit_transform(X_tr_raw)
    X_te_enc = pre.transform(X_te_raw)

    # OHE columns come first; numeric columns follow
    n_ohe_cols      = X_tr_enc.shape[1] - len(num_cols)
    num_col_indices = list(range(n_ohe_cols, X_tr_enc.shape[1]))

    # ── Scale numeric portion on the outer training fold ─────────────────────
    outer_scaler = RobustScaler()
    X_tr_scaled  = X_tr_enc.copy()
    X_te_scaled  = X_te_enc.copy()
    if num_col_indices:
        X_tr_scaled[:, num_col_indices] = outer_scaler.fit_transform(
            X_tr_enc[:, num_col_indices])
        X_te_scaled[:, num_col_indices] = outer_scaler.transform(
            X_te_enc[:, num_col_indices])

    # ── Inner Optuna tuning — single worker (n_jobs=1) ───────────────────────
    def optuna_obj(trial):
        n_layers    = trial.suggest_int("n_layers", 1, 3)
        hidden_dims = [trial.suggest_int(f"n_units_l{i}", 16, 128, step=16)
                       for i in range(n_layers)]
        p = {
            'n_layers'  : n_layers,
            'dropout'   : trial.suggest_float("dropout",   0.05, 0.5),
            'lr'        : trial.suggest_float("lr",        1e-4, 1e-2, log=True),
            'wd'        : trial.suggest_float("wd",        1e-5, 1e-2, log=True),
            'batch_size': trial.suggest_categorical("batch_size", [8, 16, 32]),
        }
        for i in range(n_layers):
            p[f"n_units_l{i}"] = hidden_dims[i]
        return inner_cv_objective(
            p, X_tr_scaled, y_tr, grp_tr,
            num_col_indices=[],         # already scaled at outer level
            fold_seed=RANDOM_STATE + fold_idx * 1000,
        )

    # Optuna failures fall back to sane default params instead of crashing
    # the whole OR group (matches MDN's try/except behaviour).
    study = None
    try:
        study = optuna.create_study(
            direction='minimize',
            sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
            study_name=f"OR_{or_value}_fold{fold_idx}",
        )
        # n_jobs=1 → Optuna uses a single worker; fold-level threads parallelise
        study.optimize(optuna_obj, n_trials=N_TRIALS, n_jobs=1,
                       show_progress_bar=False)
        best_p = dict(study.best_params)
    except Exception as e:
        with print_lock:
            print(f"{log_prefix}Optuna failed: {e}  — falling back to default params")
        best_p = {
            'n_layers'  : 2,
            'dropout'   : 0.2,
            'lr'        : 0.001,
            'wd'        : 0.0001,
            'batch_size': 16,
            'n_units_l0': 64,
            'n_units_l1': 32,
        }

    n_layers = best_p['n_layers']
    for i in range(n_layers):
        key = f"n_units_l{i}"
        if key not in best_p:
            best_p[key] = (study.best_trial.params.get(key, 64)
                           if study is not None else 64)

    with print_lock:
        print(f"{log_prefix}Optuna done ({N_TRIALS} trials, "
              f"{time.time()-t_fold0:.1f}s so far)  best_params={best_p}")

    # ── Train fold model with best params ────────────────────────────────────
    # early stopping is ON (matches MDN); a rolling checkpoint of the
    # best-so-far weights is written to fold_dir so a crash mid-training
    # doesn't lose progress.
    ckpt_path = fold_dir / "model_fold.ckpt.pt"
    model, fold_mse = train_model(
        X_tr_scaled, y_tr,
        X_te_scaled, y_te,
        best_p,
        seed=RANDOM_STATE + fold_idx,
        early_stopping=True,
        verbose=True,
        log_prefix=log_prefix,
        print_lock=print_lock,
        checkpoint_path=ckpt_path,
    )

    # ── MC-Dropout inference on held-out fold ────────────────────────────────
    mu_te, y_lo, y_hi = predict_intervals(
        model, X_te_scaled,
        n_samples=MC_SAMPLES,
        seed=RANDOM_STATE + fold_idx,
    )

    # ── Per-observation OOF records ───────────────────────────────────────────
    oof_rows = []
    for i, orig_idx in enumerate(te_idx):
        oof_rows.append({
            'orig_idx'      : int(orig_idx),
            'Exp_group'     : str(held_out_group),
            'y_true'        : float(y_te[i]),
            'y_pred_mu'     : float(mu_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        })

    # ── All-ten fold-level metrics ────────────────────────────────────────────
    fm = compute_all_metrics(y_te, mu_te, y_lo, y_hi)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))
    fm['val_mse']     = float(fold_mse)
    fm['train_time_s'] = float(time.time() - t_fold0)

    # ── Save SHAP-ready fold artefacts + resume cache (matches MDN) ──────────
    ohe_names = []
    if cat_cols:
        ohe_names = list(pre.named_transformers_['ohe'].get_feature_names_out(cat_cols))
    fold_feature_names_enc = ohe_names + num_cols

    torch.save(model.state_dict(), str(fold_dir / "model_fold.pt"))
    joblib.dump(pre,           fold_dir / "preprocessor_fold.pkl")
    joblib.dump(outer_scaler,  fold_dir / "scaler_fold.pkl")

    fold_arch = {
        'input_dim'              : int(X_tr_scaled.shape[1]),
        'hidden_dims'            : [best_p[f"n_units_l{i}"] for i in range(n_layers)],
        'dropout'                : float(best_p['dropout']),
        'mc_samples'             : MC_SAMPLES,
        'held_out_group'         : str(held_out_group),
        'tr_indices'             : tr_idx.tolist(),
        'te_indices'             : te_idx.tolist(),
        'num_col_indices_in_enc' : num_col_indices,
        'feature_names_enc'      : fold_feature_names_enc,
        'ohe_names'              : ohe_names,
        'num_features'           : num_cols,
        'cat_features'           : cat_cols,
        'val_mse'                : float(fold_mse),
        'n_train'                : int(len(tr_idx)),
        'n_test'                 : int(len(te_idx)),
    }
    with open(fold_dir / "fold_arch.json", 'w') as f:
        json.dump(fold_arch, f, indent=2, cls=_NumpyEncoder)
    with open(fold_dir / "fold_metrics.json", 'w') as f:
        json.dump(fm, f, indent=2, cls=_NumpyEncoder)
    with open(fold_dir / "best_params.json", 'w') as f:
        json.dump(best_p, f, indent=2, cls=_NumpyEncoder)
    pd.DataFrame(oof_rows).to_csv(fold_dir / "oof_fold.csv", index=False)

    # Rolling checkpoint no longer needed once the final fold model is saved
    if ckpt_path.exists():
        try:
            ckpt_path.unlink()
        except OSError:
            pass

    with print_lock:
        print(f"{log_prefix}✓ done  R2={fm['R2']:.3f}  RMSE={fm['RMSE']:.3f}  "
              f"PICP={fm['PICP']:.3f}  IS={fm['Interval_Score']:.3f}  "
              f"val_mse={fold_mse:.5f}  time={fm['train_time_s']:.1f}s → {fold_dir.name}/")

    return oof_rows, fm, best_p


# ─────────────────────────────────────────────────────────────────────────────
# 10. Per-OR training function  (called sequentially from main)
# ─────────────────────────────────────────────────────────────────────────────
def train_or_group(or_value:     str,
                   results_store: dict,
                   print_lock:   threading.Lock) -> None:
    """
    Full LOGO pipeline for one OR group using MCDropoutNN.

    Steps
    ─────
    0. Checkpoint / resume — if this OR group already finished in a previous
       run (performance.json + model_mcd.pt on disk), skip it entirely.
    1. Split X / y / groups for the OR partition.
    2. Outer LOGO loop — folds dispatched in parallel via ThreadPoolExecutor
       (up to N_FOLD_WORKERS = max(1, N_CORES - 1) concurrent workers):
       a. Resume from a per-fold checkpoint if one already exists.
       b. Build & fit preprocessor on training fold.
       c. Scale numeric columns (RobustScaler) on training fold.
       d. Inner Optuna tuning (GroupKFold, minimises Interval Score, n_jobs=1;
          falls back to default params if Optuna itself fails).
       e. Train fold model with best hyper-params — early stopping ON,
          gradient clipping, periodic status logging, rolling checkpoint.
       f. MC-Dropout inference on held-out fold.
       g. Collect OOF predictions, compute ALL ten metrics, and save
          SHAP-ready fold artefacts + resume cache.
    3. Aggregate OOF predictions across all folds → compute ALL ten OOF metrics.
    4. Retrain final model on ALL data (median params from folds), using a
       genuine held-out validation split (80/20) with early stopping — the
       validation set is never seen during weight updates.
    5. Save outputs.
    """
    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    # ── OR-level resume: skip entirely if already fully completed ────────────
    perf_path  = or_dir / "performance.json"
    model_path = or_dir / "model_mcd.pt"
    if RESUME and perf_path.exists() and model_path.exists():
        try:
            with open(perf_path) as f:
                perf_summary = json.load(f)
            results_store[or_value] = perf_summary
            with print_lock:
                print(f"\n[OR={or_value}] ✓ resumed — performance.json + "
                      f"model_mcd.pt already exist, skipping retraining.")
            return
        except Exception as e:
            with print_lock:
                print(f"[OR={or_value}] Cached performance.json unreadable "
                      f"({e}) — retraining from scratch.")

    X_all  = XY[or_value][0].reset_index(drop=True)   # only FEATURE_COLS
    y_all  = XY[or_value][1].reset_index(drop=True)
    groups = Z[or_value][GROUP_COL].reset_index(drop=True).values
    n_groups = len(np.unique(groups))

    with print_lock:
        print(f"\n[OR={or_value}] Starting LOGO ({n_groups} folds) "
              f"with {N_FOLD_WORKERS} parallel fold worker(s) "
              f"— features: {list(X_all.columns)} …")

    logo = LeaveOneGroupOut()
    fold_splits = list(logo.split(X_all, y_all, groups=groups))

    # ── Dispatch LOGO folds in parallel ──────────────────────────────────────
    # Results arrive in completion order; we sort by fold_idx afterward.
    oof_records_all  = []
    fold_metrics_all = []
    fold_params_all  = []

    n_done   = 0
    t_or0    = time.time()
    fold_durations = []

    with ThreadPoolExecutor(max_workers=N_FOLD_WORKERS,
                            thread_name_prefix=f"Fold-OR_{or_value}") as executor:
        future_to_fold = {
            executor.submit(
                _run_fold,
                fold_idx, tr_idx, te_idx,
                X_all, y_all, groups, n_groups,
                or_value, or_dir, print_lock,
            ): fold_idx
            for fold_idx, (tr_idx, te_idx) in enumerate(fold_splits)
        }

        for future in as_completed(future_to_fold):
            oof_rows, fm, best_p = future.result()   # re-raises exceptions
            oof_records_all.extend(oof_rows)
            fold_metrics_all.append(fm)
            fold_params_all.append(best_p)

            # ── OR-level progress / ETA status monitoring ────────────────────
            n_done += 1
            fold_durations.append(fm.get('train_time_s', 0.0))
            avg_dur = np.mean(fold_durations) if fold_durations else 0.0
            remaining = n_groups - n_done
            # crude ETA: remaining folds / active workers * avg fold duration
            eta_s = (remaining / max(1, N_FOLD_WORKERS)) * avg_dur
            with print_lock:
                print(f"[OR={or_value}] progress: {n_done}/{n_groups} folds done "
                      f"| elapsed={time.time()-t_or0:6.1f}s "
                      f"| ETA≈{eta_s:6.1f}s")

    # Sort fold_metrics by fold index for deterministic output
    fold_metrics_all.sort(key=lambda d: d['fold'])

    # ── Aggregate OOF metrics (point + interval) over all folds ─────────────
    oof_df = (pd.DataFrame(oof_records_all)
                .sort_values('orig_idx')
                .reset_index(drop=True))
    oof_y_true = oof_df['y_true'].values
    oof_y_mu   = oof_df['y_pred_mu'].values
    oof_y_lo   = oof_df['y_pred_lo'].values
    oof_y_hi   = oof_df['y_pred_hi'].values

    oof_metrics = compute_all_metrics(oof_y_true, oof_y_mu, oof_y_lo, oof_y_hi)

    with print_lock:
        print(f"\n[OR={or_value}] ── OOF Summary (all LOGO folds combined) ──")
        _print_metrics(oof_metrics, indent=f"  [OR={or_value}] ")

    # ── Final model: aggregate best params (median floats, mode batch_size) ──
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

    # ── Retrain final model on ALL data ──────────────────────────────────────
    pre_final, cat_cols_f, num_cols_f = build_preprocessor(X_all)
    X_all_enc = pre_final.fit_transform(X_all)

    n_ohe_final   = X_all_enc.shape[1] - len(num_cols_f)
    num_idx_final = list(range(n_ohe_final, X_all_enc.shape[1]))

    sc_final     = RobustScaler()
    X_all_scaled = X_all_enc.copy()
    if num_idx_final:
        X_all_scaled[:, num_idx_final] = sc_final.fit_transform(
            X_all_enc[:, num_idx_final])

    # Genuine held-out validation split (80/20) for the final refit, so early
    # stopping picks weights that generalise rather than just memorising all
    # the training data (matches MDN's final-model retrain).
    rng_split   = np.random.RandomState(RANDOM_STATE)
    n_train_all = int(0.8 * len(X_all_scaled))
    perm        = rng_split.permutation(len(X_all_scaled))
    tr_idx_f, val_idx_f = perm[:n_train_all], perm[n_train_all:]

    final_ckpt = or_dir / "model_mcd.ckpt.pt"
    final_model, final_val_mse = train_model(
        X_all_scaled[tr_idx_f], y_all.values[tr_idx_f],
        X_all_scaled[val_idx_f], y_all.values[val_idx_f],
        final_params,
        seed=RANDOM_STATE,
        early_stopping=True,
        verbose=True,
        log_prefix=f"  [OR={or_value}][final] ",
        print_lock=print_lock,
        checkpoint_path=final_ckpt,
    )
    if final_ckpt.exists():
        try:
            final_ckpt.unlink()
        except OSError:
            pass

    # ── Feature names for reference ──────────────────────────────────────────
    ohe_names = []
    if cat_cols_f:
        ohe_names = list(
            pre_final.named_transformers_['ohe'].get_feature_names_out(cat_cols_f))
    feature_names_enc = ohe_names + num_cols_f

    # ── Save outputs ─────────────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)
    pd.DataFrame(fold_metrics_all).to_csv(or_dir / "fold_metrics.csv", index=False)

    torch.save(final_model.state_dict(), str(or_dir / "model_mcd.pt"))

    joblib.dump(pre_final, or_dir / "preprocessor.pkl")
    joblib.dump(sc_final,  or_dir / "scaler_numeric.pkl")

    # Architecture info for inference-time reconstruction
    arch = {
        'input_dim'              : int(X_all_scaled.shape[1]),
        'hidden_dims'            : [final_params[f"n_units_l{i}"]
                                    for i in range(final_n_layers)],
        'dropout'                : float(final_params['dropout']),
        'mc_samples'             : MC_SAMPLES,
        'feature_cols_raw'       : FEATURE_COLS,          # 12 input features (pre-OHE)
        'feature_names_enc'      : feature_names_enc,     # post-OHE names
        'num_col_indices_in_enc' : num_idx_final,
    }
    with open(or_dir / "model_arch.json", 'w') as f:
        json.dump(arch, f, indent=2, cls=_NumpyEncoder)

    perf_summary = {
        'OR'          : or_value,
        'n_rows'      : int(len(y_all)),
        'n_groups'    : int(n_groups),
        'feature_cols': FEATURE_COLS,
        'final_params': final_params,
        'oof_metrics' : oof_metrics,       # all ten metrics
        'fold_metrics': fold_metrics_all,  # per-fold, all ten metrics
        'z_score_pi'  : Z_SCORE,
        'coverage'    : COVERAGE,
        'mc_samples'  : MC_SAMPLES,
        'final_val_mse'   : float(final_val_mse),
        'final_n_train'   : int(len(tr_idx_f)),
        'final_n_val'     : int(len(val_idx_f)),
        'total_time_s'    : float(time.time() - t_or0),
    }
    with open(or_dir / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    with print_lock:
        print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/")

    results_store[or_value] = perf_summary


# ─────────────────────────────────────────────────────────────────────────────
# 11. Main: OR groups processed sequentially; folds parallelised inside each
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*70}")
print(f"Sequential OR training for OR groups: {OR_TARGETS}")
print(f"  → LOGO folds parallelised with up to {N_FOLD_WORKERS} worker thread(s)"
      f"  (N_CORES={os.cpu_count() or 1})")
print(f"Model           : MCDropoutNN  (MC Dropout uncertainty)")
print(f"Input features  : {FEATURE_COLS}")
print(f"MC samples      : {MC_SAMPLES} stochastic forward passes at inference")
print(f"Outer CV        : LeaveOneGroupOut  (grouped by '{GROUP_COL}')")
print(f"Inner CV        : GroupKFold(k={N_INNER_SPLITS})")
print(f"Optuna          : {N_TRIALS} trials per fold  (n_jobs=1)")
print(f"Coverage        : {COVERAGE*100:.0f}%  (z = {Z_SCORE:.4f})")
print(f"CPU threads     : {CPU_THREADS_PER_WORKER} intra-op threads per fold worker")
print(f"Max epochs      : {TRAIN_EPOCHS}  (early stopping: patience={EARLY_STOP_PATIENCE}, "
      f"min_delta={EARLY_STOP_MIN_DELTA})")
print(f"Status logging  : every {LOG_EVERY_N_EPOCHS} epochs per fold, "
      f"plus fold-level progress/ETA")
print(f"Checkpointing   : rolling best-weights checkpoint during training; "
      f"per-fold + per-OR resume cache (RESUME={RESUME})")
print(f"{'─'*70}")
print(f"OOF metrics     : R2 | RMSE | MAE | MAPE | Max_Error  (point)")
print(f"                  PICP | MWIP | Interval_Score | Pinball_lo | Pinball_hi  (interval)")
print('='*70)

torch.set_num_interop_threads(1)

results_store = {}
print_lock    = threading.Lock()

# ── Process OR groups one at a time ──────────────────────────────────────────
for or_val in OR_TARGETS:
    if or_val not in XY:
        print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
        continue
    train_or_group(or_val, results_store, print_lock)


# ─────────────────────────────────────────────────────────────────────────────
# 12. Combined cross-OR summary (all ten metrics)
# ─────────────────────────────────────────────────────────────────────────────
print(f"\n{'='*70}")
print("Combined OOF Performance Summary (LOGO — MC Dropout)")
print('='*70)

rows = []
for or_val in OR_TARGETS:
    if or_val not in results_store:
        continue
    r  = results_store[or_val]
    om = r['oof_metrics']

    row = {
        'OR'       : or_val,
        'N_rows'   : r['n_rows'],
        'N_groups' : r['n_groups'],
        # ── Point metrics ───────────────────────────────────────────────────
        'OOF_R2'        : round(om['R2'],         4),
        'OOF_RMSE'      : round(om['RMSE'],       4),
        'OOF_MAE'       : round(om['MAE'],        4),
        'OOF_MAPE'      : round(om['MAPE'],       4),
        'OOF_MaxErr'    : round(om['Max_Error'],  4),
        # ── Interval metrics ─────────────────────────────────────────────────
        'OOF_PICP'      : round(om['PICP'],           4),
        'OOF_MWIP'      : round(om['MWIP'],           4),
        'OOF_IS'        : round(om['Interval_Score'], 4),
        'OOF_PB_lo'     : round(om['Pinball_lo'],     4),
        'OOF_PB_hi'     : round(om['Pinball_hi'],     4),
    }
    rows.append(row)

summary_df = pd.DataFrame(rows)

# ── Pretty console output ────────────────────────────────────────────────────
print("\n── Point metrics ──────────────────────────────────────────────────────")
pt_cols = ['OR', 'N_rows', 'N_groups',
           'OOF_R2', 'OOF_RMSE', 'OOF_MAE', 'OOF_MAPE', 'OOF_MaxErr']
print(summary_df[pt_cols].to_string(index=False))

print("\n── Interval metrics ───────────────────────────────────────────────────")
iv_cols = ['OR', 'OOF_PICP', 'OOF_MWIP', 'OOF_IS', 'OOF_PB_lo', 'OOF_PB_hi']
print(summary_df[iv_cols].to_string(index=False))

summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
print(f"\nFull combined summary saved → {OUTPUT_DIR / 'combined_performance.csv'}")

print(f"\n{'='*70}")
print("Done.  All outputs saved under  5-MCD_Output/")
print("  OR_X/  OR_Y/  OR_Z/  each contain:")
print("    model_mcd.pt           ← MCDropoutNN state-dict (final, trained on ALL data)")
print("    model_arch.json        ← architecture + feature list + MC-sampling metadata")
print("    preprocessor.pkl       ← fitted OHE encoder")
print("    scaler_numeric.pkl     ← fitted RobustScaler for numeric columns")
print("    oof_predictions.csv    ← LOGO OOF: y_true, μ, lo, hi, width, covered")
print("    fold_metrics.csv       ← per-fold: R2 RMSE MAE MAPE MaxErr PICP MWIP IS PBlo PBhi")
print("    performance.json       ← full summary (params + all ten OOF metrics)")
print("  combined_performance.csv ← cross-OR comparison (all ten metrics)")
print('='*70)