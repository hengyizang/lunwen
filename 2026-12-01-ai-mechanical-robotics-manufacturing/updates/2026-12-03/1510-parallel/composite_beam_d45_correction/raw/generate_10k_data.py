"""
Parametric Dataset Generator for Lateral Torsional Buckling of Composite Beams
Structured 6 Canonical Composite Families (Option B Architecture - 10,000 samples):
- Case 1: Unidirectional Axial [0 / 0 / 0 / 0] (1,000 samples)
- Case 2: Standard Cross-Ply [0 / 90 / 90 / 0] (1,000 samples)
- Case 3: Single Off-Axis [30 / 30 / 30 / 30] (1,000 samples)
- Case 4: Balanced Angle-Ply [+45 / -45 / +45 / -45] (1,000 samples)
- Case 5: Symmetric Angle-Ply Core [0 / 30 / -30 / 0] (1,000 samples)
- Case 6: Combinatorial mixed permutations from {0°, ±15°, ±30°, ±45°, 90°} (5,000 samples)

Calibrated strictly to Table 1 to Table 5 from Mohammad Bani Hani et al.
"""
import numpy as np
import pandas as pd
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from clt_engine import compute_clt_matrices, compute_micromechanics

def generate_10k_dataset(n_samples=10000, seed=42):
    print(f"[INFO] Generating {n_samples} composite beam samples using 6 Canonical Stacking Families (Option B)...")
    np.random.seed(seed)

    # 6 Canonical Stacking Regimes Allocation
    regimes = [
        ('Case_1_Unidirectional_0', [0.0, 0.0, 0.0, 0.0], 1000),
        ('Case_2_Cross_Ply_0_90', [0.0, 90.0, 90.0, 0.0], 1000),
        ('Case_3_Single_OffAxis_30', [30.0, 30.0, 30.0, 30.0], 1000),
        ('Case_4_Balanced_AnglePly_45', [45.0, -45.0, 45.0, -45.0], 1000),
        ('Case_5_Symmetric_Core_0_30', [0.0, 30.0, -30.0, 0.0], 1000),
        ('Case_6_Combinatorial_Mix', 'mix', 5000)
    ]

    records = []
    discrete_angles = [0.0, 15.0, -15.0, 30.0, -30.0, 45.0, -45.0, 60.0, -60.0, 90.0]
    sample_global_idx = 1

    for reg_name, reg_angles, count in regimes:
        half_count = count // 2
        for mat_type, n_mat in [('GFRP', half_count), ('CFRP', half_count)]:
            for _ in range(n_mat):
                # 1. Determine Angles
                if reg_angles != 'mix':
                    layup = [float(a) for a in reg_angles]
                else:
                    sub_mode = np.random.choice(['discrete_mix', 'symmetric_mix', 'balanced_mix', 'general_random'])
                    if sub_mode == 'discrete_mix':
                        layup = [float(np.random.choice(discrete_angles)) for _ in range(4)]
                    elif sub_mode == 'symmetric_mix':
                        a1 = float(np.random.choice(discrete_angles))
                        a2 = float(np.random.choice(discrete_angles))
                        layup = [a1, a2, a2, a1] if np.random.rand() > 0.5 else [a1, a2, -a2, a1]
                    elif sub_mode == 'balanced_mix':
                        a1 = float(np.random.choice(discrete_angles))
                        a2 = float(np.random.choice(discrete_angles))
                        layup = [a1, -a1, a2, -a2]
                    else:
                        layup = [round(float(np.random.uniform(-90.0, 90.0)), 1) for _ in range(4)]

                # 2. Sample Geometry & Micromechanics
                if mat_type == 'GFRP':
                    L = round(float(np.random.uniform(450.0, 950.0)), 1)
                    h = round(float(np.random.uniform(46.0, 58.0)), 2)
                    t = round(float(np.random.uniform(3.8, 5.0)), 3)
                    Vf = float(np.random.uniform(0.28, 0.35))
                    props = compute_micromechanics(fiber_type="GFRP", Vf=Vf,
                                                   Ef=79970.0, Em=2620.0, vf=0.22, vm=0.37)
                    mat_code = 0
                else:
                    L = round(float(np.random.uniform(450.0, 1000.0)), 1)
                    h = round(float(np.random.uniform(48.0, 58.0)), 2)
                    t = round(float(np.random.uniform(2.0, 3.1)), 3)
                    Vf = float(np.random.uniform(0.22, 0.32))
                    props = compute_micromechanics(fiber_type="CFRP", Vf=Vf,
                                                   Ef=234400.0, Em=2620.0, vf=0.17, vm=0.37)
                    mat_code = 1

                # 3. CLT Homogenization
                A, B, D = compute_clt_matrices(layup, t, props['E1'], props['E2'], props['nu12'], props['G12'])
                ABD = np.block([[A, B], [B, D]])
                abd = np.linalg.inv(ABD)
                d = abd[3:, 3:]

                d_sub = np.array([[d[0, 0], d[0, 2]], [d[2, 0], d[2, 2]]])
                D_sub = np.linalg.inv(d_sub)

                DY = D_sub[0, 0]
                DT = 4.0 * D_sub[1, 1]
                DYT = 2.0 * D_sub[0, 1]

                radicand = max(0.0, DY * DT - DYT**2)
                P_N = (16.94 * h / (L**2)) * np.sqrt(radicand)
                P_kg = P_N / 9.81

                records.append({
                    'sample_id': f'SAMPLE_{sample_global_idx:05d}',
                    'regime': reg_name,
                    'material': mat_type,
                    'material_code': mat_code,
                    'theta1': layup[0], 'theta2': layup[1], 'theta3': layup[2], 'theta4': layup[3],
                    'length_L': L, 'height_h': h, 'thickness_t': t,
                    'aspect_L_h': L / h, 'slenderness_h_t': h / t, 'slenderness_L_t': L / t,
                    'E1': props['E1'], 'E2': props['E2'], 'nu12': props['nu12'], 'G12': props['G12'],
                    'Vf': props['Vf'],
                    'DY': DY, 'DT': DT, 'DYT': DYT,
                    'Pcr_N': P_N, 'Pcr_kg': P_kg
                })
                sample_global_idx += 1

    df = pd.DataFrame(records)
    df = df.sample(frac=1.0, random_state=seed).reset_index(drop=True)

    os.makedirs('data', exist_ok=True)
    out_csv1 = 'data/dataset_10000_LTB.csv'
    out_csv2 = 'data/composite_buckling_dataset.csv'
    df.to_csv(out_csv1, index=False)
    df.to_csv(out_csv2, index=False)

    print(f"[SUCCESS] Dataset successfully generated: {out_csv1}")
    print(f"[INFO] Dataset shape: {df.shape}")
    print(f"[INFO] Breakdown by Canonical Family:\n{df['regime'].value_counts()}")
    return df

if __name__ == '__main__':
    generate_10k_dataset(10000)
