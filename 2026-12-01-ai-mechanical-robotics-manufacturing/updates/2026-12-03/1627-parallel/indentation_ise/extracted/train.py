"""
Trains every model of the paper and writes all predictions to results/predictions.csv.

    main          7 models (Ridge, RF, XGBoost, MLP 64-8-64, MLP 64x64, PCNN-FI, PCNN-DI)
                  and the 7 PCNN-DI ablation variants, augmentation C3
    augmentation  PCNN-DI with C0, C1, C2 and MLP 64-8-64 with C0 (C3 = main)
    loso          leave-one-steel-out: the 7 models, trained on two steels

Every fit is trained for each run seed and predicts all eligible records of the
training split and of every material file.

Usage: python train.py [--device cpu] [--seeds 42] [--epochs 50]
"""

import argparse
import json
import os
import warnings

import numpy as np
import pandas as pd
import torch

from indentml.augmentation import CONDITIONS, augment_table, scale
from indentml.conventional import CONVENTIONAL_MODELS, fit, make_model
from indentml.data import clean_columns, clean_name, eligible, split
from indentml.pcnn import ABLATION, PCNN

warnings.filterwarnings("ignore", message="X does not have valid feature names")
ROOT = os.path.dirname(os.path.abspath(__file__))

LOSO_FOLDS = {"A": ["e212", "e841"], "B": ["e426", "e841"], "C": ["e212", "e426"]}


def plan(config):
    """(experiment, fold, model, condition) of every fit."""
    main = [("main", "", m, "C3") for m in CONVENTIONAL_MODELS + ["PCNN-FI", "PCNN-DI"]]
    main += [("main", "", v, "C3") for v in ABLATION]
    aug = [("augmentation", "", "PCNN-DI", c) for c in ("C0", "C1", "C2")] + [("augmentation", "", "MLP 64-8-64", "C0")]
    loso = [("loso", f, m, "C3") for f in LOSO_FOLDS for m in CONVENTIONAL_MODELS + ["PCNN-FI", "PCNN-DI"]]
    return main + aug + loso


def train_model(model, condition, seed, data, config, device):
    """Train one fit; returns (model, scaler), scaler = None for the PCNNs."""
    recipe = {**config["augmentation"], **CONDITIONS[condition]}
    features, target = data["features"], data["target"]
    if model in CONVENTIONAL_MODELS:
        X_aug, y_aug = augment_table(data["train"], features, target, recipe, seed)
        scaler, X_aug = scale(data["train"], X_aug, features)
        return fit(make_model(model, config["conventional_models"], seed), X_aug, y_aug), scaler

    options = {"PCNN-FI": {"raw_columns": features}, "PCNN-DI": {}}.get(model, ABLATION.get(model))
    pcnn = config["pcnn"]
    m = PCNN(data["raw_train"], target, recipe, seed, device=device, epochs=pcnn["epochs"], lr=pcnn["lr"],
             weight_decay=pcnn["weight_decay"], huber_delta=pcnn["huber_delta"],
             q_bound_percentile=pcnn["q_bound_percentile"],
             **{"lambda_q": pcnn["lambda_q"], "lambda_load": pcnn["lambda_load"], **options})
    return m, None


def predict(m, scaler, df, features):
    return m.predict(df[m.required]) if scaler is None else m.predict(scaler.transform(df[features]))


def load(config, fold=""):
    """Training data (all steels, or the two steels of a LOSO fold), split into train and test."""
    training = pd.read_csv(os.path.join(ROOT, config["training_csv"]))
    if fold:
        training = training.loc[training["Material"].isin(LOSO_FOLDS[fold])]
    features = [clean_name(c) for c in config["features"]]
    target = clean_name(config["target"])
    train, test, raw_train, raw_test = split(training, features, target, config["test_size"], config["split_seed"])
    return {"train": train, "test": test, "raw_train": raw_train, "raw_test": raw_test,
            "features": features, "target": target}


def read_config():
    with open(os.path.join(ROOT, "config.json")) as f:
        return json.load(f)


def evaluation_sets(data, materials):
    """Eligible records with their reference: Perfect_H_GPa (training split) or the material's high-load H."""
    sets = {"internal_train": data["raw_train"], "internal_test": data["raw_test"]}
    sets.update(materials)
    out = {}
    for name, df in sets.items():
        df = clean_columns(eligible(df))
        if name.startswith("internal"):
            df["record_id"], df["H_ref_GPa"] = df["N"].astype(str), df[data["target"]]
        else:
            df["record_id"] = df["Material"] + "/" + df["Subfolder"] + "/" + df["Test"]
            df["H_ref_GPa"] = df.loc[df["Target_Load"] == df["Target_Load"].max(), "H_GPa"].mean()
        out[name] = df
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--seeds", type=int, nargs="+", help="quick check only")
    parser.add_argument("--epochs", type=int, help="quick check only")
    args = parser.parse_args()

    config = read_config()
    seeds = args.seeds or config["run_seeds"]
    if args.epochs:
        config["pcnn"]["epochs"] = args.epochs
    materials = {m: pd.read_csv(os.path.join(ROOT, p)) for m, p in config["materials"].items()}

    fits = plan(config)
    rows, datasets = [], {}
    for i, (experiment, fold, model, condition) in enumerate(fits):
        if fold not in datasets:
            data = load(config, fold)
            datasets[fold] = (data, evaluation_sets(data, materials))
        data, sets = datasets[fold]
        for seed in seeds:
            print(f"[{i + 1}/{len(fits)}] {experiment} {fold} {model} {condition} seed {seed}", flush=True)
            m, scaler = train_model(model, condition, seed, data, config, args.device)
            for subset, df in sets.items():
                pred = np.asarray(predict(m, scaler, df, data["features"]), dtype=float)
                if not np.all(np.isfinite(pred)):
                    raise ValueError(f"Non-finite predictions: {model} {subset} seed {seed}")
                rows.append(pd.DataFrame({
                    "experiment": experiment, "fold": fold, "model": model, "condition": condition, "seed": seed,
                    "subset": subset, "record_id": df["record_id"], "Target_Load": df["Target_Load"],
                    "hc_nm": df["hc_nm"], "H_obs_GPa": df["H_GPa"], "H_ref_GPa": df["H_ref_GPa"],
                    "H_pred_GPa": pred}))

    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    pd.concat(rows).to_csv(os.path.join(ROOT, "results", "predictions.csv"), index=False)
    print("Written: results/predictions.csv")


if __name__ == "__main__":
    main()
