"""
Feature Engineering module for Pure Data-Driven and Physics-Informed ML pipelines.
"""
import numpy as np
import pandas as pd

# Canonical raw-column-name -> clean display-label mapping for every figure that shows
# feature names (SHAP bar/beeswarm, etc.). Uses matplotlib mathtext ($...$) so labels
# render identically to the manuscript's own notation (e.g. $D_Y$, $D_{YT}$) and never
# contain a literal underscore. cos2_theta{k}/sin2_theta{k}/cos4_theta{k}/sin4_theta{k}
# are cos(2*theta)/sin(2*theta)/cos(4*theta)/sin(4*theta) per the formulas below, NOT
# cos^2(theta) -- labelled accordingly.
FEATURE_DISPLAY_NAMES = {
    'material_code': r'Material (GF/CF)',
    'theta1': r'$\theta_1$', 'theta2': r'$\theta_2$', 'theta3': r'$\theta_3$', 'theta4': r'$\theta_4$',
    'cos2_theta1': r'$\cos(2\theta_1)$', 'cos2_theta2': r'$\cos(2\theta_2)$',
    'cos2_theta3': r'$\cos(2\theta_3)$', 'cos2_theta4': r'$\cos(2\theta_4)$',
    'sin2_theta1': r'$\sin(2\theta_1)$', 'sin2_theta2': r'$\sin(2\theta_2)$',
    'sin2_theta3': r'$\sin(2\theta_3)$', 'sin2_theta4': r'$\sin(2\theta_4)$',
    'cos4_theta1': r'$\cos(4\theta_1)$', 'cos4_theta2': r'$\cos(4\theta_2)$',
    'cos4_theta3': r'$\cos(4\theta_3)$', 'cos4_theta4': r'$\cos(4\theta_4)$',
    'sin4_theta1': r'$\sin(4\theta_1)$', 'sin4_theta2': r'$\sin(4\theta_2)$',
    'sin4_theta3': r'$\sin(4\theta_3)$', 'sin4_theta4': r'$\sin(4\theta_4)$',
    'length_L': r'$L$', 'height_h': r'$h$', 'thickness_t': r'$t$',
    'aspect_L_h': r'$L / h$', 'slenderness_h_t': r'$h / t$', 'slenderness_L_t': r'$L / t$',
    'E1': r'$E_1$', 'E2': r'$E_2$', 'nu12': r'$\nu_{12}$', 'G12': r'$G_{12}$', 'Vf': r'$V_f$',
    'DY': r'$D_Y$', 'DT': r'$D_T$', 'DYT': r'$D_{YT}$', 'DX': r'$D_X$',
    'coupling_ratio': r'$D_{YT}^2 / (D_Y D_T)$',
}


def clean_label(raw_name):
    """Return the clean mathtext display label for a raw feature column name,
    falling back to the raw name unchanged if it isn't in FEATURE_DISPLAY_NAMES."""
    return FEATURE_DISPLAY_NAMES.get(raw_name, raw_name)


def build_features(df, mode="pure"):
    """
    Builds feature matrix X and target y.

    mode:
      'pure'              - material_code + geometry/ratios + ply angles/harmonics (27 features). [unchanged]
      'physics'           - 'pure' + micromechanics (E1,E2,nu12,G12,Vf) + CLT invariants
                            (DY,DT,DYT,coupling_ratio) (36 features). [unchanged]
      'angles_only'       - ablation variant (a): material_code + ply angles/harmonics ONLY.
                            No geometry (h,L,t,ratios), no micromechanics, no CLT invariants.
      'invariants_no_geom'- ablation variant (b): 'angles_only' + micromechanics + CLT invariants,
                            but WITHOUT height_h/length_L/thickness_t/derived ratios.
                            Isolates whether DY/DT/DYT alone (without direct access to h, L) can
                            still predict Pcr_kg, since Pcr_kg = f(DY, DT, DYT, h, L) by construction
                            (see src/generate_10k_data.py) -- added to address a peer-review
                            data-leakage/circularity concern (Pcr is an exact closed-form function
                            of DY, DT, DYT, h, L, and all five appear as input features in 'physics'
                            mode).
    """
    features_dict = {}

    # Material (always included: categorical descriptor, not implicated in the
    # Pcr = f(DY, DT, DYT, h, L) circularity).
    features_dict['material_code'] = df['material_code'].values

    # Angles and harmonic terms (always included, same reason as above).
    for k in range(1, 5):
        theta = df[f'theta{k}'].values
        rad = np.radians(theta)
        features_dict[f'theta{k}'] = theta
        features_dict[f'cos2_theta{k}'] = np.cos(2.0 * rad)
        features_dict[f'sin2_theta{k}'] = np.sin(2.0 * rad)
        features_dict[f'cos4_theta{k}'] = np.cos(4.0 * rad)
        features_dict[f'sin4_theta{k}'] = np.sin(4.0 * rad)

    include_geometry = mode in ("pure", "physics")
    include_micromech_and_invariants = mode in ("physics", "invariants_no_geom")

    if include_geometry:
        features_dict['length_L'] = df['length_L'].values
        features_dict['height_h'] = df['height_h'].values
        features_dict['thickness_t'] = df['thickness_t'].values
        features_dict['aspect_L_h'] = df['aspect_L_h'].values
        features_dict['slenderness_h_t'] = df['slenderness_h_t'].values
        features_dict['slenderness_L_t'] = df['slenderness_L_t'].values

    if include_micromech_and_invariants:
        # Micromechanics properties
        features_dict['E1'] = df['E1'].values
        features_dict['E2'] = df['E2'].values
        features_dict['nu12'] = df['nu12'].values
        features_dict['G12'] = df['G12'].values
        features_dict['Vf'] = df['Vf'].values

        # CLT-derived beam stiffnesses
        features_dict['DY'] = df['DY'].values
        features_dict['DT'] = df['DT'].values
        features_dict['DYT'] = df['DYT'].values

        # Non-dimensional coupling ratio
        denom = np.sqrt(np.maximum(1e-9, df['DY'].values * df['DT'].values))
        features_dict['coupling_ratio'] = df['DYT'].values / denom

    X = pd.DataFrame(features_dict)
    y = df['Pcr_kg'].values
    return X, y
