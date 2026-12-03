"""
LSTM-TOPSIS Predictive Maintenance Scheduling Framework
=========================================================
Reference implementation of:
  "A Deep Learning and TOPSIS Framework for Predictive Maintenance
   Scheduling in Smart Manufacturing: An Industry 4.0 Approach"
  Fahim, M. M. U., & Lopes, A. J. — University of Texas at El Paso.

Pipeline (Figure 1 of the paper):
  raw multivariate sensor streams
    -> standardised preprocessing (Section 3.2)
    -> stacked LSTM RUL prognosis (Section 3.3, Eqs. 3-7)
    -> sigmoid failure probability (Eq. 8)
    -> TOPSIS multi-criteria prioritisation (Section 3.4.2, Eqs. 9-13)
    -> four-tier ranked maintenance schedule (Table 10 directives)
    -> assumption-free scheduling evaluation (Section 3.4.4, Eq. 15)

All hyperparameters default to the unified training configuration of
Table 3. Nothing here introduces behaviour beyond the published method.
"""

from __future__ import annotations
import numpy as np
import pandas as pd

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dropout, Dense
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.optimizers import Adam

from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import average_precision_score
from scipy.stats import spearmanr, pearsonr, mannwhitneyu


# ─────────────────────────────────────────────────────────────────────────────
# Section 3.2 — Standardised preprocessing
# ─────────────────────────────────────────────────────────────────────────────
class Preprocessor:
    """Five-step pipeline: imputation, constant-variance removal,
    (domain features supplied by caller), min-max scaling, windowing."""

    def __init__(self, window: int = 30, stride: int = 1,
                 var_threshold: float = 1e-3, missing_cap: float = 0.05):
        self.window = window
        self.stride = stride
        self.var_threshold = var_threshold
        self.missing_cap = missing_cap
        self.scaler = MinMaxScaler()
        self.keep_mask: np.ndarray | None = None

    def fit(self, X_train: np.ndarray) -> "Preprocessor":
        """Fit variance filter and scaler on the TRAINING partition only
        (prevents any test-partition leakage)."""
        stds = np.nanstd(X_train, axis=0)
        self.keep_mask = stds > self.var_threshold
        self.scaler.fit(np.nan_to_num(X_train[:, self.keep_mask]))
        return self

    def transform(self, X: np.ndarray) -> np.ndarray:
        X = X[:, self.keep_mask]
        # median imputation for residual missing values (<=5% per feature)
        if np.isnan(X).any():
            med = np.nanmedian(X, axis=0)
            idx = np.where(np.isnan(X))
            X = X.copy()
            X[idx] = np.take(med, idx[1])
        return self.scaler.transform(X)

    def windows(self, X: np.ndarray, y: np.ndarray | None = None):
        """Sliding-window sequence construction: (N, window, F);
        each window is labelled by the RUL of its final time step."""
        W, L = [], []
        for s in range(0, len(X) - self.window + 1, self.stride):
            W.append(X[s:s + self.window])
            if y is not None:
                L.append(y[s + self.window - 1])
        W = np.asarray(W, dtype=np.float32)
        return (W, np.asarray(L, dtype=np.float32)) if y is not None else W


# ─────────────────────────────────────────────────────────────────────────────
# Section 3.3 — Stacked LSTM prognosis (Table 3 unified configuration)
# ─────────────────────────────────────────────────────────────────────────────
def build_lstm(input_shape: tuple[int, int]) -> tf.keras.Model:
    """LSTM(128) -> Dropout(0.20) -> LSTM(64) -> Dropout(0.20)
       -> Dense(32, ReLU, L2 1e-4) -> Dense(1, linear).
       124,737 parameters for F = 14 input features."""
    model = Sequential([
        LSTM(128, input_shape=input_shape, return_sequences=True),
        Dropout(0.20),
        LSTM(64),
        Dropout(0.20),
        Dense(32, activation="relu",
              kernel_regularizer=tf.keras.regularizers.l2(1e-4)),
        Dense(1, activation="linear"),
    ])
    model.compile(optimizer=Adam(1e-3),
                  loss=tf.keras.losses.Huber(delta=1.0),   # Eq. (7)
                  metrics=["mae"])
    return model


UNIFIED_CALLBACKS = lambda: [
    EarlyStopping(patience=15, restore_best_weights=True, monitor="val_loss"),
    ReduceLROnPlateau(factor=0.5, patience=10, monitor="val_loss"),
]

SEEDS = (42, 7, 123, 2024, 99)                              # Table 3


def set_seed(seed: int) -> None:
    np.random.seed(seed)
    tf.random.set_seed(seed)


# ─────────────────────────────────────────────────────────────────────────────
# Eq. (8) — sigmoid failure probability with data-driven calibration
# ─────────────────────────────────────────────────────────────────────────────
def calibrate_beta(train_rul_labels: np.ndarray, rul_max: float = 125.0) -> float:
    """beta = 25th percentile of pre-failure training RUL values
    (0 < RUL < RUL_max)."""
    pre = train_rul_labels[(train_rul_labels > 0) & (train_rul_labels < rul_max)]
    return float(np.percentile(pre, 25))


def failure_probability(rul_pred: np.ndarray, beta: float) -> np.ndarray:
    alpha = np.log(19.0) / beta                              # P_f = 0.5 at beta
    return 1.0 / (1.0 + np.exp(alpha * (rul_pred - beta)))


# ─────────────────────────────────────────────────────────────────────────────
# Section 3.4.2 — TOPSIS computation (Eqs. 9-13)
# ─────────────────────────────────────────────────────────────────────────────
WEIGHTS = np.array([0.30, 0.25, 0.20, 0.15, 0.10])           # Table 4 (Delphi/AHP)
COST_CRITERIA = (0, 3)        # C1 Predicted RUL, C4 Maintenance cost
TIER_THRESHOLDS = {"Critical": 0.65, "High": 0.50, "Medium": 0.35}


def topsis_closeness(decision_matrix: np.ndarray,
                     weights: np.ndarray = WEIGHTS,
                     cost_idx: tuple[int, ...] = COST_CRITERIA) -> np.ndarray:
    X = np.asarray(decision_matrix, dtype=float)
    R = X / np.sqrt((X ** 2).sum(axis=0))                    # Eq. (9)
    V = R * weights                                          # Eq. (10)
    v_pos, v_neg = V.max(axis=0).copy(), V.min(axis=0).copy()
    for j in cost_idx:                                       # cost criteria flip
        v_pos[j], v_neg[j] = V[:, j].min(), V[:, j].max()
    d_pos = np.sqrt(((V - v_pos) ** 2).sum(axis=1))          # Eq. (11)
    d_neg = np.sqrt(((V - v_neg) ** 2).sum(axis=1))          # Eq. (12)
    return d_neg / (d_pos + d_neg)                           # Eq. (13)


def assign_tiers(cc: np.ndarray) -> np.ndarray:
    return np.where(cc >= TIER_THRESHOLDS["Critical"], "Critical",
           np.where(cc >= TIER_THRESHOLDS["High"],     "High",
           np.where(cc >= TIER_THRESHOLDS["Medium"],   "Medium", "Low")))


ACTIONS = {  # Table 10 scheduling directives
    "Critical": ("Immediate work order — descending CC rank", "Current window"),
    "High":     ("Scheduled next cycle — parts pre-positioned", "Next window"),
    "Medium":   ("Monitoring watch list — increased inspection", "Ongoing"),
    "Low":      ("Standard condition monitoring", "Routine"),
}


def generate_schedule(asset_ids, rul_pred, p_f,
                      criticality=None, cost=None, downtime=None,
                      rng_seed: int = 42) -> pd.DataFrame:
    """End-to-end scheduling stage: decision matrix -> CC -> tiers -> ranked
    schedule. C3-C5 default to the documented operational distributions of
    Table 4 when facility values are not supplied."""
    n = len(asset_ids)
    rng = np.random.default_rng(rng_seed)
    C3 = criticality if criticality is not None else rng.beta(5, 1, n)
    C4 = cost        if cost        is not None else rng.uniform(0.1, 0.9, n)
    C5 = downtime    if downtime    is not None else rng.beta(2, 5, n)

    cc = topsis_closeness(np.column_stack([rul_pred, p_f, C3, C4, C5]))
    tiers = assign_tiers(cc)
    order = np.argsort(cc)[::-1]

    return pd.DataFrame({
        "Position": np.arange(1, n + 1),
        "Asset": np.asarray(asset_ids)[order],
        "CC": np.round(cc[order], 4),
        "Pred_RUL": np.round(np.asarray(rul_pred)[order], 2),
        "Fail_Prob": np.round(np.asarray(p_f)[order], 4),
        "Tier": tiers[order],
        "Action": [ACTIONS[t][0] for t in tiers[order]],
        "Window": [ACTIONS[t][1] for t in tiers[order]],
    })


# ─────────────────────────────────────────────────────────────────────────────
# Section 3.4.4 — assumption-free scheduling evaluation (incl. Eq. 15 SER)
# ─────────────────────────────────────────────────────────────────────────────
def evaluate_schedule(cc: np.ndarray, true_rul: np.ndarray,
                      fp_threshold: float = 30.0) -> dict:
    fp = (true_rul <= fp_threshold).astype(int)              # failure-proximate
    crit, ch = cc >= 0.65, cc >= 0.50
    out = {}
    out["AUPRC"] = average_precision_score(fp, cc)
    out["precision_critical"] = fp[crit].mean() if crit.any() else float("nan")
    out["recall_critical"] = fp[crit].sum() / max(fp.sum(), 1)
    out["precision_crit_high"] = fp[ch].mean() if ch.any() else float("nan")
    out["recall_crit_high"] = fp[ch].sum() / max(fp.sum(), 1)
    p, r = out["precision_crit_high"], out["recall_crit_high"]
    out["F1_crit_high"] = 2 * p * r / (p + r) if (p + r) else 0.0
    out["SER"] = ((fp[crit].sum() / max(fp.sum(), 1)) /
                  (crit.sum() / len(cc))) if crit.any() else 0.0   # Eq. (15)
    out["spearman_rho"], out["spearman_p"] = spearmanr(cc, true_rul)
    out["pearson_r"], out["pearson_p"] = pearsonr(cc, true_rul)
    lo, hi = true_rul[cc >= 0.65], true_rul[cc < 0.35]
    if len(lo) and len(hi):
        out["mannwhitney_p"] = mannwhitneyu(lo, hi).pvalue
    return out


# ─────────────────────────────────────────────────────────────────────────────
# Smoke test on synthetic degradation data (verifies the pipeline executes)
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    set_seed(42)
    F, RUL_MAX = 14, 125.0

    def synth_engine(life, rng):
        t = np.arange(life)
        deg = (t / life)[:, None] ** rng.uniform(1.2, 2.5, F)
        return deg + rng.normal(0, 0.05, (life, F)), np.minimum(life - 1 - t, RUL_MAX)

    rng = np.random.default_rng(0)
    Xtr = [synth_engine(rng.integers(150, 300), rng) for _ in range(20)]
    prep = Preprocessor().fit(np.vstack([x for x, _ in Xtr]))
    Ws, Ls = zip(*[prep.windows(prep.transform(x), y) for x, y in Xtr])
    Xw, yw = np.vstack(Ws), np.concatenate(Ls)

    model = build_lstm((30, int(prep.keep_mask.sum())))
    model.fit(Xw, yw, validation_split=0.2, epochs=3, batch_size=64,
              callbacks=UNIFIED_CALLBACKS(), verbose=0)      # 3 epochs: smoke only

    # per-engine prediction at truncation
    ids, preds, truths = [], [], []
    for k in range(30):
        x, y = synth_engine(rng.integers(150, 300), rng)
        cut = rng.integers(60, len(x) - 1)
        w = prep.windows(prep.transform(x[:cut]))[-1:]
        ids.append(f"E-{k+1:03d}")
        preds.append(float(model.predict(w, verbose=0)[0, 0]))
        truths.append(float(y[cut - 1]))

    beta = calibrate_beta(yw, RUL_MAX)
    pf = failure_probability(np.array(preds), beta)
    sched = generate_schedule(ids, preds, pf)
    print(sched.head(8).to_string(index=False))
    print({k: round(v, 3) for k, v in
           evaluate_schedule(sched["CC"].values[np.argsort(sched["Position"])],
                             np.array(truths)[  # realign to CC order
                                 [ids.index(a) for a in sched["Asset"]]]).items()
           if isinstance(v, float)})
    print("\nPipeline smoke test complete — framework executes end-to-end.")
