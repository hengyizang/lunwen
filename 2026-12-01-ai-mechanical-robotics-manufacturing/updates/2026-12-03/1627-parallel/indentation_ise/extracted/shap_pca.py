"""
SHAP and hidden-layer PCA numbers of the paper -> results/tables/shap.csv, pca.csv.
Retrains the needed models with train.py (main setting, C3) for every run seed.

SHAP: explained rows = development (internal test) set; background = k-means (50)
of the original training rows. RF/XGBoost: TreeExplainer; MLP and PCNN: KernelExplainer.
PCNN descriptors that are not explained are held at their training median.
Share = mean |SHAP| of an input / sum over inputs, from the mean over the seeds.

PCA: 8-unit hidden layer (MLP 64-8-64: second hidden layer, ReLU; PCNN-DI:
second hidden layer, SiLU) of all training-file records; variance of PC1, PC2.

Usage: python shap_pca.py [--device cpu]
"""

import argparse
import os
import sys
import warnings

import numpy as np
import pandas as pd
import shap
import torch
from sklearn.decomposition import PCA

from indentml.data import clean_columns
from train import ROOT, load, read_config, train_model

OUT = os.path.join(ROOT, "results", "tables")
warnings.filterwarnings("ignore", category=UserWarning)


def kernel_shap(f, background, X):
    explainer = shap.KernelExplainer(f, shap.kmeans(background, min(50, len(background))))
    return explainer.shap_values(X, silent=True)


def pcnn_shap(m, X_test, columns, output):
    """KernelExplainer on the given descriptor columns; output 0 = H_ref, 1 = q."""
    base = m.train_frame.median().to_numpy(dtype=np.float32)
    pos = [m.columns.index(c) for c in columns]

    def f(X):
        full = np.tile(base, (len(X), 1))
        full[:, pos] = np.asarray(X, dtype=np.float32)
        return m.outputs(full)[output]

    return kernel_shap(f, m.train_frame[columns], X_test[columns])


def hidden_layer(m, scaler, df, features):
    """8-unit hidden-layer activations."""
    if scaler is not None:
        a = scaler.transform(df[features]).astype(np.float64)
        for i in range(2):
            a = np.maximum(a @ m.coefs_[i] + m.intercepts_[i], 0.0)
        return a
    with torch.no_grad():
        g = torch.tensor(m.frame(df).to_numpy(dtype=np.float32))[:, m.net.idx]
        g[:, m.net.t_pos] = torch.clamp(g[:, m.net.t_pos], 0.0, 1.0)
        z = (g - m.net.input_mean) / m.net.input_std
        return m.net.g_net[:4](z).numpy().astype(np.float64)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    args = parser.parse_args()
    config = read_config()
    data = load(config)
    features = data["features"]
    all_records = clean_columns(pd.read_csv(os.path.join(ROOT, config["training_csv"])))
    all_records = all_records.loc[all_records[features].notna().all(axis=1)]

    shap_rows, pca_rows = [], []
    for seed in config["run_seeds"]:
        np.random.seed(seed)  # KernelExplainer samples coalitions with numpy's global generator
        for model in ["RF", "XGBoost", "MLP 64-8-64", "PCNN-FI", "PCNN-DI"]:
            print(f"{model} seed {seed}", flush=True)
            m, scaler = train_model(model, "C3", seed, data, config, args.device)
            outputs = {}
            if scaler is not None:
                X_train = pd.DataFrame(scaler.transform(data["train"][features]), columns=features)
                X_test = pd.DataFrame(scaler.transform(data["test"][features]), columns=features)
                if model == "MLP 64-8-64":
                    outputs["H_ref"] = (features, kernel_shap(m.predict, X_train, X_test))
                else:
                    outputs["H_ref"] = (features, shap.TreeExplainer(m).shap_values(X_test))
            else:
                X_test = m.frame(data["raw_test"])
                if model == "PCNN-DI":
                    cols = ["H_app_GPa"] + m.inputs
                    outputs["H_ref"] = (cols, pcnn_shap(m, X_test, cols, 0))
                outputs["q"] = (m.inputs, pcnn_shap(m, X_test, m.inputs, 1))
            for output, (cols, values) in outputs.items():
                for col, v in zip(cols, np.abs(np.asarray(values)).mean(axis=0)):
                    shap_rows.append({"model": model, "output": output, "seed": seed, "input": col, "mean_abs_shap": v})

            if model in ("MLP 64-8-64", "PCNN-DI"):
                pca = PCA(n_components=2, random_state=42).fit(hidden_layer(m, scaler, all_records, features))
                pca_rows.append({"model": model, "seed": seed, "PC1 (%)": 100 * pca.explained_variance_ratio_[0],
                                 "PC2 (%)": 100 * pca.explained_variance_ratio_[1]})

    s = pd.DataFrame(shap_rows)
    mean = s.groupby(["model", "output", "input"], sort=False)["mean_abs_shap"].mean().reset_index()
    mean["share (%)"] = 100 * mean["mean_abs_shap"] / mean.groupby(["model", "output"])["mean_abs_shap"].transform("sum")
    rank = s.assign(r=s.groupby(["model", "output", "seed"])["mean_abs_shap"].rank(ascending=False))
    top3 = (rank["r"] <= 3).groupby([rank["model"], rank["output"], rank["input"]]).sum().rename("seeds in top 3")
    mean = mean.merge(top3.reset_index(), on=["model", "output", "input"])
    mean = mean.sort_values(["model", "output", "share (%)"], ascending=[True, True, False]).round(3)

    os.makedirs(OUT, exist_ok=True)
    mean.to_csv(os.path.join(OUT, "shap.csv"), index=False)
    pca = pd.DataFrame(pca_rows).round(1)
    pca.to_csv(os.path.join(OUT, "pca.csv"), index=False)
    for (model, output), g in mean.groupby(["model", "output"], sort=False):
        print(f"\nSHAP {model}, {output}\n{g.head(5)[['input', 'share (%)', 'seeds in top 3']].to_string(index=False)}")
    print(f"\nPCA\n{pca.to_string(index=False)}")


if __name__ == "__main__":
    main()
