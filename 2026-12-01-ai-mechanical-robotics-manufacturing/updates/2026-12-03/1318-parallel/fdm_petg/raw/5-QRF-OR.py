"""
5-QRF-OR.py
Quantile random forest for UTS prediction intervals, trained separately per
print orientation (X, Y, Z).
Reads Raw-Data-Set.xlsx from the working folder.

Data: model features are SP, IP, NT, LH, LW, WL, SL, ID, VW, VI, VS, FL
(SP and IP categorical, one-hot encoded; rest numeric). OR (print
orientation) is used only to split the data and is never a model input.
Target is UTS (ultimate tensile strength, MPa). Quantiles come from the
empirical distribution of leaf responses; the median (0.50) is the point
prediction and the outer quantiles (0.05, 0.95) give a 90 % prediction
interval directly.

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
import warnings
import json
import joblib
import numpy as np
import pandas as pd
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed

from sklearn.model_selection import LeaveOneGroupOut, GroupKFold
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.metrics import (
    r2_score,
    mean_squared_error,
    mean_absolute_error,
    max_error,
)
from quantile_forest import RandomForestQuantileRegressor
import optuna
from optuna.samplers import TPESampler

warnings.filterwarnings("ignore")
optuna.logging.set_verbosity(optuna.logging.WARNING)


# ── JSON encoder for numpy scalars ────────────────────────────────────────────
class _NumpyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, np.integer):  return int(obj)
        if isinstance(obj, np.floating): return float(obj)
        if isinstance(obj, np.ndarray):  return obj.tolist()
        return super().default(obj)


# ══════════════════════════════════════════════════════════════════════════════
# USER SETTINGS
# ══════════════════════════════════════════════════════════════════════════════
N_TRIALS        = 50          # Optuna trials per LOGO fold
COVERAGE        = 0.90        # target prediction-interval coverage (90 %)
N_INNER_SPLITS  = 5           # inner GroupKFold folds for Optuna
ALPHA_LO        = (1 - COVERAGE) / 2          # 0.05  → lower quantile
ALPHA_HI        = 1 - (1 - COVERAGE) / 2     # 0.95  → upper quantile
RANDOM_STATE    = 42
OR_TARGETS      = ['X', 'Y', 'Z']             # process in this order

# Fixed feature set – OR is excluded; SP and IP are treated as categorical
FEATURE_COLS    = ['SP', 'IP', 'NT', 'LH', 'LW', 'WL', 'SL', 'ID',
                   'VW', 'VI', 'VS', 'FL']
CAT_COLS        = ['SP', 'IP']                # one-hot encoded
NUM_COLS        = [c for c in FEATURE_COLS if c not in CAT_COLS]

TARGET_COL      = 'UTS'
GROUP_COL       = 'Exp'
SPLIT_COL       = 'OR'       # splits dataset; never used in model training

OPTUNA_N_JOBS   = 1          # sequential Optuna trials → no thread races


# ── Paths ──────────────────────────────────────────────────────────────────────
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)
DATA_FILE  = "Raw-Data-Set.xlsx"
OUTPUT_DIR = Path("2-QRF_Output")
OUTPUT_DIR.mkdir(exist_ok=True)


# ── CPU budget ─────────────────────────────────────────────────────────────────
TOTAL_CORES  = os.cpu_count() or 1
WORKER_CORES = max(1, TOTAL_CORES - 1)   # N − 1 cores for fold workers

print(
    f"CPU budget: {TOTAL_CORES} total → {WORKER_CORES} fold-worker cores "
    f"(1 reserved for OS)  |  Optuna n_jobs={OPTUNA_N_JOBS}"
)


# ══════════════════════════════════════════════════════════════════════════════
# 1. Load data
# ══════════════════════════════════════════════════════════════════════════════
df = pd.read_excel(DATA_FILE)

# Validate required columns
required_cols = [SPLIT_COL, GROUP_COL, TARGET_COL] + FEATURE_COLS
missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

# ── Partition into OR groups ───────────────────────────────────────────────────
Z  = {}   # full sub-dataframe per OR value
XY = {}   # (X_features, y_target) per OR value

for or_value, group_df in df.groupby(SPLIT_COL):
    group_df     = group_df.reset_index(drop=True)
    Z[or_value]  = group_df
    XY[or_value] = (
        group_df[FEATURE_COLS],   # only the fixed feature columns
        group_df[TARGET_COL],
    )

print(f"\nFound {len(Z)} OR groups: {list(Z.keys())}")
for or_val in OR_TARGETS:
    if or_val in XY:
        X, y = XY[or_val]
        grp  = Z[or_val][GROUP_COL]
        print(f"  OR={or_val}: {len(y)} rows, {grp.nunique()} Exp groups")


# ══════════════════════════════════════════════════════════════════════════════
# 2. Metric helpers
# ══════════════════════════════════════════════════════════════════════════════

# ── Point metrics ──────────────────────────────────────────────────────────────
def _mape(y_true, y_pred):
    """Mean Absolute Percentage Error (ignores zero targets)."""
    mask = y_true != 0
    if mask.sum() == 0:
        return float('nan')
    return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100)


def compute_point_metrics(y_true, y_pred):
    """R², RMSE, MAE, MAPE (%), Max_Error using the median (q50) prediction."""
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    return {
        'R2'       : float(r2_score(y_true, y_pred)),
        'RMSE'     : float(np.sqrt(mean_squared_error(y_true, y_pred))),
        'MAE'      : float(mean_absolute_error(y_true, y_pred)),
        'MAPE'     : _mape(y_true, y_pred),
        'Max_Error': float(max_error(y_true, y_pred)),
    }


# ── Uncertainty / interval metrics ────────────────────────────────────────────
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
    """PICP, MWIP, Interval_Score, Pinball_lo, Pinball_hi."""
    return {
        'PICP'          : picp(y_true, y_lo, y_hi),
        'MWIP'          : mwip(y_lo, y_hi),
        'Interval_Score': interval_score(y_true, y_lo, y_hi),
        'Pinball_lo'    : pinball_loss(y_true, y_lo, ALPHA_LO),
        'Pinball_hi'    : pinball_loss(y_true, y_hi, ALPHA_HI),
    }


def compute_all_metrics(y_true, y_pred_q50, y_lo, y_hi):
    """
    Combined point + uncertainty metrics for OOF evaluation.

    Point metrics use the median (q50) prediction.
    Interval metrics use (y_lo, y_hi).
    """
    y_true     = np.asarray(y_true,     dtype=float)
    y_pred_q50 = np.asarray(y_pred_q50, dtype=float)
    y_lo       = np.asarray(y_lo,       dtype=float)
    y_hi       = np.asarray(y_hi,       dtype=float)

    pt  = compute_point_metrics(y_true, y_pred_q50)
    itv = compute_interval_metrics(y_true, y_lo, y_hi)
    return {**pt, **itv}   # R2, RMSE, MAE, MAPE, Max_Error, PICP, MWIP, IS, PB


# ══════════════════════════════════════════════════════════════════════════════
# 3. Preprocessor (fit on training fold only)
# ══════════════════════════════════════════════════════════════════════════════
def build_preprocessor(X):
    """
    Build a ColumnTransformer that one-hot-encodes CAT_COLS and passes
    NUM_COLS through unchanged.  Only columns present in X are included.
    """
    cat_present = [c for c in CAT_COLS if c in X.columns]
    num_present = [c for c in NUM_COLS if c in X.columns]
    pre = ColumnTransformer(
        transformers=[
            ('ohe', OneHotEncoder(
                sparse_output=False,
                handle_unknown='ignore',
                drop='first',
            ), cat_present),
            ('num', 'passthrough', num_present),
        ],
        remainder='drop',
    )
    return pre, cat_present, num_present


# ══════════════════════════════════════════════════════════════════════════════
# 4. QRF helpers
# ══════════════════════════════════════════════════════════════════════════════
def build_qrf(params, n_jobs=1):
    return RandomForestQuantileRegressor(
        n_estimators      = params['n_estimators'],
        max_depth         = params['max_depth'],
        min_samples_split = params['min_samples_split'],
        min_samples_leaf  = params['min_samples_leaf'],
        max_features      = params['max_features'],
        random_state      = RANDOM_STATE,
        n_jobs            = n_jobs,
    )


def qrf_predict(model, X):
    """Return (y_lo, y_q50, y_hi); enforce lo ≤ hi."""
    preds = model.predict(X, quantiles=[ALPHA_LO, 0.5, ALPHA_HI])  # (n, 3)
    y_lo, y_q50, y_hi = preds[:, 0], preds[:, 1], preds[:, 2]
    y_lo, y_hi = np.minimum(y_lo, y_hi), np.maximum(y_lo, y_hi)
    return y_lo, y_q50, y_hi


# ══════════════════════════════════════════════════════════════════════════════
# 5. Inner CV objective for Optuna
# ══════════════════════════════════════════════════════════════════════════════
def inner_cv_objective(params, X_tr_enc, y_tr, groups_tr):
    """
    GroupKFold CV on the LOGO training fold.  Returns mean Interval Score.
    Each QRF uses n_jobs=1 to avoid competing with sibling fold workers.
    """
    gkf    = GroupKFold(n_splits=min(N_INNER_SPLITS, len(np.unique(groups_tr))))
    scores = []

    for in_tr_idx, in_val_idx in gkf.split(X_tr_enc, y_tr, groups=groups_tr):
        model = build_qrf(params, n_jobs=1)
        model.fit(X_tr_enc[in_tr_idx], y_tr[in_tr_idx])
        y_lo, _q50, y_hi = qrf_predict(model, X_tr_enc[in_val_idx])
        scores.append(interval_score(y_tr[in_val_idx], y_lo, y_hi))

    return float(np.mean(scores))


# ══════════════════════════════════════════════════════════════════════════════
# 6. Single LOGO fold worker  (top-level → picklable by ProcessPoolExecutor)
# ══════════════════════════════════════════════════════════════════════════════
def _run_fold(fold_args: dict) -> dict:
    """
    Train and evaluate one LOGO fold.

    Parameters (via fold_args dict)
    --------------------------------
    fold_idx, tr_idx, te_idx  : fold indices
    X_all_values              : list-of-lists (raw feature values)
    y_all_values              : list (target values)
    groups                    : list (Exp group labels)
    feature_cols              : list[str]
    or_value                  : OR label (for Optuna study name)
    n_jobs_qrf                : int (always 1 for workers)

    Returns
    -------
    dict with keys:
        fold_idx, held_out_group, oof_records, fold_metric, best_params
    """
    fold_idx   = fold_args['fold_idx']
    tr_idx     = fold_args['tr_idx']
    te_idx     = fold_args['te_idx']
    X_all      = pd.DataFrame(fold_args['X_all_values'],
                              columns=fold_args['feature_cols'])
    y_all      = np.array(fold_args['y_all_values'])
    groups     = np.array(fold_args['groups'])
    or_value   = fold_args['or_value']
    n_jobs_qrf = fold_args['n_jobs_qrf']

    held_out_group = np.unique(groups[te_idx])[0]

    X_tr_raw = X_all.iloc[tr_idx].reset_index(drop=True)
    X_te_raw = X_all.iloc[te_idx].reset_index(drop=True)
    y_tr     = y_all[tr_idx]
    y_te     = y_all[te_idx]
    grp_tr   = groups[tr_idx]

    # Preprocessor fitted on training split only
    pre, _cat, _num = build_preprocessor(X_tr_raw)
    X_tr_enc = pre.fit_transform(X_tr_raw)
    X_te_enc = pre.transform(X_te_raw)

    # ── Inner Optuna tuning ────────────────────────────────────────────────────
    def optuna_obj(trial):
        params = {
            'n_estimators'     : trial.suggest_int('n_estimators', 100, 800),
            'max_depth'        : trial.suggest_int('max_depth', 3, 20),
            'min_samples_split': trial.suggest_int('min_samples_split', 2, 20),
            'min_samples_leaf' : trial.suggest_int('min_samples_leaf', 1, 20),
            'max_features'     : trial.suggest_categorical(
                                   'max_features', ['sqrt', 'log2', 0.5, 0.75, 1.0]),
        }
        return inner_cv_objective(params, X_tr_enc, y_tr, grp_tr)

    study = optuna.create_study(
        direction='minimize',
        sampler=TPESampler(seed=RANDOM_STATE + fold_idx),
        study_name=f"OR_{or_value}_fold{fold_idx}",
    )
    study.optimize(
        optuna_obj,
        n_trials=N_TRIALS,
        n_jobs=OPTUNA_N_JOBS,   # 1 → sequential trials
        show_progress_bar=False,
    )
    best_p = study.best_params

    # ── Fold model ──────────────────────────────────────────────────────────────
    model = build_qrf(best_p, n_jobs=n_jobs_qrf)
    model.fit(X_tr_enc, y_tr)
    y_lo, y_q50, y_hi = qrf_predict(model, X_te_enc)

    # ── OOF records (one row per test sample) ──────────────────────────────────
    oof_records = []
    for i, orig_idx in enumerate(te_idx):
        oof_records.append({
            'orig_idx'      : int(orig_idx),
            'Exp_group'     : held_out_group,
            'y_true'        : float(y_te[i]),
            'y_pred_lo'     : float(y_lo[i]),
            'y_pred_q50'    : float(y_q50[i]),
            'y_pred_hi'     : float(y_hi[i]),
            'interval_width': float(y_hi[i] - y_lo[i]),
            'covered'       : bool(y_lo[i] <= y_te[i] <= y_hi[i]),
        })

    # ── Fold-level metrics (point + interval) ──────────────────────────────────
    fm = compute_all_metrics(y_te, y_q50, y_lo, y_hi)
    fm['fold']        = int(fold_idx)
    fm['held_out']    = str(held_out_group)
    fm['n_test_rows'] = int(len(te_idx))

    return {
        'fold_idx'      : fold_idx,
        'held_out_group': held_out_group,
        'oof_records'   : oof_records,
        'fold_metric'   : fm,
        'best_params'   : best_p,
    }


# ══════════════════════════════════════════════════════════════════════════════
# 7. Per-OR training function
# ══════════════════════════════════════════════════════════════════════════════
def train_or_group(or_value):
    """
    Full LOGO cross-validation for one OR value.

    Folds are dispatched to a ProcessPoolExecutor using WORKER_CORES = N−1
    processes.  Each fold's QRF runs single-threaded (n_jobs=1) so that
    parallelism comes from running many folds concurrently, not from each
    tree builder spawning additional threads.  Optuna is pinned to
    n_jobs=1 (sequential trials) to avoid resource contention.
    """
    or_dir = OUTPUT_DIR / f"OR_{or_value}"
    or_dir.mkdir(exist_ok=True)

    X_all  = XY[or_value][0].reset_index(drop=True)
    y_all  = XY[or_value][1].reset_index(drop=True)
    groups = Z[or_value][GROUP_COL].reset_index(drop=True).values
    n_groups = len(np.unique(groups))

    print(
        f"\n[OR={or_value}] Starting LOGO ({n_groups} folds) "
        f"| {WORKER_CORES} parallel fold workers …"
    )

    logo = LeaveOneGroupOut()

    # Build serialisable args dicts (ProcessPoolExecutor needs picklable input)
    fold_args_list = []
    for fold_idx, (tr_idx, te_idx) in enumerate(
            logo.split(X_all, y_all, groups=groups)):
        fold_args_list.append({
            'fold_idx'    : fold_idx,
            'tr_idx'      : tr_idx,
            'te_idx'      : te_idx,
            'X_all_values': X_all.values.tolist(),
            'y_all_values': y_all.values.tolist(),
            'groups'      : groups.tolist(),
            'feature_cols': list(X_all.columns),
            'or_value'    : or_value,
            'n_jobs_qrf'  : 1,   # single-thread per fold; concurrency = many folds
        })

    # ── Parallel fold execution ────────────────────────────────────────────────
    fold_results = [None] * n_groups
    oof_records  = []

    with ProcessPoolExecutor(max_workers=WORKER_CORES) as executor:
        future_to_fold = {
            executor.submit(_run_fold, args): args['fold_idx']
            for args in fold_args_list
        }
        for future in as_completed(future_to_fold):
            result = future.result()
            fi     = result['fold_idx']
            fold_results[fi] = result
            oof_records.extend(result['oof_records'])

            fm = result['fold_metric']
            print(
                f"  [OR={or_value}] Fold {fi+1:2d}/{n_groups}"
                f"  (group={result['held_out_group']})"
                f"  R²={fm['R2']:.4f}"
                f"  RMSE={fm['RMSE']:.4f}"
                f"  MAE={fm['MAE']:.4f}"
                f"  MAPE={fm['MAPE']:.2f}%"
                f"  MaxErr={fm['Max_Error']:.4f}"
                f"  PICP={fm['PICP']:.3f}"
                f"  MWIP={fm['MWIP']:.3f}"
                f"  IS={fm['Interval_Score']:.4f}"
                f"  PB_lo={fm['Pinball_lo']:.4f}"
                f"  PB_hi={fm['Pinball_hi']:.4f}"
                f"  ✓"
            )

            # Incremental OOF CSV after every completed fold
            (pd.DataFrame(oof_records)
               .sort_values('orig_idx')
               .reset_index(drop=True)
               .to_csv(or_dir / "oof_predictions.csv", index=False))

    # ── Aggregate OOF metrics across all LOGO folds ───────────────────────────
    oof_df     = (pd.DataFrame(oof_records)
                    .sort_values('orig_idx')
                    .reset_index(drop=True))
    oof_y_true = oof_df['y_true'].values
    oof_y_q50  = oof_df['y_pred_q50'].values
    oof_y_lo   = oof_df['y_pred_lo'].values
    oof_y_hi   = oof_df['y_pred_hi'].values

    # ── OOF evaluation: point + uncertainty metrics ────────────────────────────
    oof_metrics = compute_all_metrics(oof_y_true, oof_y_q50, oof_y_lo, oof_y_hi)

    print(f"\n[OR={or_value}] ── OOF Evaluation (all LOGO folds combined) ──")
    print(f"  {'─'*42}")
    print(f"  {'Point metrics':}")
    print(f"  {'R2':20s}: {oof_metrics['R2']:.6f}")
    print(f"  {'RMSE':20s}: {oof_metrics['RMSE']:.6f}")
    print(f"  {'MAE':20s}: {oof_metrics['MAE']:.6f}")
    print(f"  {'MAPE (%)':20s}: {oof_metrics['MAPE']:.4f}")
    print(f"  {'Max_Error':20s}: {oof_metrics['Max_Error']:.6f}")
    print(f"  {'─'*42}")
    print(f"  {'Uncertainty metrics':}")
    print(f"  {'PICP':20s}: {oof_metrics['PICP']:.6f}")
    print(f"  {'MWIP':20s}: {oof_metrics['MWIP']:.6f}")
    print(f"  {'Interval_Score':20s}: {oof_metrics['Interval_Score']:.6f}")
    print(f"  {'Pinball_lo':20s}: {oof_metrics['Pinball_lo']:.6f}")
    print(f"  {'Pinball_hi':20s}: {oof_metrics['Pinball_hi']:.6f}")
    print(f"  {'─'*42}")

    # ── Final model: retrain on ALL data with median / mode of fold params ─────
    fold_params = [r['best_params'] for r in fold_results]
    int_keys    = ['n_estimators', 'max_depth', 'min_samples_split', 'min_samples_leaf']
    cat_keys    = ['max_features']
    final_params = {}
    for key in fold_params[0]:
        vals = [p[key] for p in fold_params]
        if key in int_keys:
            final_params[key] = int(round(float(np.median(vals))))
        elif key in cat_keys:
            final_params[key] = max(set(vals), key=vals.count)
        else:
            final_params[key] = float(np.median(vals))

    print(f"[OR={or_value}] Final model params (median/mode over folds): {final_params}")

    pre_final, CAT_f, NUM_f = build_preprocessor(X_all)
    X_all_enc = pre_final.fit_transform(X_all)

    ohe_names = []
    if CAT_f:
        ohe_names = list(
            pre_final.named_transformers_['ohe'].get_feature_names_out(CAT_f)
        )
    feature_names_enc = ohe_names + NUM_f

    # Final model gets all worker cores for this single fit
    model_final = build_qrf(final_params, n_jobs=WORKER_CORES)
    model_final.fit(X_all_enc, y_all.values)

    # ── Feature importance ─────────────────────────────────────────────────────
    imp_df = (
        pd.DataFrame({
            'feature'   : feature_names_enc,
            'importance': model_final.feature_importances_,
        })
        .sort_values('importance', ascending=False)
        .reset_index(drop=True)
    )

    # ── Save outputs ───────────────────────────────────────────────────────────
    oof_df.to_csv(or_dir / "oof_predictions.csv", index=False)
    pd.DataFrame([r['fold_metric'] for r in fold_results]).to_csv(
        or_dir / "fold_metrics.csv", index=False
    )
    imp_df.to_csv(or_dir / "feature_importance.csv", index=False)

    joblib.dump(model_final, or_dir / "model_qrf_final.pkl")
    joblib.dump(pre_final,   or_dir / "preprocessor.pkl")

    perf_summary = {
        'OR'          : or_value,
        'n_rows'      : int(len(y_all)),
        'n_groups'    : int(n_groups),
        'feature_cols': FEATURE_COLS,
        'cat_cols'    : CAT_COLS,
        'num_cols'    : NUM_COLS,
        'final_params': final_params,
        'oof_metrics' : oof_metrics,        # point + uncertainty
        'fold_metrics': [r['fold_metric'] for r in fold_results],
    }
    with open(or_dir / "performance.json", 'w') as f:
        json.dump(perf_summary, f, indent=2, cls=_NumpyEncoder)

    print(f"[OR={or_value}] ✓ All outputs saved → {or_dir}/")
    return perf_summary


# ══════════════════════════════════════════════════════════════════════════════
# 8. Main – sequential OR loop
# ══════════════════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    print(f"\n{'='*70}")
    print("Sequential LOGO-QRF Training")
    print(f"  OR groups (in order): {OR_TARGETS}")
    print(f"  Feature columns     : {FEATURE_COLS}")
    print(f"  Categorical cols    : {CAT_COLS}  (one-hot encoded)")
    print(f"  Numeric cols        : {NUM_COLS}")
    print(f"  Target              : {TARGET_COL}")
    print(f"  Outer CV            : LeaveOneGroupOut on '{GROUP_COL}'")
    print(f"  Inner CV            : GroupKFold(k={N_INNER_SPLITS}) + Optuna({N_TRIALS} trials)")
    print(f"  Coverage target     : {COVERAGE*100:.0f}%  "
          f"[{ALPHA_LO:.2f}, {ALPHA_HI:.2f}]")
    print(f"  Parallelism         : {WORKER_CORES} fold workers (N_cores − 1); "
          f"Optuna n_jobs={OPTUNA_N_JOBS}")
    print(f"  OOF metrics         : R², RMSE, MAE, MAPE, Max_Error + "
          f"PICP, MWIP, IS, Pinball_lo/hi")
    print('='*70)

    results_store = {}

    # Sequential: one OR group at a time
    for or_val in OR_TARGETS:
        if or_val not in XY:
            print(f"[WARNING] OR group '{or_val}' not found in data — skipping.")
            continue
        results_store[or_val] = train_or_group(or_val)

    # ── Combined OOF summary table ─────────────────────────────────────────────
    print(f"\n{'='*70}")
    print("Combined OOF Performance Summary (all OR groups, LOGO evaluation)")
    print('='*70)

    rows = []
    for or_val in OR_TARGETS:
        if or_val not in results_store:
            continue
        r  = results_store[or_val]
        om = r['oof_metrics']
        rows.append({
            'OR'          : or_val,
            'N_rows'      : r['n_rows'],
            'N_groups'    : r['n_groups'],
            # Point metrics
            'OOF_R2'      : round(om['R2'],        6),
            'OOF_RMSE'    : round(om['RMSE'],      6),
            'OOF_MAE'     : round(om['MAE'],       6),
            'OOF_MAPE_pct': round(om['MAPE'],      4),
            'OOF_MaxErr'  : round(om['Max_Error'], 6),
            # Uncertainty metrics
            'OOF_PICP'    : round(om['PICP'],           6),
            'OOF_MWIP'    : round(om['MWIP'],           6),
            'OOF_IS'      : round(om['Interval_Score'], 6),
            'OOF_PB_lo'   : round(om['Pinball_lo'],     6),
            'OOF_PB_hi'   : round(om['Pinball_hi'],     6),
        })

    summary_df = pd.DataFrame(rows)

    # Pretty-print split into two sub-tables for readability
    point_cols = ['OR', 'N_rows', 'N_groups',
                  'OOF_R2', 'OOF_RMSE', 'OOF_MAE', 'OOF_MAPE_pct', 'OOF_MaxErr']
    uncert_cols = ['OR', 'OOF_PICP', 'OOF_MWIP', 'OOF_IS', 'OOF_PB_lo', 'OOF_PB_hi']

    print("\n── Point Metrics ──")
    print(summary_df[point_cols].to_string(index=False))

    print("\n── Uncertainty Metrics ──")
    print(summary_df[uncert_cols].to_string(index=False))

    summary_df.to_csv(OUTPUT_DIR / "combined_performance.csv", index=False)
    print(f"\nFull combined summary → {OUTPUT_DIR / 'combined_performance.csv'}")

    print(f"\n{'='*70}")
    print("Done.  All outputs saved under  2-QRF_Output/")
    print("  OR_X/, OR_Y/, OR_Z/ each contain:")
    print("    model_qrf_final.pkl     ← final QRF (trained on ALL data)")
    print("    preprocessor.pkl        ← fitted encoder for inference")
    print("    oof_predictions.csv     ← LOGO OOF predictions (all rows)")
    print("    fold_metrics.csv        ← per-fold point + interval metrics")
    print("    feature_importance.csv  ← MDI feature importances")
    print("    performance.json        ← full summary including params & metrics")
    print("  combined_performance.csv  ← cross-OR comparison (point + interval)")
    print('='*70)