"""
Experimental Blind Benchmark:
Validates the trained ML models against the 10 real laboratory specimens
tested by Dr. Mohammad Bani Hani and characterized by Southwell technique.
"""
import numpy as np
import pandas as pd
import pickle
import os
import sys
import matplotlib.pyplot as plt
import seaborn as sns

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from feature_engineering import build_features


def _align_to_model(X, model):
    """
    Reindex a feature DataFrame's columns to match the exact column order a fitted sklearn
    estimator/pipeline recorded at fit time (model.feature_names_in_).

    BUGFIX: feature_engineering.build_features()'s column order for mode='physics'/'pure'
    has recently changed (a same-day edit made for separate ablation-study work moved the
    angle/harmonic block before the geometry block, while keeping the 'pure'/'physics'
    FEATURE SET itself unchanged). The models in models/*.pkl were trained against the
    OLDER column order. With the scikit-learn/XGBoost versions installed in this
    environment, calling .predict() with mismatched column ORDER either raises a hard
    ValueError (sklearn-native estimators incl. the Deep ANN (MLP) Pipeline's StandardScaler,
    and the current XGBoost sklearn wrapper) or -- worse -- silently scores the wrong column
    against the wrong input slot with no error at all (observed with the installed LightGBM
    sklearn wrapper, which does not validate feature name order at predict time). This is
    the actual root cause of the previously-reported wildly-out-of-range
    P_ANN_Physics_kg predictions (thousands of kg for specimens with true loads ~10-30 kg):
    the MLP's StandardScaler received columns in the wrong order, so e.g. a length_L value
    of ~750 could be normalized and fed into the input slot the network expects a
    cos(2*theta) value (range [-1,1]) to occupy, catastrophically distorting every
    downstream activation. Reindexing to each model's own recorded order fixes this
    regardless of whatever order build_features() currently produces.
    """
    names = getattr(model, 'feature_names_in_', None)
    if names is not None:
        return X.reindex(columns=list(names))
    return X


plt.rcParams.update({
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif', 'Times'],
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 13,
    'figure.titlesize': 14,
    'figure.dpi': 300,
    'mathtext.fontset': 'stix'
})

def run_experimental_benchmark():
    print("="*90)
    print("   BLIND EXPERIMENTAL BENCHMARK ON REAL LABORATORY TEST SPECIMENS (10 BEAMS)")
    print("="*90)
    
    # Load experimental data
    df_exp = pd.read_csv('data/experimental_benchmark.csv')
    
    # Prepare features
    # Add material_code, slenderness, and individual angles
    df_exp['material_code'] = (df_exp['mat'] == 'CFRP').astype(int)
    df_exp['aspect_L_h'] = df_exp['L'] / df_exp['h']
    df_exp['slenderness_h_t'] = df_exp['h'] / df_exp['t']
    df_exp['slenderness_L_t'] = df_exp['L'] / df_exp['t']
    df_exp['length_L'] = df_exp['L']
    df_exp['height_h'] = df_exp['h']
    df_exp['thickness_t'] = df_exp['t']
    df_exp['Pcr_kg'] = df_exp['P_ana'] # placeholder for target
    
    # Extract layup angles
    import ast
    layups = [ast.literal_eval(s) if isinstance(s, str) else s for s in df_exp['layup']]
    for k in range(1, 5):
        df_exp[f'theta{k}'] = [ly[k-1] for ly in layups]
        
    # BUGFIX (was: np.where(mat=='GFRP', 1.016/(t/4.0), 0.167/(t/4.0))):
    # That ad hoc formula produced physically nonsensical fiber volume fractions for the
    # GFRP specimens (Vf ~ 0.85-1.01, vs the GFRP training distribution of ~0.28-0.35 used
    # in src/generate_10k_data.py), while coincidentally landing in-range for CFRP. This
    # out-of-distribution Vf feature value was the root cause of the Deep ANN (MLP) physics
    # model emitting wildly wrong predictions (thousands of kg) for every GFRP specimen: the
    # model's StandardScaler + MLPRegressor pipeline extrapolates very poorly for inputs far
    # outside the training range, whereas the tree-based models (XGB/RF/LGBM) were largely
    # unaffected because tree splits clip to the training range instead of extrapolating.
    #
    # Fix: derive Vf physically from the already-known lamina modulus E1 via the same
    # rule-of-mixtures relation used to BUILD E1 in src/clt_engine.compute_micromechanics
    # (E1 = Ef*Vf + Em*(1-Vf)  =>  Vf = (E1 - Em) / (Ef - Em)), using the same Ef/Em
    # constants and the same np.clip(..., 0.15, 0.45) bound as generate_10k_data.py /
    # clt_engine.py. This reproduces the old (coincidentally correct) CFRP values almost
    # exactly and fixes the GFRP values to fall back within the trained 0.28-0.35 range.
    _Ef_by_material = {'GFRP': 79970.0, 'CFRP': 234400.0}
    _Em = 2620.0
    _Ef_arr = df_exp['mat'].map(_Ef_by_material).values
    df_exp['Vf'] = np.clip((df_exp['E1'].values - _Em) / (_Ef_arr - _Em), 0.15, 0.45)
    
    # Generate feature sets
    X_pure, _ = build_features(df_exp, mode='pure')
    X_phys, _ = build_features(df_exp, mode='physics')
    
    # Load key trained models
    model_files = {
        'MLP_Pure': ('models/pure_Deep_ANN_MLP.pkl', X_pure),
        'RF_Pure': ('models/pure_Random_Forest.pkl', X_pure),
        'XGB_Pure': ('models/pure_XGBoost.pkl', X_pure),
        'LGBM_Pure': ('models/pure_LightGBM.pkl', X_pure),
        'MLP_Phys': ('models/physics_Deep_ANN_MLP.pkl', X_phys),
        'RF_Phys': ('models/physics_Random_Forest.pkl', X_phys),
        'XGB_Phys': ('models/physics_XGBoost.pkl', X_phys),
        'LGBM_Phys': ('models/physics_LightGBM.pkl', X_phys),
    }
    
    predictions = {}
    for name, (path, X_feat) in model_files.items():
        if os.path.exists(path):
            with open(path, 'rb') as f:
                mod = pickle.load(f)
            X_aligned = _align_to_model(X_feat, mod)
            predictions[name] = mod.predict(X_aligned)
        else:
            print(f"[WARN] Model {path} not found.")
            
    df_out = pd.DataFrame({
        'Specimen': df_exp['id'],
        'Material': df_exp['mat'],
        'Layup': df_exp['layup'],
        'Length_mm': df_exp['L'],
        'Height_mm': df_exp['h'],
        'Thickness_mm': df_exp['t'],
        'P_Southwell_kg': df_exp['P_south'],
        'P_Analytical_kg': df_exp['P_ana'],
        'P_FEA_Eigen_kg': df_exp['P_eigen'],
        'P_XGB_Pure_kg': predictions.get('XGB_Pure', np.zeros(len(df_exp))),
        'P_XGB_Physics_kg': predictions.get('XGB_Phys', np.zeros(len(df_exp))),
        'P_ANN_Physics_kg': predictions.get('MLP_Phys', np.zeros(len(df_exp))),
        'P_RF_Physics_kg': predictions.get('RF_Phys', np.zeros(len(df_exp))),
        'P_LGBM_Physics_kg': predictions.get('LGBM_Phys', np.zeros(len(df_exp)))
    })
    
    # Calculate % difference relative to Southwell and Analytical
    df_out['Diff_XGB_Phys_vs_Southwell_%'] = np.abs(df_out['P_XGB_Physics_kg'] - df_out['P_Southwell_kg']) / df_out['P_Southwell_kg'] * 100.0
    df_out['Diff_XGB_Phys_vs_Analytical_%'] = np.abs(df_out['P_XGB_Physics_kg'] - df_out['P_Analytical_kg']) / df_out['P_Analytical_kg'] * 100.0
    
    out_csv = 'data/experimental_ml_benchmark.csv'
    df_out.to_csv(out_csv, index=False)
    print(f"\n[SUCCESS] Benchmark saved to {out_csv}")
    
    print("\n" + "="*110)
    print(f"{'Specimen':<8} | {'Mat':<5} | {'Layup':<16} | {'Southwell':<10} | {'Analytical':<10} | {'FEA (Eigen)':<10} | {'ML (Physics XGB)':<16} | {'Diff vs Southwell'}")
    print("="*110)
    for _, r in df_out.iterrows():
        print(f"{r['Specimen']:<8} | {r['Material']:<5} | {str(r['Layup']):<16} | {r['P_Southwell_kg']:<10.2f} | {r['P_Analytical_kg']:<10.2f} | {r['P_FEA_Eigen_kg']:<10.2f} | {r['P_XGB_Physics_kg']:<16.2f} | {r['Diff_XGB_Phys_vs_Southwell_%']:5.2f}%")
    print("="*110)
    
    # -------------------------------------------------------------
    # Plot Publication-Quality Benchmark Comparison Figures
    # -------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, figsize=(16, 6), sharey=False)
    
    # GFRP Beams
    df_gfrp = df_out[df_out['Material'] == 'GFRP']
    x_idx = np.arange(len(df_gfrp))
    width = 0.18
    
    axes[0].bar(x_idx - 1.5*width, df_gfrp['P_Southwell_kg'], width, label='Southwell Method', color='#e74c3c', edgecolor='black')
    axes[0].bar(x_idx - 0.5*width, df_gfrp['P_Analytical_kg'], width, label='Analytical (CLT)', color='#2980b9', edgecolor='black')
    axes[0].bar(x_idx + 0.5*width, df_gfrp['P_FEA_Eigen_kg'], width, label='FEA (Abaqus Eigen)', color='#f39c12', edgecolor='black')
    axes[0].bar(x_idx + 1.5*width, df_gfrp['P_XGB_Physics_kg'], width, label='ML Prediction (Physics-XGB)', color='#27ae60', edgecolor='black')
    
    axes[0].set_xticks(x_idx)
    axes[0].set_xticklabels(df_gfrp['Specimen'] + '\n' + df_gfrp['Layup'], fontsize=9)
    axes[0].set_ylabel('Critical Buckling Load $P_{cr}$ (kg)', weight='bold')
    axes[0].set_title('(a) GFRP Test Beams Benchmark', weight='bold', pad=12)
    axes[0].grid(axis='y', linestyle='--', alpha=0.6)
    axes[0].legend(frameon=True, fontsize=9.5)
    
    # CFRP Beams
    df_cfrp = df_out[df_out['Material'] == 'CFRP']
    x_idx2 = np.arange(len(df_cfrp))
    
    axes[1].bar(x_idx2 - 1.5*width, df_cfrp['P_Southwell_kg'], width, label='Southwell Method', color='#e74c3c', edgecolor='black')
    axes[1].bar(x_idx2 - 0.5*width, df_cfrp['P_Analytical_kg'], width, label='Analytical (CLT)', color='#2980b9', edgecolor='black')
    axes[1].bar(x_idx2 + 0.5*width, df_cfrp['P_FEA_Eigen_kg'], width, label='FEA (Abaqus Eigen)', color='#f39c12', edgecolor='black')
    axes[1].bar(x_idx2 + 1.5*width, df_cfrp['P_XGB_Physics_kg'], width, label='ML Prediction (Physics-XGB)', color='#27ae60', edgecolor='black')
    
    axes[1].set_xticks(x_idx2)
    axes[1].set_xticklabels(df_cfrp['Specimen'] + '\n' + df_cfrp['Layup'], fontsize=9)
    axes[1].set_ylabel('Critical Buckling Load $P_{cr}$ (kg)', weight='bold')
    axes[1].set_title('(b) CFRP Test Beams Benchmark', weight='bold', pad=12)
    axes[1].grid(axis='y', linestyle='--', alpha=0.6)
    axes[1].legend(frameon=True, fontsize=9.5)
    
    plt.tight_layout()
    fig_path = 'figures/fig2_experimental_benchmark_comparison.png'
    plt.savefig(fig_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[SUCCESS] Figure saved: {fig_path}")
    return df_out

if __name__ == '__main__':
    run_experimental_benchmark()
