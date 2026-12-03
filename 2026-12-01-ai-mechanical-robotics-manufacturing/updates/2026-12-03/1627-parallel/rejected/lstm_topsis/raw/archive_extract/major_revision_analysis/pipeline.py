import os, warnings, json
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers, losses, callbacks

SEEDS = [42, 7, 123, 2024, 99]
WINDOW = 30
RUL_CAP = 125.0

COLS = ["unit","cycle","os1","os2","os3"] + [f"s{i}" for i in range(1,22)]

def load(path):
    df = pd.read_csv(path, sep=r"\s+", header=None, names=COLS)
    return df

train = load("train_FD001.txt")
test = load("test_FD001.txt")
rul_true = pd.read_csv("RUL_FD001.txt", header=None, names=["RUL"])["RUL"].values

# Compute training RUL labels (piecewise, capped)
train["max_cycle"] = train.groupby("unit")["cycle"].transform("max")
train["RUL"] = (train["max_cycle"] - train["cycle"]).clip(upper=RUL_CAP)

sensor_cols = [c for c in COLS if c.startswith("s") or c.startswith("os")]
# drop near-constant sensors (std < 1e-4 on training data)
stds = train[sensor_cols].std()
keep_cols = [c for c in sensor_cols if stds[c] > 1e-4]
print("Kept sensor/setting channels:", len(keep_cols), keep_cols)

# min-max scale, fit on train only
mins = train[keep_cols].min()
maxs = train[keep_cols].max()
rng = (maxs - mins).replace(0, 1.0)

def scale(df):
    out = df.copy()
    out[keep_cols] = (df[keep_cols] - mins) / rng
    return out

train_s = scale(train)
test_s = scale(test)

def make_windows(df, label_col=None):
    X, y, units = [], [], []
    for u, g in df.groupby("unit"):
        g = g.sort_values("cycle")
        vals = g[keep_cols].values
        n = len(g)
        if label_col is not None:
            labels = g[label_col].values
            if n < WINDOW:
                pad = np.repeat(vals[0:1], WINDOW - n, axis=0)
                vals_p = np.vstack([pad, vals])
                X.append(vals_p)
                y.append(labels[-1])
                units.append(u)
            else:
                for end in range(WINDOW, n + 1):
                    X.append(vals[end - WINDOW:end])
                    y.append(labels[end - 1])
                    units.append(u)
        else:
            if n < WINDOW:
                pad = np.repeat(vals[0:1], WINDOW - n, axis=0)
                vals_p = np.vstack([pad, vals])
            else:
                vals_p = vals[-WINDOW:]
            X.append(vals_p)
            units.append(u)
    X = np.array(X, dtype=np.float32)
    if label_col is not None:
        return X, np.array(y, dtype=np.float32), np.array(units)
    return X, np.array(units)

Xtr, ytr, utr = make_windows(train_s, "RUL")
Xte, ute = make_windows(test_s, None)  # one window per test engine (last WINDOW cycles)

print("Train windows:", Xtr.shape, "Test engines:", Xte.shape)

def build_lstm(input_shape):
    inp = layers.Input(shape=input_shape)
    x = layers.LSTM(128, return_sequences=True)(inp)
    x = layers.Dropout(0.20)(x)
    x = layers.LSTM(64)(x)
    x = layers.Dropout(0.20)(x)
    x = layers.Dense(32, activation="relu", kernel_regularizer=tf.keras.regularizers.l2(1e-4))(x)
    out = layers.Dense(1, activation="linear")(x)
    model = models.Model(inp, out)
    model.compile(optimizer=optimizers.Adam(learning_rate=1e-3),
                  loss=losses.Huber(delta=1.0), metrics=["mae"])
    return model

n_params_reported = None
all_preds = []
for seed in SEEDS:
    tf.keras.utils.set_random_seed(seed)
    model = build_lstm((WINDOW, len(keep_cols)))
    if n_params_reported is None:
        n_params_reported = model.count_params()
        print("Param count:", n_params_reported)
    es = callbacks.EarlyStopping(monitor="loss", patience=8, restore_best_weights=True)
    model.fit(Xtr, ytr, epochs=60, batch_size=64, verbose=0, callbacks=[es])
    pred = model.predict(Xte, verbose=0).ravel()
    all_preds.append(pred)
    rmse = float(np.sqrt(np.mean((pred - rul_true) ** 2)))
    print(f"seed {seed}: RMSE={rmse:.3f}")

all_preds = np.array(all_preds)  # (5, n_engines)
rul_pred_mean = all_preds.mean(axis=0)
rul_pred_std = all_preds.std(axis=0)

rmse_mean = float(np.sqrt(np.mean((rul_pred_mean - rul_true) ** 2)))
ss_res = np.sum((rul_true - rul_pred_mean) ** 2)
ss_tot = np.sum((rul_true - rul_true.mean()) ** 2)
r2 = float(1 - ss_res / ss_tot)
print(f"Mean-ensemble RMSE={rmse_mean:.3f} R2={r2:.3f}")

np.savez("rul_predictions.npz",
         rul_true=rul_true, rul_pred_mean=rul_pred_mean, rul_pred_std=rul_pred_std,
         all_preds=all_preds, n_params=n_params_reported)
print("Saved rul_predictions.npz")
