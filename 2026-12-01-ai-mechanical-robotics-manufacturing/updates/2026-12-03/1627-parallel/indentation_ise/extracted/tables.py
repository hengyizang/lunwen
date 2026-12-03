"""
Paper tables from results/predictions.csv (written by train.py) -> results/tables/.

Every metric is computed per run seed first; tables give mean ± sample SD over the seeds.
"""

import json
import os
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import r2_score

from indentml.data import clean_columns, deep, eligible, nix_gao, reference_hardness

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "results", "tables")
MODELS = ["Ridge", "RF", "XGBoost", "MLP 64-8-64", "MLP 64x64", "PCNN-FI", "PCNN-DI"]
MATERIALS = ["e212", "e426", "e841", "steel_spec", "glass"]
SHALLOW_LOADS = [3.0, 7.0, 15.0]
LOSO_LEFT_OUT = {"A": "e426", "B": "e212", "C": "e841"}


def metrics(g, h0):
    """Metrics of one run on one subset; error = prediction - reference [GPa]."""
    err = g["H_pred_GPa"] - g["H_ref_GPa"]
    pred = g["H_pred_GPa"]
    return pd.Series({
        "n": len(g),
        "RMSE": np.sqrt(np.mean(err ** 2)),
        "MAPE": 100 * np.mean(np.abs(err) / g["H_ref_GPa"]),
        "R2": r2_score(g["H_ref_GPa"], pred) if g["H_ref_GPa"].nunique() > 1 else np.nan,
        "Bias": err.mean(),
        "RMSE_H0": np.sqrt(np.mean((pred - h0.get(g.name[-1], np.nan)) ** 2)),
        "CV": 100 * pred.std(ddof=0) / pred.mean(),          # spread of the predictions over all indents
        "Estimate": pred.mean(),
        "AbsDiff": abs(pred.mean() - g["H_ref_GPa"].iloc[0]),
    })


def per_run(pred, h0):
    keys = ["experiment", "fold", "model", "condition", "seed", "subset"]
    return pred.groupby(keys, sort=False).apply(metrics, h0=h0, include_groups=False).reset_index()


def ms(values, digits):
    """'mean ± SD' over seeds."""
    values = pd.Series(values, dtype=float)
    return f"{values.mean():.{digits}f} ± {values.std(ddof=1):.{digits}f}"


def pick(m, subset, model, experiment="main", condition="C3", fold=""):
    return m.loc[(m["experiment"] == experiment) & (m["fold"] == fold) & (m["model"] == model)
                 & (m["condition"] == condition) & (m["subset"] == subset)]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    with open(os.path.join(ROOT, "config.json")) as f:
        config = json.load(f)
    pred = pd.read_csv(os.path.join(ROOT, "results", "predictions.csv"), dtype={"record_id": str, "fold": str})
    pred["fold"] = pred["fold"].fillna("")
    data = {m: clean_columns(eligible(pd.read_csv(os.path.join(ROOT, p)))) for m, p in config["materials"].items()}
    h0 = {m: nix_gao(deep(df)["hc_nm"], deep(df)["H_GPa"])[0] for m, df in data.items()}

    shallow = pred.loc[(pred["subset"] == "steel_spec") & pred["Target_Load"].round(1).isin(SHALLOW_LOADS)].copy()
    shallow["subset"] = "steel_spec_shallow"
    m = per_run(pd.concat([pred, shallow]), h0)
    tables = {}

    # Development set
    tables["development"] = pd.DataFrame([{
        "Model": model,
        "Train R2": ms(pick(m, "internal_train", model)["R2"], 3), "Test R2": ms(pick(m, "internal_test", model)["R2"], 3),
        "Train RMSE": ms(pick(m, "internal_train", model)["RMSE"], 3),
        "Test RMSE": ms(pick(m, "internal_test", model)["RMSE"], 3)} for model in MODELS])

    # MAPE (%) on all eligible indents of each material
    tables["mape_all_materials"] = pd.DataFrame([
        {"Material": mat, "N": len(data[mat]), **{model: ms(pick(m, mat, model)["MAPE"], 2) for model in MODELS}}
        for mat in MATERIALS])

    # Fourth steel
    tables["fourth_steel"] = pd.DataFrame([{
        "Model": model, "RMSE": ms(pick(m, "steel_spec", model)["RMSE"], 3),
        "Bias": f"{pick(m, 'steel_spec', model)['Bias'].mean():+.3f}",
        "RMSE vs H0": f"{pick(m, 'steel_spec', model)['RMSE_H0'].mean():.3f}",
        "CV (%)": f"{pick(m, 'steel_spec', model)['CV'].mean():.1f}"} for model in MODELS])

    # Shallow-only test: ML models and Nix-Gao fits on the fourth steel
    steel = data["steel_spec"]
    h_ref, ref_load = reference_hardness(steel)
    sh = steel.loc[steel["Target_Load"].round(1).isin(SHALLOW_LOADS)]
    h0_shallow, r2_shallow = nix_gao(sh["hc_nm"], sh["H_GPa"])
    rows = [{"Method": model, "Estimate": ms(pick(m, "steel_spec_shallow", model)["Estimate"], 3),
             "|Difference|": ms(pick(m, "steel_spec_shallow", model)["AbsDiff"], 3),
             "RMSE": ms(pick(m, "steel_spec_shallow", model)["RMSE"], 3)} for model in MODELS]
    rows += [{"Method": "Nix-Gao, shallow only", "Estimate": f"{h0_shallow:.2f}", "|Difference|": f"{abs(h0_shallow - h_ref):.2f}"},
             {"Method": "Nix-Gao, deep only", "Estimate": f"{h0['steel_spec']:.2f}",
              "|Difference|": f"{abs(h0['steel_spec'] - h_ref):.2f}"}]
    tables["shallow_only"] = pd.DataFrame(rows)

    # Leave-one-steel-out: MAPE (%) on the left-out steel
    tables["leave_one_steel_out"] = pd.DataFrame([
        {"Model": model, **{f"{fold}: {steel_out} out": ms(pick(m, steel_out, model, "loso", fold=fold)["MAPE"], 2)
                            for fold, steel_out in LOSO_LEFT_OUT.items()}} for model in MODELS])

    # Augmentation conditions (C3 = main models)
    def aug(model, cond):
        exp = "main" if cond == "C3" else "augmentation"
        return {s: pick(m, s, model, exp, cond).set_index("seed")["RMSE"]
                for s in ("internal_test", "steel_spec_shallow", "steel_spec")}

    runs = {(model, c): aug(model, c) for model, conds in (("PCNN-DI", ["C0", "C1", "C2", "C3"]),
                                                           ("MLP 64-8-64", ["C0", "C3"])) for c in conds}
    names = {"internal_test": "Development set", "steel_spec_shallow": "Fourth steel, shallow", "steel_spec": "Fourth steel, all"}
    tables["augmentation"] = pd.DataFrame([{"Model": model, "Cond.": c, **{names[s]: ms(v, 3) for s, v in r.items()}}
                                           for (model, c), r in runs.items()])
    pairs = [("PCNN-DI", "C1", "C0"), ("PCNN-DI", "C2", "C1"), ("PCNN-DI", "C3", "C2"), ("PCNN-DI", "C3", "C0"),
             ("MLP 64-8-64", "C3", "C0")]
    tables["augmentation_paired_differences"] = pd.DataFrame([
        {"Model": model, "Difference": f"{a} - {b}",
         **{names[s]: f"{(runs[(model, a)][s] - runs[(model, b)][s]).mean():+.3f} ± "
                      f"{(runs[(model, a)][s] - runs[(model, b)][s]).std(ddof=1):.3f}" for s in names}}
        for model, a, b in pairs])

    # Ablation of PCNN-DI ("PCNN-DI (full)" = main PCNN-DI)
    variants = ["PCNN-DI"] + [v for v in m["model"].unique() if v not in MODELS]
    tables["ablation"] = pd.DataFrame([{
        "Variant": "PCNN-DI (full)" if v == "PCNN-DI" else v,
        "Development set RMSE": ms(pick(m, "internal_test", v)["RMSE"], 3),
        "Fourth steel RMSE": ms(pick(m, "steel_spec", v)["RMSE"], 3),
        "RMSE vs H0": ms(pick(m, "steel_spec", v)["RMSE_H0"], 3),
        "CV (%)": ms(pick(m, "steel_spec", v)["CV"], 2),
        "MAPE (%)": ms(pick(m, "steel_spec", v)["MAPE"], 2)} for v in variants])

    # Nix-Gao baseline: deep-only and all-depth fits vs the high-load reference
    rows = []
    for mat in ["e212", "e426", "e841", "steel_spec"]:
        df = data[mat]
        ref, load = reference_hardness(df)
        fits = {"deep only": deep(df), "all depths": df}
        if mat == "steel_spec":
            fits["deep only, reference load left out"] = deep(df).loc[deep(df)["Target_Load"] != load]
            fits["shallow only (3/7/15 mN)"] = sh
        for name, part in fits.items():
            H0, r2 = nix_gao(part["hc_nm"], part["H_GPa"])
            rows.append({"Material": mat, "Fit": name, "n": len(part), "H0": round(H0, 3), "R2": round(r2, 2),
                         "H_ref": round(ref, 3), "Difference (%)": round(100 * (H0 - ref) / ref, 1)})
        if mat == "steel_spec":
            g = sh.assign(x=1000.0 / sh["hc_nm"], y=sh["H_GPa"] ** 2).groupby(sh["Target_Load"].round(1))
            H0, r2 = nix_gao(1000.0 / g["x"].mean(), np.sqrt(g["y"].mean()))
            rows.append({"Material": mat, "Fit": "shallow only, per-load means", "n": 3, "H0": round(H0, 3),
                         "R2": round(r2, 2), "H_ref": round(ref, 3), "Difference (%)": round(100 * (H0 - ref) / ref, 1)})
    tables["nix_gao"] = pd.DataFrame(rows)

    # Per-load mean prediction (mean ± between-seed SD): fourth steel, and left-out steel of each fold
    def per_load(part, label):
        p = part.groupby(["model", "Target_Load", "seed"])["H_pred_GPa"].mean().reset_index()
        out = p.groupby(["model", "Target_Load"], sort=False)["H_pred_GPa"].agg(["mean", lambda v: v.std(ddof=1)])
        out.columns = ["Mean prediction", "Between-seed SD"]
        out = out.reset_index()
        out.insert(0, "Set", label)
        out["Prediction - reference"] = out["Mean prediction"] - part["H_ref_GPa"].iloc[0]
        return out.round(3)

    main_pred = pred.loc[(pred["experiment"] == "main") & pred["model"].isin(MODELS)]
    frames = [per_load(main_pred.loc[main_pred["subset"] == "steel_spec"], "fourth steel")]
    for fold, steel_out in LOSO_LEFT_OUT.items():
        frames.append(per_load(pred.loc[(pred["fold"] == fold) & (pred["subset"] == steel_out)],
                               f"fold {fold}, {steel_out} out"))
    tables["per_load"] = pd.concat(frames, ignore_index=True)

    os.makedirs(OUT, exist_ok=True)
    for name, table in tables.items():
        table.to_csv(os.path.join(OUT, f"{name}.csv"), index=False, encoding="utf-8-sig")
        if name != "per_load":
            print(f"\n{name}\n{table.to_string(index=False)}")
    print(f"\nTables written to {OUT}")


if __name__ == "__main__":
    main()
