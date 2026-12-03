"""
Training/Tuning Pipeline v2 (addresses Reviewer 1, Comment R1.4/R1.5,
Results in Engineering major-revision round, Ms. RINENG-D-26-26016).

This script replaces two unsubstantiated/weak aspects of the original
src/train_and_tune_models.py (kept untouched as the historical/original record):

  1. The manuscript claimed hyperparameters were "tuned via 5-Fold
     Cross-Validation with Bayesian optimization," but the original script used
     hardcoded fixed hyperparameters with no search/CV loop at all. Here, every
     one of the 5 regressors is tuned with a REAL sklearn.model_selection.
     RandomizedSearchCV (5-fold CV, n_iter=20, scoring='r2') over an explicit,
     documented per-model search space, fit ONLY on the training split. The
     selected best estimator (refit on the full training split by
     RandomizedSearchCV's refit=True default) is then evaluated exactly once on
     the held-out test split.

  2. The original split was a plain train_test_split(..., test_size=0.2,
     random_state=42) with no stratification. Here the split is stratified by a
     composite key of 'regime' + 'material' (6 regimes x 2 materials = up to 12
     strata), built at the dataframe level BEFORE build_features() is called, so
     that X/y/strata indices stay perfectly aligned.

Both 'pure' and 'physics' feature modes (src/feature_engineering.py) are run.
Outputs:
  - data/train_and_tune_v2_results.csv        (final test-set R2/RMSE/MAE/MAPE per model x mode)
  - data/train_and_tune_v2_best_params.json   (selected best hyperparameters per model x mode)
"""
import numpy as np
import pandas as pd
import os
import sys
import json
import time
import pickle
import warnings

from sklearn.model_selection import train_test_split, RandomizedSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.svm import SVR
import xgboost as xgb
import lightgbm as lgb

warnings.filterwarnings('ignore')

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from feature_engineering import build_features

RANDOM_STATE = 42
N_ITER = 20
CV_FOLDS = 5


def make_search_spaces():
    """
    Per-model RandomizedSearchCV configurations. Each entry is
    (estimator_wrapped_in_TransformedTargetRegressor, param_distributions_dict)
    where param keys are prefixed to reach the underlying regressor inside the
    TransformedTargetRegressor (and, where present, inside an inner Pipeline's
    named step), exactly as scikit-learn's nested-estimator parameter routing
    requires.
    """
    search_spaces = {}

    # ---------------- XGBoost ----------------
    # n_jobs=1 on the inner estimator: parallelism happens at the
    # RandomizedSearchCV level (n_jobs=-1) to avoid thread oversubscription.
    xgb_est = TransformedTargetRegressor(
        regressor=xgb.XGBRegressor(random_state=RANDOM_STATE, n_jobs=1),
        func=np.log1p, inverse_func=np.expm1
    )
    xgb_params = {
        'regressor__n_estimators': [200, 300, 400, 600, 800, 1000],
        'regressor__max_depth': [3, 4, 5, 6, 7, 8, 9],
        'regressor__learning_rate': [0.01, 0.02, 0.03, 0.05, 0.08, 0.1],
        'regressor__subsample': [0.6, 0.7, 0.8, 0.85, 0.9, 1.0],
        'regressor__colsample_bytree': [0.6, 0.7, 0.8, 0.85, 0.9, 1.0],
    }
    search_spaces['XGBoost'] = (xgb_est, xgb_params)

    # ---------------- LightGBM ----------------
    lgb_est = TransformedTargetRegressor(
        regressor=lgb.LGBMRegressor(random_state=RANDOM_STATE, verbose=-1, n_jobs=1),
        func=np.log1p, inverse_func=np.expm1
    )
    lgb_params = {
        'regressor__n_estimators': [200, 300, 400, 600, 800, 1000],
        'regressor__num_leaves': [15, 31, 45, 63, 90, 127],
        'regressor__learning_rate': [0.01, 0.02, 0.03, 0.05, 0.08, 0.1],
        'regressor__subsample': [0.6, 0.7, 0.8, 0.85, 0.9, 1.0],
    }
    search_spaces['LightGBM'] = (lgb_est, lgb_params)

    # ---------------- Random Forest ----------------
    rf_est = TransformedTargetRegressor(
        regressor=RandomForestRegressor(random_state=RANDOM_STATE, n_jobs=1),
        func=np.log1p, inverse_func=np.expm1
    )
    rf_params = {
        'regressor__n_estimators': [100, 200, 300, 400, 600],
        'regressor__max_depth': [8, 10, 12, 16, 20, None],
        'regressor__min_samples_split': [2, 3, 4, 6, 8, 10],
        'regressor__min_samples_leaf': [1, 2, 3, 4],
    }
    search_spaces['Random Forest'] = (rf_est, rf_params)

    # ---------------- Deep ANN (MLP) ----------------
    mlp_est = TransformedTargetRegressor(
        regressor=Pipeline([
            ('scaler', StandardScaler()),
            ('mlp', MLPRegressor(
                activation='relu', solver='adam', max_iter=700,
                early_stopping=True, random_state=RANDOM_STATE
            ))
        ]),
        func=np.log1p, inverse_func=np.expm1
    )
    mlp_params = {
        'regressor__mlp__hidden_layer_sizes': [(64, 32), (128, 64), (128, 64, 32), (100, 50, 25), (64, 64, 32)],
        'regressor__mlp__alpha': [0.0001, 0.0005, 0.001, 0.005, 0.01],
        'regressor__mlp__learning_rate_init': [0.0005, 0.001, 0.003, 0.005],
    }
    search_spaces['Deep ANN (MLP)'] = (mlp_est, mlp_params)

    # ---------------- Support Vector Regressor ----------------
    svr_est = TransformedTargetRegressor(
        regressor=Pipeline([
            ('scaler', StandardScaler()),
            ('svr', SVR(kernel='rbf'))
        ]),
        func=np.log1p, inverse_func=np.expm1
    )
    svr_params = {
        'regressor__svr__C': [1.0, 5.0, 10.0, 20.0, 50.0, 100.0],
        'regressor__svr__epsilon': [0.005, 0.01, 0.02, 0.05, 0.1],
        'regressor__svr__gamma': ['scale', 'auto', 0.001, 0.01, 0.1],
    }
    search_spaces['Support Vector Regressor'] = (svr_est, svr_params)

    return search_spaces


def strip_prefix(params, prefix_chain):
    """Rename nested param keys (e.g. 'regressor__mlp__alpha') down to the
    bare hyperparameter name (e.g. 'alpha') for compact, readable JSON output,
    while keeping the full nested key as well for exact reproducibility."""
    return params  # keep full nested keys verbatim; see note printed in main()


def tune_and_evaluate(df, mode, seed=RANDOM_STATE):
    # Build the stratification key at the dataframe level BEFORE build_features(),
    # so X/y/strata indices stay perfectly aligned.
    strat_key = df['regime'].astype(str) + '_' + df['material'].astype(str)

    X, y = build_features(df, mode=mode)

    idx_train, idx_test = train_test_split(
        np.arange(len(df)), test_size=0.2, random_state=seed, stratify=strat_key.values
    )
    X_train, X_test = X.iloc[idx_train].reset_index(drop=True), X.iloc[idx_test].reset_index(drop=True)
    y_train, y_test = y[idx_train], y[idx_test]

    print(f"\n[MODE: {mode.upper()}] n_features={X.shape[1]} | train={len(X_train)} | test={len(X_test)}")
    print(f"  Stratify key cardinality: {strat_key.nunique()} strata (regime x material)")

    rows = []
    best_params_mode = {}

    for name, (estimator, param_dist) in make_search_spaces().items():
        t0 = time.time()
        search = RandomizedSearchCV(
            estimator=estimator,
            param_distributions=param_dist,
            n_iter=N_ITER,
            cv=CV_FOLDS,
            scoring='r2',
            random_state=seed,
            n_jobs=-1,
            refit=True,
            verbose=0
        )
        search.fit(X_train, y_train)
        dt = time.time() - t0

        best_est = search.best_estimator_
        y_pred_test = best_est.predict(X_test)

        r2_te = r2_score(y_test, y_pred_test)
        rmse_te = float(np.sqrt(mean_squared_error(y_test, y_pred_test)))
        mae_te = float(mean_absolute_error(y_test, y_pred_test))
        nz = y_test > 0.05
        mape_te = float(mean_absolute_percentage_error(y_test[nz], y_pred_test[nz]) * 100.0)

        rows.append({
            'mode': mode, 'model': name, 'n_features': X.shape[1],
            'cv_best_R2': round(float(search.best_score_), 5),
            'test_R2': round(float(r2_te), 5), 'RMSE_kg': round(rmse_te, 4),
            'MAE_kg': round(mae_te, 4), 'MAPE_pct': round(mape_te, 3),
            'search_time_s': round(dt, 2)
        })
        best_params_mode[name] = search.best_params_

        os.makedirs('models', exist_ok=True)
        sanitized = name.replace(' (', '_').replace(')', '').replace(' ', '_')
        model_path = f'models/{mode}_{sanitized}.pkl'
        with open(model_path, 'wb') as mf:
            pickle.dump(best_est, mf)
        print(f"  [SAVED] {model_path}")

        print(f"  [{mode:<8}] {name:<25} | CV-best R2={search.best_score_:.5f} | "
              f"Test R2={r2_te:.5f} | RMSE={rmse_te:7.4f} kg | MAE={mae_te:6.4f} kg | "
              f"MAPE={mape_te:6.3f}% | search_time={dt:7.1f}s")
        print(f"      best_params: {search.best_params_}")

    return rows, best_params_mode


def main():
    df = pd.read_csv('data/dataset_10000_LTB.csv')
    print("=" * 100)
    print("TRAIN & TUNE PIPELINE v2 -- STRATIFIED SPLIT + RandomizedSearchCV")
    print("(Reviewer 1, hyperparameter-tuning-claim and stratification comments,")
    print(" Results in Engineering major-revision round, Ms. RINENG-D-26-26016)")
    print(f"Dataset: {len(df)} samples | CV folds={CV_FOLDS} | n_iter={N_ITER} | scoring=r2")
    print("=" * 100)

    all_rows = []
    all_best_params = {}

    for mode in ['pure', 'physics']:
        rows, best_params_mode = tune_and_evaluate(df, mode)
        all_rows.extend(rows)
        all_best_params[mode] = best_params_mode

    out_df = pd.DataFrame(all_rows)
    os.makedirs('data', exist_ok=True)
    out_df.to_csv('data/train_and_tune_v2_results.csv', index=False)
    with open('data/train_and_tune_v2_best_params.json', 'w') as f:
        json.dump(all_best_params, f, indent=2, default=str)

    print("\n" + "=" * 100)
    print("FINAL TEST-SET RESULTS (stratified split, RandomizedSearchCV-selected hyperparameters)")
    print("=" * 100)
    for mode in ['pure', 'physics']:
        sub = out_df[out_df['mode'] == mode].sort_values('test_R2', ascending=False)
        print(f"\n-- mode = {mode} --")
        for _, r in sub.iterrows():
            print(f"  {r['model']:<25} R2={r['test_R2']:.5f}  RMSE={r['RMSE_kg']:.4f} kg  "
                  f"MAE={r['MAE_kg']:.4f} kg  MAPE={r['MAPE_pct']:.3f}%")

    print("\nSaved results to data/train_and_tune_v2_results.csv")
    print("Saved best hyperparameters to data/train_and_tune_v2_best_params.json")


if __name__ == '__main__':
    main()
