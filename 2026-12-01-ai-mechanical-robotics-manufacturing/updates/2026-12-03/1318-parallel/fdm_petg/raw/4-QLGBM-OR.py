"""
4-QLGBM-OR.py
Quantile LightGBM for UTS prediction intervals, trained separately per
print orientation (X, Y, Z).
Reads Raw-Data-Set.xlsx from the working folder.

Data: model features are SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL
(SP and IP treated as categorical). OR (print orientation) is used only to
split the data and is never a model input. Target is UTS (ultimate tensile
strength, MPa). Three quantile models (0.05, 0.50, 0.95) give the point
prediction (median) and a 90 % prediction interval directly.

Validation: leave-one-group-out cross-validation grouped by Exp
(leave-one-experiment-out: all 3 replicates of the held-out condition are
excluded from training), with Optuna hyperparameter tuning inside each
fold.

Outputs (per orientation): out-of-fold predictions, per-fold metrics, an
aggregate performance summary, and feature importances. Point metrics are
R2, RMSE, MAE, MAPE, and Max_Error; interval metrics are PICP, MWIP,
Interval_Score, and pinball losses at both interval bounds.
"""

import os
import json
import warnings
import joblib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pandas as pd
import lightgbm as lgb
import optuna
from optuna.samplers import TPESampler
from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, max_error

warnings.filterwarnings("ignore")
optuna.logging.set_verbosity(optuna.logging.WARNING)


# ═══════════════════════════════════════════════════════════════════════════════
# 0.  Configuration
# ═══════════════════════════════════════════════════════════════════════════════

N_TRIALS       = 50          # Optuna trials per LOGO fold
COVERAGE       = 0.90         # target PI coverage  (90 %)
N_INNER_SPLITS = 5            # GroupKFold splits inside Optuna
RANDOM_STATE   = 42

ALPHA_LO  = (1 - COVERAGE) / 2           # 0.05  lower quantile
ALPHA_MID = 0.50                          # 0.50  median
ALPHA_HI  = 1 - (1 - COVERAGE) / 2       # 0.95  upper quantile

# OR groups to process – sequential order
OR_TARGETS = ['X', 'Y', 'Z']

# Exact feature set (OR excluded from training; Exp used for grouping only)
FEATURE_COLS = ['SP', 'IP', 'NT', 'LH', 'LW', 'WL', 'SL', 'ID', 'VW', 'VI', 'VS', 'FL']
TARGET_COL   = 'UTS'
GROUP_COL    = 'Exp'
SPLIT_COL    = 'OR'

# Columns treated as categorical inside LightGBM
CAT_COLS = [c for c in ['SP', 'IP'] if c in FEATURE_COLS]

# ── Paths ──────────────────────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("3-QLGBM_Output")
OUTPUT_DIR.mkdir(exist_ok=True)

# ── CPU budget ─────────────────────────────────────────────────────────────────
N_CPU        = os.cpu_count() or 1
N_LOGO_WORKERS = max(1, N_CPU - 1)   # LOGO folds parallelism
LGBM_N_JOBS    = 1                   # LightGBM internal threads (keep 1 inside threads)

print(f"Detected {N_CPU} logical CPUs")
print(f"  LOGO thread-pool   : {N_LOGO_WORKERS} workers")
print(f"  LightGBM n_jobs    : {LGBM_N_JOBS}")
print(f"  Optuna n_jobs      : 1  (single worker)")


# ═══════════════════════════════════════════════════════════════════════════════
# 1.  JSON encoder for numpy scalars
# ═══════════════════════════════════════════════════════════════════════════════

class _NpEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.integer):  return int(obj)
        if isinstance(obj, np.floating): return float(obj)
        if isinstance(obj, np.ndarray):  return obj.tolist()
        return super().default(obj)


# ═══════════════════════════════════════════════════════════════════════════════
# 2.  Load & partition data
# ═══════════════════════════════════════════════════════════════════════════════

df = pd.read_excel(DATA_FILE)

# Validate required columns
required_cols = set(FEATURE_COLS + [TARGET_COL, GROUP_COL, SPLIT_COL])
missing = required_cols - set(df.columns)
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

print(f"\nDataset loaded: {len(df)} rows  ×  {len(df.columns)} columns")
print(f"Feature columns ({len(FEATURE_COLS)}): {FEATURE_COLS}")
print(f"Target: '{TARGET_COL}'  |  Group: '{GROUP_COL}'  |  Split: '{SPLIT_COL}' (not trained)")

# Partition by OR value
OR_data: dict[str, dict] = {}
for or_val, gdf in df.groupby(SPLIT_COL):
    gdf = gdf.reset_index(drop=True)
    OR_data[or_val] = {
        'X'     : gdf[FEATURE_COLS],
        'y'     : gdf[TARGET_COL],
        'groups': gdf[GROUP_COL].values,
        'n_rows': len(gdf),
        'n_grp' : gdf[GROUP_COL].nunique(),
    }

print(f"\nOR groups found: {list(OR_data.keys())}")
for v in OR_TARGETS:
    if v in OR_data:
        d = OR_data[v]
        print(f"  OR={v}: {d['n_rows']} rows, {d['n_grp']} experiment groups")


# ═══════════════════════════════════════════════════════════════════════════════
# 3.  Metric functions
# ═══════════════════════════════════════════════════════════════════════════════

def _mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    mask = y_true != 0
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)

def _picp(y_true, y_lo, y_hi) -> float:
    return float(((y_true >= y_lo) & (y_true <= y_hi)).mean())

def _mwip(y_lo, y_hi) -> float:
    return float(np.mean(y_hi - y_lo))

def _interval_score(y_true, y_lo, y_hi, alpha=1 - COVERAGE) -> float:
    width  = y_hi - y_lo
    pen_lo = (2 / alpha) * np.maximum(0, y_lo - y_true)
    pen_hi = (2 / alpha) * np.maximum(0, y_true - y_hi)
    return float(np.mean(width + pen_lo + pen_hi))

def _pinball(y_true, y_pred, q) -> float:
    err = y_true - y_pred
    return float(np.mean(np.where(err >= 0, q * err, (q - 1) * err)))

def compute_all_metrics(
    y_true: np.ndarray,
    y_lo:   np.ndarray,
    y_mid:  np.ndarray,
    y_hi:   np.ndarray,
) -> dict:
    """
    Returns BOTH point metrics (using the median/Q50 prediction as the point estimate)
    AND interval/uncertainty metrics.

    Point metrics  : R2, RMSE, MAE, MAPE, Max_Error
    Interval metrics: PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi
    """
    # ── Point metrics (Q50 as point estimate) ──────────────────────────────────
    r2        = float(r2_score(y_true, y_mid))
    rmse      = float(np.sqrt(mean_squared_error(y_true, y_mid)))
    mae       = float(mean_absolute_error(y_true, y_mid))
    mape      = _mape(y_true, y_mid)
    max_err   = float(max_error(y_true, y_mid))

    # ── Interval / uncertainty metrics ─────────────────────────────────────────
    picp      = _picp(y_true, y_lo, y_hi)
    mwip      = _mwip(y_lo, y_hi)
    is_score  = _interval_score(y_true, y_lo, y_hi)
    pb_lo     = _pinball(y_true, y_lo,  ALPHA_LO)
    pb_hi     = _pinball(y_true, y_hi,  ALPHA_HI)

    return {
        # point
        'R2'            : r2,
        'RMSE'          : rmse,
        'MAE'           : mae,
        'MAPE'          : mape,
        'Max_Error'     : max_err,
        # interval
        'PICP'          : picp,
        'MWIP'          : mwip,
        'Interval_Score': is_score,
        'Pinball_lo'    : pb_lo,
        'Pinball_hi'    : pb_hi,
    }


# ═══════════════════════════════════════════════════════════════════════════════
# 4.  LightGBM helpers
# ═══════════════════════════════════════════════════════════════════════════════

def _cast_cats(X: pd.DataFrame) -> pd.DataFrame:
    X = X.copy()
    for c in CAT_COLS:
        if c in X.columns:
            X[c] = X[c].astype('category')
    return X

def _build_lgbm(alpha: float, params: dict) -> lgb.LGBMRegressor:
    return lgb.LGBMRegressor(
        objective         = 'quantile',
        alpha             = alpha,
        metric            = 'quantile',
        n_estimators      = int(params['n_estimators']),
        num_leaves        = int(params['num_leaves']),
        learning_rate     = float(params['learning_rate']),
        reg_lambda        = float(params['reg_lambda']),
        reg_alpha         = float(params['reg_alpha']),
        subsample         = float(params['subsample']),
        colsample_bytree  = float(params['colsample_bytree']),
        min_child_samples = int(params['min_child_samples']),
        n_jobs            = LGBM_N_JOBS,
        random_state      = RANDOM_STATE,
        verbose           = -1,
    )

def _predict_interval(
    m_lo: lgb.LGBMRegressor,
    m_mid: lgb.LGBMRegressor,
    m_hi: lgb.LGBMRegressor,
    X: pd.DataFrame,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Predict three quantiles and enforce lo ≤ mid ≤ hi."""
    Xc    = _cast_cats(X)
    y_lo  = m_lo.predict(Xc)
    y_mid = m_mid.predict(Xc)
    y_hi  = m_hi.predict(Xc)
    y_lo  = np.minimum(y_lo,  y_mid)
    y_hi  = np.maximum(y_hi,  y_mid)
    return y_lo, y_mid, y_hi


# ═══════════════════════════════════════════════════════════════════════════════
# 5.  Inner CV objective for Optuna (single-threaded)
# ═══════════════════════════════════════════════════════════════════════════════

def _inner_cv_objective(
    params:    dict,
    X_tr:      pd.DataFrame,
    y_tr:      np.ndarray,
    groups_tr: np.ndarray,
) -> float:
    """GroupKFold on the LOGO training fold → mean interval score."""
    n_splits = min(N_INNER_SPLITS, len(np.unique(groups_tr)))
    gkf      = GroupKFold(n_splits=n_splits)
    scores   = []

    for in_tr_idx, in_val_idx in gkf.split(X_tr, y_tr, groups=groups_tr):
        X_itr = _cast_cats(X_tr.iloc[in_tr_idx].reset_index(drop=True))
        X_ival = _cast_cats(X_tr.iloc[in_val_idx].reset_index(drop=True))
        y_itr  = y_tr[in_tr_idx]
        y_ival = y_tr[in_val_idx]

        m_lo  = _build_lgbm(ALPHA_LO,  params); m_lo.fit(X_itr,  y_itr)
        m_mid = _build_lgbm(ALPHA_MID, params); m_mid.fit(X_itr, y_itr)
        m_hi  = _build_lgbm(ALPHA_HI,  params); m_hi.fit(X_itr,  y_itr)

        y_lo, _, y_hi = _predict_interval(m_lo, m_mid, m_hi, X_tr.iloc[in_val_idx].reset_index(drop=True))
        scores.append(_interval_score(y_ival, y_lo, y_hi))

    return float(np.mean(scores))


# ═══════════════════════════════════════════════════════════════════════════════
# 6.  Single LOGO fold worker  (called inside ThreadPoolExecutor)
# ═══════════════════════════════════════════════════════════════════════════════

def _run_fold(
    fold_idx:        int,
    tr_idx:          np.ndarray,
    te_idx:          np.ndarray,
    X_all:           pd.DataFrame,
    y_all:           np.ndarray,
    groups:          np.ndarray,
    or_value:        str,
    n_groups:        int,
) -> dict:
    """
    Run one LOGO fold:
      1. Optuna hyper-parameter search (n_jobs=1 inside study.optimize)
      2. Train three quantile models with best params
      3. Predict on held-out group
      4. Return fold predictions + metrics + best params
    """
    held_out_group = np.unique(groups[te_idx])[0]

    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all[tr_idx]
    y_te     = y_all[te_idx]
    grp_tr   = groups[tr_idx]

    # ── Optuna: n_jobs=1 (single worker) ─────────────────────────────────────
    def optuna_obj(trial):
        params = {
            'n_estimators'     : trial.suggest_int('n_estimators', 200, 2000),
            'num_leaves'       : trial.suggest_int('num_leaves', 15, 255),
            'learning_rate'    : trial.suggest_float('learning_rate', 1e-3, 0.3, log=True),
            'reg_lambda'       : trial.suggest_float('reg_lambda', 1e-2, 10.0, log=True),
            'reg_alpha'        : trial.suggest_float('reg_alpha', 1e-2, 10.0, log=True),
            'subsample'        : trial.suggest_float('subsample', 0.5, 1.0),
            'colsample_bytree' : trial.suggest_float('colsample_bytree', 0.5, 1.0),
            'min_child_samples': trial.suggest_int('min_child_samples', 5, 100),
        }
        return _inner_cv_objective(params, X_tr_raw, y_tr, grp_tr)

    study = optuna.create_study(
        direction  = 'minimize',
        sampler    = TPESampler(seed=RANDOM_STATE + fold_idx),
        study_name = f"OR_{or_value}_fold{fold_idx}",
    )
    study.optimize(
        optuna_obj,
        n_trials          = N_TRIALS,
        n_jobs            = 1,          # ← single Optuna worker
        show_progress_bar = False,
    )
    best_p = study.best_params

    # ── Train fold models with best params ────────────────────────────────────
    X_tr_fit = _cast_cats(X_tr_raw)
    m_lo  = _build_lgbm(ALPHA_LO,  best_p); m_lo.fit(X_tr_fit,  y_tr)
    m_mid = _build_lgbm(ALPHA_MID, best_p); m_mid.fit(X_tr_fit, y_tr)
    m_hi  = _build_lgbm(ALPHA_HI,  best_p); m_hi.fit(X_tr_fit,  y_tr)

    y_lo, y_mid, y_hi = _predict_interval(m_lo, m_mid, m_hi, X_te_raw)

    # ── Collect OOF records ───────────────────────────────────────────────────
    oof_records = [
        {
            'orig_idx'      : int(te_idx[i]),
            'Exp_group'     : held_out_group,
            'y_true'        : float(y_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_mid'    : float(y_mid[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        }
        for i in range(len(te_idx))
    ]

    fold_m = compute_all_metrics(y_te, y_lo, y_mid, y_hi)
    fold_m.update({'fold': int(fold_idx), 'held_out': str(held_out_group),
                   'n_test_rows': int(len(te_idx))})

    print(
        f"  [OR={or_value}] Fold {fold_idx+1:2d}/{n_groups}"
        f"  (group={held_out_group})"
        f"  R2={fold_m['R2']:.3f}  RMSE={fold_m['RMSE']:.2f}"
        f"  PICP={fold_m['PICP']:.3f}  IS={fold_m['Interval_Score']:.2f}"
    )

    return {
        'oof_records' : oof_records,
        'fold_metrics': fold_m,
        'best_params' : best_p,
    }


# ═══════════════════════════════════════════════════════════════════════════════
# 7.  Per-OR training function
# ═══════════════════════════════════════════════════════════════════════════════

def train_or_group(or_value: str, results_store: dict) -> None:
    """
    LOGO training for one OR group.
    Folds are dispatched to a thread pool (N_LOGO_WORKERS threads).
    """
    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    X_all   = OR_data[or_value]['X'].reset_index(drop=True)
    y_all   = OR_data[or_value]['y'].reset_index(drop=True).values
    groups  = OR_data[or_value]['groups']
    n_grp   = len(np.unique(groups))

    print(f"\n{'─'*60}")
    print(f"[OR={or_value}] LOGO: {n_grp} folds  |  thread-pool: {N_LOGO_WORKERS} workers")
    print(f"{'─'*60}")

    logo       = LeaveOneGroupOut()
    fold_splits = list(logo.split(X_all, y_all, groups=groups))

    # ── Parallel LOGO folds ───────────────────────────────────────────────────
    fold_results: dict[int, dict] = {}

    with ThreadPoolExecutor(max_workers=N_LOGO_WORKERS) as pool:
        future_map = {
            pool.submit(
                _run_fold,
                fold_idx, tr_idx, te_idx,
                X_all, y_all, groups,
                or_value, n_grp,
            ): fold_idx
            for fold_idx, (tr_idx, te_idx) in enumerate(fold_splits)
        }
        for future in as_completed(future_map):
            idx = future_map[future]
            fold_results[idx] = future.result()

    # ── Reconstruct ordered lists ─────────────────────────────────────────────
    all_oof_records  = []
    all_fold_metrics = []
    all_fold_params  = []

    for i in range(len(fold_splits)):
        res = fold_results[i]
        all_oof_records.extend(res['oof_records'])
        all_fold_metrics.append(res['fold_metrics'])
        all_fold_params.append(res['best_params'])

    # ── Aggregate OOF metrics ─────────────────────────────────────────────────
    oof_df  = pd.DataFrame(all_oof_records).sort_values('orig_idx').reset_index(drop=True)

    y_true  = oof_df['y_true'].values
    y_lo    = oof_df['y_pred_lo'].values
    y_mid   = oof_df['y_pred_mid'].values
    y_hi    = oof_df['y_pred_hi'].values

    oof_metrics = compute_all_metrics(y_true, y_lo, y_mid, y_hi)

    # ── Pretty-print OOF metrics ──────────────────────────────────────────────
    print(f"\n[OR={or_value}]  ── OOF Performance (overall LOGO) ──")
    print(f"  {'Metric':<20s}  {'Value':>12s}")
    print(f"  {'─'*20}  {'─'*12}")
    point_keys    = ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']
    interval_keys = ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']
    print("  [Point metrics]")
    for k in point_keys:
        print(f"  {k:<20s}  {oof_metrics[k]:>12.4f}")
    print("  [Interval / uncertainty metrics]")
    for k in interval_keys:
        print(f"  {k:<20s}  {oof_metrics[k]:>12.4f}")

    # ── Final model: median hyperparams, retrain on ALL data ─────────────────
    int_keys     = {'n_estimators', 'num_leaves', 'min_child_samples'}
    final_params = {}
    for key in all_fold_params[0]:
        vals = [p[key] for p in all_fold_params]
        if key in int_keys:
            final_params[key] = int(round(float(np.median(vals))))
        else:
            final_params[key] = float(np.median(vals))

    print(f"\n[OR={or_value}] Final model params (median across folds): {final_params}")

    X_all_fit = _cast_cats(X_all)
    m_lo_f    = _build_lgbm(ALPHA_LO,  final_params); m_lo_f.fit(X_all_fit,  y_all)
    m_mid_f   = _build_lgbm(ALPHA_MID, final_params); m_mid_f.fit(X_all_fit, y_all)
    m_hi_f    = _build_lgbm(ALPHA_HI,  final_params); m_hi_f.fit(X_all_fit,  y_all)

    # ── Feature importance (gain, averaged lo + mid + hi) ────────────────────
    imp_avg = (
        m_lo_f.booster_.feature_importance('gain') +
        m_mid_f.booster_.feature_importance('gain') +
        m_hi_f.booster_.feature_importance('gain')
    ) / 3.0
    imp_df = pd.DataFrame({
        'feature'   : X_all.columns.tolist(),
        'importance': imp_avg,
    }).sort_values('importance', ascending=False)

    # ── Save outputs ──────────────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)
    pd.DataFrame(all_fold_metrics).to_csv(or_dir / "fold_metrics.csv", index=False)
    imp_df.to_csv(or_dir / "feature_importance.csv", index=False)

    m_lo_f.booster_.save_model(str(or_dir / "model_lgbm_lo_final.txt"))
    m_mid_f.booster_.save_model(str(or_dir / "model_lgbm_mid_final.txt"))
    m_hi_f.booster_.save_model(str(or_dir / "model_lgbm_hi_final.txt"))

    joblib.dump(m_lo_f,  or_dir / "model_lgbm_lo_final.pkl")
    joblib.dump(m_mid_f, or_dir / "model_lgbm_mid_final.pkl")
    joblib.dump(m_hi_f,  or_dir / "model_lgbm_hi_final.pkl")

    perf_summary = {
        'OR'          : or_value,
        'n_rows'      : int(len(y_all)),
        'n_groups'    : int(n_grp),
        'coverage'    : COVERAGE,
        'alpha_lo'    : ALPHA_LO,
        'alpha_hi'    : ALPHA_HI,
        'final_params': final_params,
        'oof_metrics' : oof_metrics,
        'fold_metrics': all_fold_metrics,
    }
    with open(or_dir / "performance.json", 'w') as fh:
        json.dump(perf_summary, fh, indent=2, cls=_NpEncoder)

    print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/")
    results_store[or_value] = perf_summary


# ═══════════════════════════════════════════════════════════════════════════════
# 8.  Sequential OR loop
# ═══════════════════════════════════════════════════════════════════════════════

print(f"\n{'='*60}")
print(f"Sequential LOGO training: OR groups {OR_TARGETS}")
print(f"Outer: LeaveOneGroupOut  |  Inner: GroupKFold(k={N_INNER_SPLITS})")
print(f"Optuna trials per fold : {N_TRIALS}  |  Optuna n_jobs: 1")
print(f"Coverage target        : {COVERAGE*100:.0f}%  "
      f"(Q{ALPHA_LO*100:.0f} / Q{ALPHA_MID*100:.0f} / Q{ALPHA_HI*100:.0f})")
print(f"LOGO thread-pool       : {N_LOGO_WORKERS} workers")
print('='*60)

results_store: dict = {}

for or_val in OR_TARGETS:
    if or_val not in OR_data:
        print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
        continue
    train_or_group(or_val, results_store)


# ═══════════════════════════════════════════════════════════════════════════════
# 9.  Combined summary
# ═══════════════════════════════════════════════════════════════════════════════

print(f"\n{'='*60}")
print("Combined OOF Performance Summary (LOGO)")
print('='*60)

POINT_KEYS    = ['R2', 'RMSE', 'MAE', 'MAPE', 'Max_Error']
INTERVAL_KEYS = ['PICP', 'MWIP', 'Interval_Score', 'Pinball_lo', 'Pinball_hi']

rows = []
for or_val in OR_TARGETS:
    if or_val not in results_store:
        continue
    r  = results_store[or_val]
    om = r['oof_metrics']
    row = {'OR': or_val, 'N_rows': r['n_rows'], 'N_groups': r['n_groups']}
    for k in POINT_KEYS:
        row[f'OOF_{k}'] = om[k]
    for k in INTERVAL_KEYS:
        row[f'OOF_{k}'] = om[k]
    rows.append(row)

summary_df = pd.DataFrame(rows)
print(summary_df.to_string(index=False))

summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
print(f"\nCombined summary saved → {OUTPUT_DIR / 'combined_performance.csv'}")

print(f"\n{'='*60}")
print("Done.  All outputs saved under  3-QLGBM_Output/")
print()
print("  Per-OR folders (OR_X/, OR_Y/, OR_Z/) each contain:")
print("    oof_predictions.csv     ← LOGO out-of-fold predictions (all rows)")
print("    fold_metrics.csv        ← per-fold R2, RMSE, MAE, MAPE, Max_Error,")
print("                               PICP, MWIP, Interval_Score, Pinball_lo/hi")
print("    feature_importance.csv  ← gain importances (avg lo + mid + hi)")
print("    model_lgbm_lo_final.txt / .pkl")
print("    model_lgbm_mid_final.txt / .pkl")
print("    model_lgbm_hi_final.txt / .pkl")
print("    performance.json        ← full summary including params + metrics")
print()
print("  combined_performance.csv  ← all OR groups side-by-side")
print('='*60)