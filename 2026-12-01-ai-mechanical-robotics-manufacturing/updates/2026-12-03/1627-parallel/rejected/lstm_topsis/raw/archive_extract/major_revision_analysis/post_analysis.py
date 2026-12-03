"""
Post-training analyses for IJAMT major revision:
  A. Criteria correlation matrix (C1-C5) + C2-redundancy ablation (Comment 3)
  B. Extended sensitivity: beta percentile, RUL failure threshold, tier cutoffs (Comment 2)
  C. Noise/drift robustness experiment (Comment 1)
Requires: rul_predictions.npz (rul_true, rul_pred_mean, rul_pred_std, all_preds, n_params)
          and the trained models are NOT saved (predict only once); for the noise experiment
          we need the model itself, so this script also retrains ONE representative seed
          (seed=42) to use for noise-perturbed re-inference (cheaper than 5 seeds x noise levels).
"""
import os, json
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import warnings; warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
from scipy.stats import spearmanr, pearsonr, beta as beta_dist, uniform as uniform_dist
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers, losses, callbacks

RUL_CAP = 125.0
WINDOW = 30
COLS = ["unit","cycle","os1","os2","os3"] + [f"s{i}" for i in range(1,22)]

def load(path):
    return pd.read_csv(path, sep=r"\s+", header=None, names=COLS)

train = load("train_FD001.txt")
test = load("test_FD001.txt")
rul_true_file = pd.read_csv("RUL_FD001.txt", header=None, names=["RUL"])["RUL"].values

train["max_cycle"] = train.groupby("unit")["cycle"].transform("max")
train["RUL"] = (train["max_cycle"] - train["cycle"]).clip(upper=RUL_CAP)

sensor_cols = [c for c in COLS if c.startswith("s") or c.startswith("os")]
stds = train[sensor_cols].std()
keep_cols = [c for c in sensor_cols if stds[c] > 1e-4]
mins, maxs = train[keep_cols].min(), train[keep_cols].max()
rng = (maxs - mins).replace(0, 1.0)

def scale(df):
    out = df.copy(); out[keep_cols] = (df[keep_cols] - mins) / rng; return out

train_s, test_s = scale(train), scale(test)

def make_windows(df, label_col=None):
    X, y = [], []
    for u, g in df.groupby("unit"):
        g = g.sort_values("cycle"); vals = g[keep_cols].values; n = len(g)
        if label_col is not None:
            labels = g[label_col].values
            if n < WINDOW:
                pad = np.repeat(vals[0:1], WINDOW - n, axis=0)
                X.append(np.vstack([pad, vals])); y.append(labels[-1])
            else:
                for end in range(WINDOW, n + 1):
                    X.append(vals[end-WINDOW:end]); y.append(labels[end-1])
        else:
            if n < WINDOW:
                pad = np.repeat(vals[0:1], WINDOW - n, axis=0)
                X.append(np.vstack([pad, vals]))
            else:
                X.append(vals[-WINDOW:])
    X = np.array(X, dtype=np.float32)
    return (X, np.array(y, dtype=np.float32)) if label_col is not None else X

Xtr, ytr = make_windows(train_s, "RUL")
Xte = make_windows(test_s, None)
rul_true = rul_true_file

npz = np.load("rul_predictions.npz")
rul_pred_mean = npz["rul_pred_mean"]
print("Loaded ensemble predictions. RMSE check:",
      float(np.sqrt(np.mean((rul_pred_mean - rul_true) ** 2))))

# ---------------------------------------------------------------------------
# Calibrate sigmoid (same as manuscript Eq.) from TRAIN RUL distribution
pre_fail = ytr[(ytr > 0) & (ytr < RUL_CAP)]
beta_base = float(np.percentile(pre_fail, 25))
alpha_base = float(np.log(19) / beta_base)
print(f"alpha={alpha_base:.4f} beta={beta_base:.2f}")

def sigmoid_pf(rul, alpha, beta):
    return 1.0 / (1.0 + np.exp(alpha * (rul - beta)))

def topsis(Xmat, w, benefit_mask):
    r = Xmat / np.sqrt((Xmat ** 2).sum(axis=0))
    v = r * w
    vpos = np.where(benefit_mask, v.max(axis=0), v.min(axis=0))
    vneg = np.where(benefit_mask, v.min(axis=0), v.max(axis=0))
    dpos = np.sqrt(((v - vpos) ** 2).sum(axis=1))
    dneg = np.sqrt(((v - vneg) ** 2).sum(axis=1))
    return dneg / (dpos + dneg + 1e-12)

W5 = np.array([0.30, 0.25, 0.20, 0.15, 0.10])
BENEFIT5 = np.array([False, True, True, False, True])  # C1 cost, C2 benefit, C3 benefit, C4 cost, C5 benefit

rng_c = np.random.default_rng(42)
C3 = beta_dist.rvs(5, 1, size=100, random_state=rng_c)
C4 = uniform_dist.rvs(0.1, 0.8, size=100, random_state=rng_c)
C5 = beta_dist.rvs(2, 5, size=100, random_state=rng_c)
print(f"Synthetic criteria means: C3={C3.mean():.3f} C4={C4.mean():.3f} C5={C5.mean():.3f} "
      f"(target C3~0.833 C4~0.500 C5~0.286)")

C1 = rul_pred_mean
C2 = sigmoid_pf(C1, alpha_base, beta_base)
X5 = np.column_stack([C1, C2, C3, C4, C5])
CC5 = topsis(X5, W5, BENEFIT5)

results = {}

# ===========================================================================
# A. Criteria correlation matrix + C2-redundancy ablation
# ===========================================================================
crit_names = ["C1_RUL", "C2_Pf", "C3_criticality", "C4_cost", "C5_downtime"]
pear = np.zeros((5, 5)); spear = np.zeros((5, 5))
for i in range(5):
    for j in range(5):
        pear[i, j] = pearsonr(X5[:, i], X5[:, j])[0]
        spear[i, j] = spearmanr(X5[:, i], X5[:, j])[0]
results["pearson_matrix"] = pd.DataFrame(pear, index=crit_names, columns=crit_names).round(3).to_dict()
results["spearman_matrix"] = pd.DataFrame(spear, index=crit_names, columns=crit_names).round(3).to_dict()
print("\n=== Correlation matrix (Spearman) ===")
print(pd.DataFrame(spear, index=crit_names, columns=crit_names).round(3))

# 4-criteria ablation: drop C2, redistribute its weight 0.25 proportionally to remaining 4
w_remain = np.array([0.30, 0.20, 0.15, 0.10])
w4 = w_remain + 0.25 * (w_remain / w_remain.sum())
X4 = np.column_stack([C1, C3, C4, C5])
BENEFIT4 = np.array([False, True, False, True])
CC4 = topsis(X4, w4, BENEFIT4)
rank_corr_4v5, pval_4v5 = spearmanr(CC5, CC4)
results["ablation_4criteria"] = {
    "weights_4crit": w4.tolist(),
    "spearman_rank_corr_vs_baseline": float(rank_corr_4v5),
    "pvalue": float(pval_4v5),
}
# Tier stability check
def tiers_of(cc):
    t = np.full(cc.shape, "Low", dtype=object)
    t[cc >= 0.35] = "Medium"; t[cc >= 0.50] = "High"; t[cc >= 0.65] = "Critical"
    return t
tier5, tier4 = tiers_of(CC5), tiers_of(CC4)
tier_agreement = float((tier5 == tier4).mean())
results["ablation_4criteria"]["tier_agreement_fraction"] = tier_agreement
print(f"\n4-criteria ablation: rank corr vs 5-criteria = {rank_corr_4v5:.4f} (p={pval_4v5:.2e}), "
      f"tier agreement = {tier_agreement:.3f}")

# ===========================================================================
# B. Extended sensitivity: beta percentile, RUL failure threshold, tier cutoffs
# ===========================================================================
sens_results = []
# (a) beta percentile variants
for pctl in [15, 25, 35]:
    b = float(np.percentile(pre_fail, pctl))
    a = float(np.log(19) / b)
    c2v = sigmoid_pf(C1, a, b)
    Xv = np.column_stack([C1, c2v, C3, C4, C5])
    ccv = topsis(Xv, W5, BENEFIT5)
    rho, p = spearmanr(CC5, ccv)
    sens_results.append({"param": "beta_percentile", "value": pctl, "beta": b, "alpha": a,
                          "spearman_vs_baseline": float(rho)})
# (b) RUL failure-definition threshold (affects evaluation labeling only, not ranking)
for thr in [20, 25, 30, 35, 40]:
    fail_mask = rul_true <= thr
    crit_mask = CC5 >= 0.65
    tp = int((fail_mask & crit_mask).sum()); fp = int((~fail_mask & crit_mask).sum())
    fn = int((fail_mask & ~crit_mask).sum())
    prec = tp / (tp + fp) if (tp + fp) else float("nan")
    rec = tp / (tp + fn) if (tp + fn) else float("nan")
    sens_results.append({"param": "rul_failure_threshold", "value": thr,
                          "critical_precision": prec, "critical_recall": rec,
                          "n_failure_proximate": int(fail_mask.sum())})
# (c) tier cutoff shift +-0.05 on Critical boundary
for shift in [-0.05, 0.0, 0.05]:
    thr_c = 0.65 + shift
    crit_mask = CC5 >= thr_c
    fail_mask = rul_true <= 30
    tp = int((fail_mask & crit_mask).sum()); fp = int((~fail_mask & crit_mask).sum())
    fn = int((fail_mask & ~crit_mask).sum())
    prec = tp / (tp + fp) if (tp + fp) else float("nan")
    rec = tp / (tp + fn) if (tp + fn) else float("nan")
    sens_results.append({"param": "critical_tier_cutoff", "value": thr_c,
                          "critical_precision": prec, "critical_recall": rec,
                          "n_critical": int(crit_mask.sum())})
results["extended_sensitivity"] = sens_results
print("\n=== Extended sensitivity ===")
for r in sens_results:
    print(r)

# ===========================================================================
# C. Noise / drift robustness experiment
# ===========================================================================
def build_lstm(input_shape):
    inp = layers.Input(shape=input_shape)
    x = layers.LSTM(128, return_sequences=True)(inp)
    x = layers.Dropout(0.20)(x)
    x = layers.LSTM(64)(x)
    x = layers.Dropout(0.20)(x)
    x = layers.Dense(32, activation="relu", kernel_regularizer=tf.keras.regularizers.l2(1e-4))(x)
    out = layers.Dense(1, activation="linear")(x)
    m = models.Model(inp, out)
    m.compile(optimizer=optimizers.Adam(learning_rate=1e-3), loss=losses.Huber(delta=1.0), metrics=["mae"])
    return m

print("\nTraining representative seed=42 model for noise-robustness experiment...")
tf.keras.utils.set_random_seed(42)
model = build_lstm((WINDOW, len(keep_cols)))
es = callbacks.EarlyStopping(monitor="loss", patience=8, restore_best_weights=True)
model.fit(Xtr, ytr, epochs=60, batch_size=64, verbose=0, callbacks=[es])
base_pred = model.predict(Xte, verbose=0).ravel()
base_rmse = float(np.sqrt(np.mean((base_pred - rul_true) ** 2)))
print("Seed-42 clean RMSE:", base_rmse)

noise_results = []
fail_mask = rul_true <= 30
n_fail = int(fail_mask.sum())
rng_noise = np.random.default_rng(0)
for noise_std in [0.0, 0.02, 0.05, 0.10, 0.15, 0.20]:
    Xte_noisy = Xte + rng_noise.normal(0, noise_std, size=Xte.shape).astype(np.float32)
    pred_n = model.predict(Xte_noisy, verbose=0).ravel()
    rmse_n = float(np.sqrt(np.mean((pred_n - rul_true) ** 2)))
    c2n = sigmoid_pf(pred_n, alpha_base, beta_base)
    Xn = np.column_stack([pred_n, c2n, C3, C4, C5])
    ccn = topsis(Xn, W5, BENEFIT5)
    crit_mask = ccn >= 0.65
    tp = int((fail_mask & crit_mask).sum()); fp = int((~fail_mask & crit_mask).sum())
    fn = int((fail_mask & ~crit_mask).sum())
    prec = tp / (tp + fp) if (tp + fp) else float("nan")
    rec = tp / (tp + fn) if (tp + fn) else float("nan")
    # AUPRC via sklearn
    from sklearn.metrics import average_precision_score
    auprc = float(average_precision_score(fail_mask.astype(int), ccn))
    noise_results.append({"noise_std": noise_std, "rmse": rmse_n, "critical_precision": prec,
                           "critical_recall": rec, "auprc": auprc})
    print(f"noise_std={noise_std}: RMSE={rmse_n:.2f} AUPRC={auprc:.4f} Prec={prec:.3f} Rec={rec:.3f}")

results["noise_robustness"] = noise_results
results["seed42_clean_rmse"] = base_rmse

with open("post_analysis_results.json", "w") as f:
    json.dump(results, f, indent=2, default=str)
print("\nSaved post_analysis_results.json")
