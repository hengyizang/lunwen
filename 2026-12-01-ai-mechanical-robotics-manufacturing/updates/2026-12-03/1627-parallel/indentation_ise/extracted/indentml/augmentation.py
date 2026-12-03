"""
Augmentation of the original training rows (physical units), before the
scaler is fitted on the original rows. One method for all models:

    noise copy   Gaussian smoothed bootstrap within each material x load group,
                 in log space: log x = mu + (r + h eps) / sqrt(1 + h^2),
                 eps ~ N(0, within-group covariance of log x)
    drift copy   one area-function error delta_A ~ N(0, drift_scale) for all rows
    MixUp copy   (1 - lam) x_i + lam x_j, lam ~ U(0.1, mixup_alpha)

Conditions: C0 none; C1 noise + drift; C2 + MixUp within material; C3 + MixUp unrestricted.
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

CONDITIONS = {
    "C0": {"add_noise_drift": False, "mixup_pairing": None},
    "C1": {"add_noise_drift": True, "mixup_pairing": None},
    "C2": {"add_noise_drift": True, "mixup_pairing": "within_class"},
    "C3": {"add_noise_drift": True, "mixup_pairing": "unrestricted"},
}

# Exponent of (1 + delta_A) for the area-dependent columns
AREA_DRIFT_EXPONENTS = {"Ac_um2": 1.0, "H_GPa": -1.0, "Er_GPa": -0.5, "H_GPa_Er_GPa": -0.5}


def augment_rows(X0, y0, columns, seed, classes, loads, add_noise_drift, mixup_pairing,
                 noise_bandwidth_h, drift_scale, mixup_alpha):
    """
    Returns (X_aug, y_aug, row_type, parent, rng): original rows first, then the
    noise, drift and MixUp blocks. Random draws in this order: noise, drift,
    partner permutation, lambda.
    """
    rng = np.random.default_rng(seed)
    X0 = np.asarray(X0, dtype=float)
    y0 = np.asarray(y0, dtype=float).reshape(-1, 1)
    n = len(X0)
    classes = np.asarray(classes).astype(str)
    loads = np.asarray(loads, dtype=float)
    idx = np.arange(n)
    X_parts, y_parts, types, parents = [X0], [y0], ["original"] * n, [idx]

    if add_noise_drift:
        log_x = np.log(X0)
        groups = np.array([f"{c}|{l:.1f}" for c, l in zip(classes, loads)], dtype=object)
        log_syn = np.empty_like(log_x)
        h = noise_bandwidth_h
        for g in sorted(set(groups)):
            rows = np.flatnonzero(groups == g)
            mu = log_x[rows].mean(axis=0)
            resid = log_x[rows] - mu
            eps = rng.standard_normal((len(rows), len(rows))) @ resid / np.sqrt(len(rows) - 1)
            log_syn[rows] = mu + (resid + h * eps) / np.sqrt(1.0 + h * h)
        X_parts.append(np.exp(log_syn))

        delta_A = float(rng.normal(0.0, drift_scale))
        X_parts.append(X0 * np.array([(1.0 + delta_A) ** AREA_DRIFT_EXPONENTS.get(c, 0.0) for c in columns]))
        y_parts += [y0.copy(), y0.copy()]
        types += ["noise"] * n + ["drift"] * n
        parents += [idx, idx]

    if mixup_pairing is not None:
        partners = rng.permutation(n)  # always drawn, so lambda is the same for both pairings
        if mixup_pairing == "within_class":
            child = np.random.default_rng(np.random.SeedSequence(seed).spawn(1)[0])
            partners = np.arange(n)
            for cls in pd.unique(classes):
                rows = np.flatnonzero(classes == cls)
                partners[rows] = rows[child.permutation(len(rows))]
        lam = rng.uniform(0.1, mixup_alpha, size=(n, 1))
        X_parts.append((1.0 - lam) * X0 + lam * X0[partners])
        y_parts.append((1.0 - lam) * y0 + lam * y0[partners])
        types += ["mixup"] * n
        parents.append(idx)

    return np.vstack(X_parts), np.vstack(y_parts), np.array(types), np.concatenate(parents), rng


def augment_table(train, features, target, recipe, seed):
    """Conventional models: augmented rows, shuffled with the same generator."""
    X, y, _, _, rng = augment_rows(train[features].to_numpy(dtype=float), train[target].to_numpy(dtype=float),
                                   features, seed, train["Class"], train["Target_Load"], **recipe)
    order = rng.permutation(len(X))
    return pd.DataFrame(X[order], columns=features), pd.Series(y[order, 0], name=target)


def scale(train, X_aug, features):
    """Scaler fitted on the original training rows only."""
    scaler = StandardScaler().fit(train[features])
    return scaler, pd.DataFrame(scaler.transform(X_aug), columns=features)
