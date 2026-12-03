#!/usr/bin/env python3
"""
6-QXB-OR.py
Quantile XGBoost for UTS prediction intervals, trained separately per print
orientation (X, Y, Z). The three quantile levels (0.05, 0.50, 0.95) are
trained together in one run.
Reads Raw-Data-Set.xlsx from the working folder.

Data: model features are SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL
(SP and IP categorical, one-hot encoded; rest numeric). OR (print
orientation) is used only to split the data and is never a model input.
Target is UTS (ultimate tensile strength, MPa). The median is the point
prediction; the outer quantiles give the 90 % prediction interval.

Validation: leave-one-group-out cross-validation grouped by Exp
(leave-one-experiment-out: all 3 replicates of the held-out condition are
excluded from training), with Optuna hyperparameter tuning inside each
fold.

Outputs (per orientation): the three trained quantile models, the fitted
preprocessor, out-of-fold predictions, per-fold metrics, an aggregate
performance summary, and feature importances. Point metrics are R2, RMSE,
MAE, MAPE, and Max_Error; interval metrics are PICP, MWIP, Interval_Score,
and pinball losses at both interval bounds.
"""

import os
import json
import warnings
import multiprocessing
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error,
    mean_absolute_percentage_error,
    max_error,
)
import xgboost as xgb
import optuna
from optuna.samplers import TPESampler
import joblib
import threading

warnings.filterwarnings("ignore")
optuna.logging.set_verbosity(optuna.logging.WARNING)


# ═══════════════════════════════════════════════════════════════════════
# Settings
# ═══════════════════════════════════════════════════════════════════════

N_TRIALS       = 50          # Optuna trials per study per fold
COVERAGE       = 0.90        # target PI coverage (90 %)
N_INNER_SPLITS = 5           # inner GroupKFold folds
ALPHA_LO       = (1 - COVERAGE) / 2        # 0.05
ALPHA_HI       = 1 - (1 - COVERAGE) / 2   # 0.95
ALPHA_MED      = 0.50
RANDOM_STATE   = 42
OR_TARGETS     = ['X', 'Y', 'Z']

# Parallel workers for LOGO folds: up to cpu_count - 1, minimum 1
N_FOLD_WORKERS = max(1, multiprocessing.cpu_count() - 1)

script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("1-QXB_Output")
OUTPUT_DIR.mkdir(exist_ok=True)

# ── Fixed column roles ─────────────────────────────────────────────────
SPLIT_COL    = 'OR'    # used only for dataset splitting — never a model feature
TARGET_COL   = 'UTS'
GROUP_COL    = 'Exp'   # leave-one-group-out identifier

# Exactly the features used during model training (OR excluded)
FEATURE_COLS = ['SP', 'IP', 'NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS', 'FL']
CAT_FEATURES = ['SP', 'IP']   # will receive OneHotEncoding
NUM_FEATURES = [c for c in FEATURE_COLS if c not in CAT_FEATURES]


# ═══════════════════════════════════════════════════════════════════════
# JSON encoder
# ═══════════════════════════════════════════════════════════════════════

class _NumpyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.integer):  return int(obj)
        if isinstance(obj, np.floating): return float(obj)
        if isinstance(obj, np.ndarray):  return obj.tolist()
        return super().default(obj)


# ═══════════════════════════════════════════════════════════════════════
# Load & validate data
# ═══════════════════════════════════════════════════════════════════════

df = pd.read_excel(DATA_FILE)

# Verify all required columns are present
required_cols = [SPLIT_COL, TARGET_COL, GROUP_COL] + FEATURE_COLS
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

print(f"Loaded dataset: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"Features used for training: {FEATURE_COLS}")
print(f"  Categorical (OHE): {CAT_FEATURES}")
print(f"  Numeric (passthrough): {NUM_FEATURES}")
print(f"Split column (OR) — excluded from training: {SPLIT_COL}")

# Build per-OR group data stores
Z  = {}   # full sub-DataFrame per OR value
XY = {}   # (X_features, y_target) per OR value
for or_value, group_df in df.groupby(SPLIT_COL):
    group_df     = group_df.reset_index(drop=True)
    Z[or_value]  = group_df
    XY[or_value] = (group_df[FEATURE_COLS].copy(), group_df[TARGET_COL].copy())

print(f"\nFound {len(Z)} OR groups: {list(Z.keys())}")
for or_val in OR_TARGETS:
    if or_val in XY:
        X, y = XY[or_val]
        grp  = Z[or_val][GROUP_COL]
        print(f"  OR={or_val}: {len(y)} rows, {grp.nunique()} Exp groups")


# ═══════════════════════════════════════════════════════════════════════
# Metric functions
# ═══════════════════════════════════════════════════════════════════════

def picp(y_true, y_lo, y_hi):
    """Prediction Interval Coverage Probability."""
    return float(((y_true >= y_lo) & (y_true <= y_hi)).mean())

def mwip(y_lo, y_hi):
    """Mean Width of the Interval Prediction."""
    return float(np.mean(y_hi - y_lo))

def interval_score(y_true, y_lo, y_hi, alpha=1 - COVERAGE):
    """Winkler Interval Score."""
    width  = y_hi - y_lo
    pen_lo = (2 / alpha) * np.maximum(0, y_lo - y_true)
    pen_hi = (2 / alpha) * np.maximum(0, y_true - y_hi)
    return float(np.mean(width + pen_lo + pen_hi))

def pinball_loss(y_true, y_pred, q):
    """Pinball (quantile) loss at quantile level q."""
    err = y_true - y_pred
    return float(np.mean(np.where(err >= 0, q * err, (q - 1) * err)))


def compute_point_metrics(y_true, y_pred):
    """Point-prediction performance metrics (R2, RMSE, MAE, MAPE, Max_Error)."""
    return {
        'R2':        float(r2_score(y_true, y_pred)),
        'RMSE':      float(np.sqrt(mean_squared_error(y_true, y_pred))),
        'MAE':       float(mean_absolute_error(y_true, y_pred)),
        'MAPE':      float(mean_absolute_percentage_error(y_true, y_pred)),
        'Max_Error': float(max_error(y_true, y_pred)),
    }


def compute_interval_metrics(y_true, y_lo, y_hi):
    """Uncertainty / interval performance metrics."""
    return {
        'PICP':           picp(y_true, y_lo, y_hi),
        'MWIP':           mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo':     pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi':     pinball_loss(y_true, y_hi, ALPHA_HI),
    }


def compute_all_metrics(y_true, y_lo, y_hi, y_q50):
    """Combine point + interval metrics into a single dict."""
    m = compute_point_metrics(y_true, y_q50)
    m.update(compute_interval_metrics(y_true, y_lo, y_hi))
    return m


def print_oof_metrics(or_value, oof_metrics, lock):
    """Print OOF metrics in two clearly labelled sections."""
    point_keys    = ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']
    interval_keys = ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']
    with lock:
        print(f"\n{'─'*55}", flush=True)
        print(f"[OR={or_value}]  OOF Evaluation Results (LOGO)", flush=True)
        print(f"{'─'*55}", flush=True)
        print(f"  ▸ Point-prediction metrics (Q50 / median):", flush=True)
        for k in point_keys:
            print(f"      {k:<20s}: {oof_metrics[k]:.6f}", flush=True)
        print(f"  ▸ Uncertainty / interval metrics (Q05–Q95 @ {COVERAGE*100:.0f}% PI):", flush=True)
        for k in interval_keys:
            print(f"      {k:<20s}: {oof_metrics[k]:.6f}", flush=True)
        print(f"{'─'*55}", flush=True)


# ═══════════════════════════════════════════════════════════════════════
# Preprocessor builder
# ═══════════════════════════════════════════════════════════════════════

def build_preprocessor(X):
    """Build ColumnTransformer using fixed FEATURE_COLS roles."""
    cat_present = [c for c in CAT_FEATURES if c in X.columns]
    num_present = [c for c in NUM_FEATURES if c in X.columns]
    transformers = []
    if cat_present:
        transformers.append((
            'ohe',
            OneHotEncoder(sparse_output=False, handle_unknown='ignore', drop='first'),
            cat_present,
        ))
    if num_present:
        transformers.append(('num', 'passthrough', num_present))
    pre = ColumnTransformer(transformers=transformers, remainder='drop')
    return pre, cat_present, num_present


# ═══════════════════════════════════════════════════════════════════════
# Optuna hyperparameter search space
# ═══════════════════════════════════════════════════════════════════════

def suggest_params(trial):
    return {
        'n_estimators':     trial.suggest_int('n_estimators', 100, 800),
        'max_depth':        trial.suggest_int('max_depth', 3, 8),
        'learning_rate':    trial.suggest_float('learning_rate', 1e-3, 0.3, log=True),
        'subsample':        trial.suggest_float('subsample', 0.5, 1.0),
        'colsample_bytree': trial.suggest_float('colsample_bytree', 0.5, 1.0),
        'min_child_weight': trial.suggest_int('min_child_weight', 1, 10),
        'reg_alpha':        trial.suggest_float('reg_alpha', 1e-8, 10.0, log=True),
        'reg_lambda':       trial.suggest_float('reg_lambda', 1e-8, 10.0, log=True),
        'gamma':            trial.suggest_float('gamma', 0.0, 5.0),
    }


# ═══════════════════════════════════════════════════════════════════════
# Inner CV objectives (single-threaded Optuna)
# ═══════════════════════════════════════════════════════════════════════

def inner_cv_objective_q50(params, X_tr_enc, y_tr, groups_tr):
    """Minimise Pinball@Q50 via inner GroupKFold."""
    n_splits = min(N_INNER_SPLITS, len(np.unique(groups_tr)))
    gkf = GroupKFold(n_splits=n_splits)
    scores = []
    for in_tr_idx, in_val_idx in gkf.split(X_tr_enc, y_tr, groups=groups_tr):
        m = xgb.XGBRegressor(
            objective='reg:quantileerror', quantile_alpha=ALPHA_MED,
            tree_method='hist', random_state=RANDOM_STATE, nthread=1, **params
        )
        m.fit(X_tr_enc[in_tr_idx], y_tr[in_tr_idx], verbose=False)
        yp = m.predict(X_tr_enc[in_val_idx])
        scores.append(pinball_loss(y_tr[in_val_idx], yp, ALPHA_MED))
    return float(np.mean(scores))


def inner_cv_objective_interval(params, X_tr_enc, y_tr, groups_tr):
    """Minimise mean Interval Score via inner GroupKFold."""
    n_splits = min(N_INNER_SPLITS, len(np.unique(groups_tr)))
    gkf = GroupKFold(n_splits=n_splits)
    scores = []
    for in_tr_idx, in_val_idx in gkf.split(X_tr_enc, y_tr, groups=groups_tr):
        m_lo = xgb.XGBRegressor(
            objective='reg:quantileerror', quantile_alpha=ALPHA_LO,
            tree_method='hist', random_state=RANDOM_STATE, nthread=1, **params
        )
        m_lo.fit(X_tr_enc[in_tr_idx], y_tr[in_tr_idx], verbose=False)
        m_hi = xgb.XGBRegressor(
            objective='reg:quantileerror', quantile_alpha=ALPHA_HI,
            tree_method='hist', random_state=RANDOM_STATE, nthread=1, **params
        )
        m_hi.fit(X_tr_enc[in_tr_idx], y_tr[in_tr_idx], verbose=False)
        y_lo_v = m_lo.predict(X_tr_enc[in_val_idx])
        y_hi_v = m_hi.predict(X_tr_enc[in_val_idx])
        y_lo_v, y_hi_v = np.minimum(y_lo_v, y_hi_v), np.maximum(y_lo_v, y_hi_v)
        scores.append(interval_score(y_tr[in_val_idx], y_lo_v, y_hi_v))
    return float(np.mean(scores))


# ═══════════════════════════════════════════════════════════════════════
# Single LOGO fold worker  (called from ThreadPoolExecutor)
# ═══════════════════════════════════════════════════════════════════════

def _run_fold(fold_idx, tr_idx, te_idx, X_all, y_all, groups, or_value, print_lock, n_groups):
    """
    Train one LOGO fold.  Returns (fold_idx, oof_records_list, fold_metric_dict,
                                    best_p_q50, best_p_lo_hi).
    Thread-safe: no shared mutable state is written without the lock.
    """
    held_out_group = np.unique(groups[te_idx])[0]

    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all.values[tr_idx]
    y_te     = y_all.values[te_idx]
    grp_tr   = groups[tr_idx]

    # Build + fit fold preprocessor
    pre, _, _ = build_preprocessor(X_tr_raw)
    X_tr_enc  = pre.fit_transform(X_tr_raw)
    X_te_enc  = pre.transform(X_te_raw)

    # ── Optuna study #1: Q50  (n_jobs=1 → single-threaded) ────────────
    study_q50 = optuna.create_study(
        direction='minimize',
        sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
        study_name=f"OR_{or_value}_fold{fold_idx}_q50",
    )
    study_q50.optimize(
        lambda trial: inner_cv_objective_q50(
            suggest_params(trial), X_tr_enc, y_tr, grp_tr
        ),
        n_trials=N_TRIALS,
        n_jobs=1,              # ← single Optuna worker
        show_progress_bar=False,
    )
    best_p_q50 = study_q50.best_params

    # ── Optuna study #2: Q05 + Q95  (n_jobs=1 → single-threaded) ─────
    study_int = optuna.create_study(
        direction='minimize',
        sampler=TPESampler(seed=RANDOM_STATE + fold_idx + 1000),
        study_name=f"OR_{or_value}_fold{fold_idx}_interval",
    )
    study_int.optimize(
        lambda trial: inner_cv_objective_interval(
            suggest_params(trial), X_tr_enc, y_tr, grp_tr
        ),
        n_trials=N_TRIALS,
        n_jobs=1,              # ← single Optuna worker
        show_progress_bar=False,
    )
    best_p_lo_hi = study_int.best_params

    # ── Train fold models ──────────────────────────────────────────────
    m_q50 = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_MED,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1, **best_p_q50
    )
    m_q50.fit(X_tr_enc, y_tr, verbose=False)
    y_q50 = m_q50.predict(X_te_enc)

    m_lo = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_LO,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1, **best_p_lo_hi
    )
    m_lo.fit(X_tr_enc, y_tr, verbose=False)
    y_lo = m_lo.predict(X_te_enc)

    m_hi = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_HI,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1, **best_p_lo_hi
    )
    m_hi.fit(X_tr_enc, y_tr, verbose=False)
    y_hi = m_hi.predict(X_te_enc)

    # Enforce monotonicity: lo ≤ hi
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)

    # ── Collect OOF records ────────────────────────────────────────────
    fold_oof_records = []
    for i, orig_idx in enumerate(te_idx):
        fold_oof_records.append({
            'orig_idx':       int(orig_idx),
            'Exp_group':      held_out_group,
            'y_true':         float(y_te[i]),
            'y_pred_q50':     float(y_q50[i]),
            'y_pred_lo':      float(y_lo[i]),
            'y_pred_hi':      float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered':        bool(y_lo[i] <= y_te[i] <= y_hi[i]),
            'residual':       float(y_te[i] - y_q50[i]),
        })

    fm = compute_all_metrics(y_te, y_lo, y_hi, y_q50)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))

    with print_lock:
        print(
            f"  [OR={or_value}] Fold {fold_idx+1:2d}/{n_groups}"
            f"  (group={held_out_group})"
            f"  R2={fm['R2']:.4f}  RMSE={fm['RMSE']:.4f}"
            f"  PICP={fm['PICP']:.4f}  IS={fm['Interval_Score']:.4f}",
            flush=True,
        )

    return fold_idx, fold_oof_records, fm, best_p_q50, best_p_lo_hi


# ═══════════════════════════════════════════════════════════════════════
# Per-OR sequential training function
# ═══════════════════════════════════════════════════════════════════════

def train_or_group(or_value):
    """
    Train one OR group sequentially.
    LOGO folds are dispatched to a ThreadPoolExecutor (N_FOLD_WORKERS threads).
    Optuna studies inside each fold use n_jobs=1.
    """
    print_lock = threading.Lock()

    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    X_all  = XY[or_value][0].reset_index(drop=True)
    y_all  = XY[or_value][1].reset_index(drop=True)
    groups = Z[or_value][GROUP_COL].reset_index(drop=True).values
    n_groups = len(np.unique(groups))

    print(f"\n[OR={or_value}] Starting LOGO ({n_groups} folds) "
          f"| fold workers = {N_FOLD_WORKERS}", flush=True)

    logo = LeaveOneGroupOut()
    fold_list = list(logo.split(X_all, y_all, groups=groups))

    oof_records_all  = []
    fold_metrics_all = []
    fold_params_q50_all   = []
    fold_params_lo_hi_all = []

    # ── Run LOGO folds in parallel using threads ───────────────────────
    with ThreadPoolExecutor(max_workers=N_FOLD_WORKERS) as executor:
        futures = {
            executor.submit(
                _run_fold,
                fold_idx, tr_idx, te_idx,
                X_all, y_all, groups,
                or_value, print_lock, n_groups,
            ): fold_idx
            for fold_idx, (tr_idx, te_idx) in enumerate(fold_list)
        }

        fold_results = {}
        for future in as_completed(futures):
            fold_idx, fold_oof, fm, bp_q50, bp_lo_hi = future.result()
            fold_results[fold_idx] = (fold_oof, fm, bp_q50, bp_lo_hi)

    # ── Re-assemble results in fold order ─────────────────────────────
    for fold_idx in sorted(fold_results.keys()):
        fold_oof, fm, bp_q50, bp_lo_hi = fold_results[fold_idx]
        oof_records_all.extend(fold_oof)
        fold_metrics_all.append(fm)
        fold_params_q50_all.append(bp_q50)
        fold_params_lo_hi_all.append(bp_lo_hi)

    # ── Aggregate OOF metrics ──────────────────────────────────────────
    oof_df     = pd.DataFrame(oof_records_all).sort_values('orig_idx').reset_index(drop=True)
    oof_y_true = oof_df['y_true'].values
    oof_y_lo   = oof_df['y_pred_lo'].values
    oof_y_hi   = oof_df['y_pred_hi'].values
    oof_y_q50  = oof_df['y_pred_q50'].values
    oof_metrics = compute_all_metrics(oof_y_true, oof_y_lo, oof_y_hi, oof_y_q50)

    # ── Print OOF metrics (point + uncertainty, clearly labelled) ─────
    print_oof_metrics(or_value, oof_metrics, print_lock)

    # ── Aggregate hyperparameters: median across folds ────────────────
    def median_params(p_list):
        int_params = ['n_estimators', 'max_depth', 'min_child_weight']
        out = {}
        for key in p_list[0].keys():
            vals = [p[key] for p in p_list]
            if key in int_params:
                out[key] = int(round(float(np.median(vals))))
            else:
                out[key] = float(np.median(vals))
        return out

    final_params_q50   = median_params(fold_params_q50_all)
    final_params_lo_hi = median_params(fold_params_lo_hi_all)

    print(f"[OR={or_value}] Final Q50 params  : {final_params_q50}", flush=True)
    print(f"[OR={or_value}] Final Q05+Q95 params: {final_params_lo_hi}", flush=True)

    # ── Build final preprocessor on ALL data ───────────────────────────
    pre_final, CAT_COLS_f, NUM_COLS_f = build_preprocessor(X_all)
    X_all_enc = pre_final.fit_transform(X_all)

    ohe_names = []
    if CAT_COLS_f:
        ohe_names = list(pre_final.named_transformers_['ohe'].get_feature_names_out(CAT_COLS_f))
    feature_names_enc = ohe_names + NUM_COLS_f

    # ── Train final models on ALL data ─────────────────────────────────
    model_q50_final = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_MED,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1,
        **final_params_q50
    )
    model_q50_final.fit(X_all_enc, y_all.values, verbose=False)

    model_lo_final = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_LO,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1,
        **final_params_lo_hi
    )
    model_lo_final.fit(X_all_enc, y_all.values, verbose=False)

    model_hi_final = xgb.XGBRegressor(
        objective='reg:quantileerror', quantile_alpha=ALPHA_HI,
        tree_method='hist', random_state=RANDOM_STATE, nthread=1,
        **final_params_lo_hi
    )
    model_hi_final.fit(X_all_enc, y_all.values, verbose=False)

    # ── Feature importance ─────────────────────────────────────────────
    imp_df = pd.DataFrame({
        'feature':         feature_names_enc,
        'importance_q50':  model_q50_final.feature_importances_,
        'importance_lo':   model_lo_final.feature_importances_,
        'importance_hi':   model_hi_final.feature_importances_,
        'importance_mean': (
            model_lo_final.feature_importances_
            + model_hi_final.feature_importances_
            + model_q50_final.feature_importances_
        ) / 3,
    }).sort_values('importance_mean', ascending=False)

    # ── Save outputs ───────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)
    pd.DataFrame(fold_metrics_all).to_csv(or_dir / "fold_metrics.csv", index=False)
    imp_df.to_csv(or_dir / "feature_importance.csv", index=False)

    model_lo_final.save_model(str(or_dir / "model_lo.ubj"))
    model_q50_final.save_model(str(or_dir / "model_q50.ubj"))
    model_hi_final.save_model(str(or_dir / "model_hi.ubj"))
    joblib.dump(pre_final, or_dir / "preprocessor.pkl")

    perf_summary = {
        'OR'                 : or_value,
        'n_rows'             : int(len(y_all)),
        'n_groups'           : int(n_groups),
        'coverage_target'    : COVERAGE,
        'feature_cols'       : FEATURE_COLS,
        'final_params_q50'   : final_params_q50,
        'final_params_lo_hi' : final_params_lo_hi,
        'oof_metrics'        : oof_metrics,
        'fold_metrics'       : fold_metrics_all,
    }
    with open(or_dir / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/", flush=True)
    return or_value, perf_summary


# ═══════════════════════════════════════════════════════════════════════
# Main — sequential OR-group training
# ═══════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    print(f"\n{'='*60}")
    print("QXB (OR-specific): Point + Interval Training")
    print(f"{'='*60}")
    print(f"OR groups (sequential): {OR_TARGETS}")
    print(f"Outer CV : LeaveOneGroupOut")
    print(f"Fold parallelism : ThreadPoolExecutor (max {N_FOLD_WORKERS} workers, "
          f"cpu_count={multiprocessing.cpu_count()})")
    print(f"Inner CV : GroupKFold(k={N_INNER_SPLITS})")
    print(f"Optuna   : {N_TRIALS} trials/study, n_jobs=1 (single worker)")
    print(f"Coverage : {COVERAGE*100:.0f}%  →  Q{ALPHA_LO*100:.0f} / Q50 / Q{ALPHA_HI*100:.0f}")
    print(f"Features : {FEATURE_COLS}")
    print(f"{'='*60}\n")

    final_results = {}

    # ── Sequential OR-group loop ───────────────────────────────────────
    for or_val in OR_TARGETS:
        if or_val not in XY:
            print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
            continue
        print(f"\n{'#'*60}", flush=True)
        print(f"# Processing OR = {or_val}", flush=True)
        print(f"{'#'*60}", flush=True)
        or_key, summary = train_or_group(or_val)
        final_results[or_key] = summary

    # ── Combined performance summary ───────────────────────────────────
    print(f"\n{'='*60}")
    print("Combined OOF Performance Summary")
    print(f"{'='*60}")

    POINT_KEYS    = ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']
    INTERVAL_KEYS = ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']

    rows = []
    for or_val in OR_TARGETS:
        if or_val not in final_results:
            continue
        r  = final_results[or_val]
        om = r['oof_metrics']
        row = {
            'OR'      : or_val,
            'N_rows'  : r['n_rows'],
            'N_groups': r['n_groups'],
        }
        for k in POINT_KEYS + INTERVAL_KEYS:
            row[k] = om[k]
        rows.append(row)

    summary_df = pd.DataFrame(rows)

    # Pretty print: point metrics table
    point_cols    = ['OR', 'N_rows', 'N_groups'] + POINT_KEYS
    interval_cols = ['OR'] + INTERVAL_KEYS

    print("\n▸ Point-prediction metrics (Q50):")
    print(summary_df[point_cols].to_string(index=False))
    print("\n▸ Uncertainty / interval metrics (Q05–Q95):")
    print(summary_df[interval_cols].to_string(index=False))

    summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
    print(f"\nCombined summary saved → {OUTPUT_DIR / 'combined_performance.csv'}")

    print(f"\n{'='*60}")
    print("Done.  All outputs saved under  1-QXB_Output/")
    print("  OR_X/, OR_Y/, OR_Z/ each contain:")
    print("    model_lo.ubj, model_q50.ubj, model_hi.ubj")
    print("    preprocessor.pkl")
    print("    oof_predictions.csv   ← LOGO OOF preds (Q05 + Q50 + Q95)")
    print("    fold_metrics.csv      ← point + interval metrics per fold")
    print("    feature_importance.csv")
    print("    performance.json")
    print("  combined_performance.csv  ← cross-OR summary")
    print(f"{'='*60}")