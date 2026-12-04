"""
Leakage/Circularity Ablation Study (addresses Reviewer 1, Comments R1.2 and R1.3,
Results in Engineering major-revision round, Ms. RINENG-D-26-26016).

Pcr_kg is computed in src/generate_10k_data.py as a deterministic closed-form
function of DY, DT, DYT, height_h, and length_L:
    Pcr_N = (16.94 * h / L**2) * sqrt(DY*DT - DYT**2);  Pcr_kg = Pcr_N / 9.81
The 'physics' feature set (src/feature_engineering.py) includes DY, DT, DYT,
height_h, and length_L as literal input features alongside the label. This
script trains the same 5 regressors (same hyperparameters as
src/train_and_tune_models.py) on two additional, controlled feature variants
that isolate the role of (a) the CLT invariants and (b) direct geometry (h, L),
holding ply-angle and material-composition features constant across all four
variants, to report an honest, reproducible answer to how much of the
'physics-informed' accuracy gain survives when the label-generating variables
are excluded.

Four variants (fixed base of material_code + ply angles/harmonics in all four):
  (a) angles_only          : base only. No geometry, no micromechanics, no invariants.
  (b) invariants_no_geom   : base + micromechanics + DY/DT/DYT/coupling_ratio. No h, L, t.
  (c) pure (existing)      : base + geometry (h, L, t, ratios). No micromechanics, no invariants.
  (d) physics (existing)   : base + geometry + micromechanics + invariants. (= current paper's
                              "Physics-Informed" feature set, 36 features.)
"""
import numpy as np
import pandas as pd
import os
import sys
import json
import time

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
from sklearn.ensemble import RandomForestRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.svm import SVR
import xgboost as xgb
import lightgbm as lgb

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from feature_engineering import build_features


def make_models():
    # Identical configuration to src/train_and_tune_models.py, for a fair, apples-to-apples
    # comparison across feature variants (only the feature set changes, nothing else).
    return {
        'XGBoost': TransformedTargetRegressor(
            regressor=xgb.XGBRegressor(
                n_estimators=600, learning_rate=0.03, max_depth=7,
                subsample=0.85, colsample_bytree=0.85, random_state=42, n_jobs=-1
            ),
            func=np.log1p, inverse_func=np.expm1
        ),
        'LightGBM': TransformedTargetRegressor(
            regressor=lgb.LGBMRegressor(
                n_estimators=600, learning_rate=0.03, num_leaves=63,
                subsample=0.85, random_state=42, verbose=-1, n_jobs=-1
            ),
            func=np.log1p, inverse_func=np.expm1
        ),
        'Random Forest': TransformedTargetRegressor(
            regressor=RandomForestRegressor(
                n_estimators=300, max_depth=16, min_samples_split=3,
                random_state=42, n_jobs=-1
            ),
            func=np.log1p, inverse_func=np.expm1
        ),
        'Deep ANN (MLP)': TransformedTargetRegressor(
            regressor=Pipeline([
                ('scaler', StandardScaler()),
                ('mlp', MLPRegressor(
                    hidden_layer_sizes=(128, 64, 32), activation='relu', solver='adam',
                    alpha=0.0001, max_iter=700, early_stopping=True, random_state=42
                ))
            ]),
            func=np.log1p, inverse_func=np.expm1
        ),
        'Support Vector Regressor': TransformedTargetRegressor(
            regressor=Pipeline([
                ('scaler', StandardScaler()),
                ('svr', SVR(C=20.0, epsilon=0.02, kernel='rbf'))
            ]),
            func=np.log1p, inverse_func=np.expm1
        )
    }


def evaluate_variant(df, mode, seed=42):
    X, y = build_features(df, mode=mode)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=seed)

    rows = []
    for name, model in make_models().items():
        t0 = time.time()
        model.fit(X_train, y_train)
        dt = time.time() - t0

        y_pred_test = model.predict(X_test)
        r2_te = r2_score(y_test, y_pred_test)
        rmse_te = float(np.sqrt(mean_squared_error(y_test, y_pred_test)))
        mae_te = float(mean_absolute_error(y_test, y_pred_test))
        nz = y_test > 0.05
        mape_te = float(mean_absolute_percentage_error(y_test[nz], y_pred_test[nz]) * 100.0)

        rows.append({
            'variant': mode, 'n_features': X.shape[1], 'model': name,
            'test_R2': round(float(r2_te), 5), 'RMSE_kg': round(rmse_te, 4),
            'MAE_kg': round(mae_te, 4), 'MAPE_pct': round(mape_te, 3),
            'train_time_s': round(dt, 2)
        })
        print(f"  [{mode:<20}] {name:<25} | R2={r2_te:.5f} | RMSE={rmse_te:7.4f} kg | "
              f"MAE={mae_te:6.4f} kg | MAPE={mape_te:6.3f}% | n_feat={X.shape[1]}")
    return rows


def main():
    df = pd.read_csv('data/dataset_10000_LTB.csv')
    print("=" * 100)
    print("LEAKAGE / CIRCULARITY ABLATION STUDY  (Reviewer 1, Comments R1.2 / R1.3)")
    print(f"Dataset: {len(df)} samples")
    print("=" * 100)

    all_rows = []
    for mode in ['angles_only', 'invariants_no_geom', 'pure', 'physics']:
        print(f"\n--- Variant: {mode} ---")
        all_rows.extend(evaluate_variant(df, mode))

    out_df = pd.DataFrame(all_rows)
    os.makedirs('data', exist_ok=True)
    out_df.to_csv('data/ablation_leakage_results.csv', index=False)

    print("\n" + "=" * 100)
    print("SUMMARY (best model per variant, by test R2)")
    print("=" * 100)
    for mode in ['angles_only', 'invariants_no_geom', 'pure', 'physics']:
        sub = out_df[out_df['variant'] == mode].sort_values('test_R2', ascending=False)
        best = sub.iloc[0]
        print(f"{mode:<20} (n_feat={int(best['n_features']):2d}): best = {best['model']:<25} "
              f"R2={best['test_R2']:.5f}  MAPE={best['MAPE_pct']:.3f}%")

    print("\nSaved full results to data/ablation_leakage_results.csv")


if __name__ == '__main__':
    main()
