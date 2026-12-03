"""Evaluate new parameter settings with and without training cuts of the test material."""
from pathlib import Path
import argparse
import gzip
import hashlib
import itertools

import numpy as np
import pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, r2_score

BASE = Path(__file__).resolve().parent
INPUT_HASH = "039c30d0341e74da70129c737a38f71e4c8d911ed77be01c5a1a3e62e9d5a5b1"
PARAMETERS = ["ap", "vc", "feed"]


def metrics(frame):
    errors = frame.predicted - frame.Ra
    return {
        "n_predictions": len(frame),
        "n_cuts": frame.measurement_id.nunique(),
        "mae_um": mean_absolute_error(frame.Ra, frame.predicted),
        "rmse_um": np.sqrt(np.mean(errors ** 2)),
        "bias_um_pred_minus_actual": errors.mean(),
        "r2": r2_score(frame.Ra, frame.predicted),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=BASE / "cut_features.csv.gz")
    parser.add_argument("--output", type=Path, default=BASE / "results")
    args = parser.parse_args()
    with gzip.open(args.input, "rb") as file:
        if hashlib.file_digest(file, "sha256").hexdigest() != INPUT_HASH:
            raise ValueError("Input differs from D68 feature table")
    cuts = pd.read_csv(args.input)
    novel = cuts.groupby(PARAMETERS).measurement_id.transform("size").eq(1)
    if not novel.equals(cuts.intended_random_parameter_test):
        raise ValueError("Archived test flag disagrees with singleton parameter triples")
    grid, test = cuts[~novel], cuts[novel]
    assert len(grid) == 378 and len(test) == 75 and cuts.measurement_id.is_unique
    assert grid.groupby("sample_id").size().eq(126).all()
    assert test.groupby("sample_id").size().eq(25).all()
    assert not set(map(tuple, grid[PARAMETERS].values)) & set(map(tuple, test[PARAMETERS].values))
    assert cuts.groupby("sample_id").material.nunique().eq(1).all()
    settings = PARAMETERS + ["HV"]
    signal_columns = [name for name in cuts if "__" in name]
    groups = {
        "settings_no_HV": PARAMETERS,
        "settings": settings,
        "settings_force": settings + [c for c in signal_columns if c.split("__")[0] in {"FX", "FY", "FZ"}],
        "settings_acceleration": settings + [c for c in signal_columns if c.split("__")[0] in {"aX", "aY", "aZ"}],
        "settings_all_signals": settings + signal_columns,
    }
    assert list(map(len, groups.values())) == [3, 4, 31, 31, 166]
    samples = sorted(cuts.sample_id.unique())
    predictions = []
    for features, columns in groups.items():
        for train_ids in [tuple(samples), *itertools.combinations(samples, 2)]:
            train = grid[grid.sample_id.isin(train_ids)]
            model = ExtraTreesRegressor(n_estimators=500, min_samples_leaf=2, max_features=1.0,
                                        random_state=42, n_jobs=1)
            model.fit(train[columns], train.Ra)
            pred = test[["measurement_id", "sample_id", "material", "Ra"]].copy()
            pred["predicted"] = model.predict(test[columns])
            pred["features"] = features
            pred["n_train"] = len(train)
            pred["train_samples"] = "|".join(train_ids)
            pred["protocol"] = np.where(pred.sample_id.isin(train_ids), "seen_matched", "unseen_matched")
            if len(train_ids) == len(samples):
                pred["protocol"] = "seen_all"
            predictions.append(pred)
    output = pd.concat(predictions, ignore_index=True)
    args.output.mkdir(parents=True, exist_ok=True)
    output.to_csv(args.output / "predictions.csv", index=False)
    for filename, keys in [("material_results", ["features", "protocol", "sample_id", "material"]),
                           ("pooled_results", ["features", "protocol"])]:
        rows = [dict(zip(keys, key), **metrics(frame)) for key, frame in output.groupby(keys, sort=False)]
        pd.DataFrame(rows).to_csv(args.output / (filename + ".csv"), index=False)
    out = output.copy()
    out["abs_error"] = (out["predicted"] - out["Ra"]).abs()
    keys = ["features", "sample_id", "material", "measurement_id"]
    paired = out.groupby(keys + ["protocol"]).abs_error.mean().unstack()
    paired["penalty_um"] = paired.unseen_matched - paired.seen_matched
    paired.reset_index().to_csv(args.output / "paired_cut_errors.csv", index=False)


if __name__ == "__main__":
    main()
