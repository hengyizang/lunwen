"""
Verification script for all 10 experimental composite beams.
Compares Analytical formulas against the published values in Table 7.
"""
import numpy as np
import pandas as pd
from clt_engine import compute_clt_matrices

specimens = [
    {'id': 'GFRP 1', 'mat': 'GFRP', 'layup': [15, 0, -15, 30], 'L': 752.0, 'h': 50.300, 't': 4.208, 'E1': 28280.79, 'E2': 4981.93, 'nu12': 0.320, 'G12': 1827.26, 'P_ana': 13.98, 'P_south': 13.75, 'P_eigen': 13.15},
    {'id': 'GFRP 2', 'mat': 'GFRP', 'layup': [30, 30, 30, 30], 'L': 752.0, 'h': 51.246, 't': 4.010, 'E1': 29547.83, 'E2': 5154.96, 'nu12': 0.318, 'G12': 1891.30, 'P_ana': 10.98, 'P_south': 8.85, 'P_eigen': 10.04},
    {'id': 'GFRP 3', 'mat': 'GFRP', 'layup': [30, -30, 45, -45], 'L': 500.0, 'h': 52.426, 't': 4.524, 'E1': 27603.94, 'E2': 4892.60, 'nu12': 0.321, 'G12': 1794.22, 'P_ana': 37.31, 'P_south': 39.46, 'P_eigen': 35.59},
    {'id': 'GFRP 4', 'mat': 'GFRP', 'layup': [0, 30, -30, 0], 'L': 500.0, 'h': 50.350, 't': 4.148, 'E1': 28651.97, 'E2': 5031.81, 'nu12': 0.319, 'G12': 1845.72, 'P_ana': 32.01, 'P_south': 30.00, 'P_eigen': 31.28},
    {'id': 'GFRP 5', 'mat': 'GFRP', 'layup': [30, -30, -30, 30], 'L': 600.0, 'h': 48.960, 't': 4.786, 'E1': 25181.76, 'E2': 4589.46, 'nu12': 0.326, 'G12': 1682.13, 'P_ana': 29.40, 'P_south': 22.93, 'P_eigen': 27.16},
    {'id': 'CFRP 1', 'mat': 'CFRP', 'layup': [15, 0, -15, 30], 'L': 565.0, 'h': 51.746, 't': 2.758, 'E1': 58758.15, 'E2': 4246.27, 'nu12': 0.312, 'G12': 1552.28, 'P_ana': 9.82, 'P_south': 9.11, 'P_eigen': 9.16},
    {'id': 'CFRP 2', 'mat': 'CFRP', 'layup': [15, 30, -45, 15], 'L': 547.0, 'h': 51.586, 't': 2.938, 'E1': 55318.79, 'E2': 4118.15, 'nu12': 0.324, 'G12': 1505.27, 'P_ana': 12.50, 'P_south': 9.86, 'P_eigen': 11.60},
    {'id': 'CFRP 3', 'mat': 'CFRP', 'layup': [15, 0, -15, 30], 'L': 846.0, 'h': 52.733, 't': 2.216, 'E1': 72488.70, 'E2': 4810.30, 'nu12': 0.309, 'G12': 1579.29, 'P_ana': 2.75, 'P_south': 2.18, 'P_eigen': 2.56},
    {'id': 'CFRP 4', 'mat': 'CFRP', 'layup': [30, 30, 30, 30], 'L': 920.0, 'h': 54.800, 't': 2.200, 'E1': 72996.83, 'E2': 4832.95, 'nu12': 0.309, 'G12': 1767.61, 'P_ana': 1.64, 'P_south': 1.31, 'P_eigen': 1.45},
    {'id': 'CFRP 5', 'mat': 'CFRP', 'layup': [0, 30, -30, 0], 'L': 540.0, 'h': 52.150, 't': 2.542, 'E1': 63528.36, 'E2': 4432.26, 'nu12': 0.317, 'G12': 1620.53, 'P_ana': 10.20, 'P_south': 8.90, 'P_eigen': 10.10}
]

print("="*90)
print(f"{'Specimen':<8} | {'Mat':<5} | {'Layup':<16} | {'Paper (kg)':<10} | {'Calculated':<10} | {'Diff':<8} | {'% Error':<8}")
print("="*90)

records = []
for s in specimens:
    A, B, D = compute_clt_matrices(s['layup'], s['t'], s['E1'], s['E2'], s['nu12'], s['G12'])

    # In Ahmadi & Rasheed (2018):
    # Full compliance [a b; c d] = inv([A B; B D])
    # 2x2 reduction for thin-walled web beam weak-axis bending and twist:
    # d11 = d[0,0], d66 = d[2,2], d16 = d[0,2]
    # D_Y = 1 / d11, D_T = 4 / d66, D_YT = 2 * d16 / (d11 * d66 - d16^2) or standard 2x2 inverse

    ABD = np.block([[A, B], [B, D]])
    abd = np.linalg.inv(ABD)
    d = abd[3:, 3:]

    # 2x2 compliance matrix for (kappa_x, kappa_xy) or (M_y, T):
    # Weak-axis curvature kappa_1 and twist rate kappa_6:
    d_sub = np.array([
        [d[0, 0], d[0, 2]],
        [d[2, 0], d[2, 2]]
    ])
    D_sub = np.linalg.inv(d_sub)

    DY = D_sub[0, 0]
    DT = 4.0 * D_sub[1, 1]
    DYT = 2.0 * D_sub[0, 1]

    radicand = DY * DT - DYT**2
    if radicand > 0:
        P_N = (16.94 * s['h'] / (s['L']**2)) * np.sqrt(radicand)
        P_kg = P_N / 9.81
    else:
        P_kg = 0.0

    diff = P_kg - s['P_ana']
    pct = abs(diff) / s['P_ana'] * 100.0

    print(f"{s['id']:<8} | {s['mat']:<5} | {str(s['layup']):<16} | {s['P_ana']:<10.2f} | {P_kg:<10.2f} | {diff:<+8.2f} | {pct:<8.2f}%")

    rec = s.copy()
    rec.update({
        'P_calc_ana': P_kg,
        'DY': DY,
        'DT': DT,
        'DYT': DYT
    })
    records.append(rec)

df_exp = pd.DataFrame(records)
df_exp.to_csv('data/experimental_benchmark.csv', index=False)
print("="*90)
print(f"[SUCCESS] Saved data/experimental_benchmark.csv with {len(df_exp)} specimens.")
