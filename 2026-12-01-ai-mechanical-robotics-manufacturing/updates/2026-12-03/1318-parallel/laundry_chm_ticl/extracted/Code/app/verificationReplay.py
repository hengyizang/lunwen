"""Reuse a completed held-out patch while rebuilding province-wide E9 tables."""
from .common import read_frame


def attribution_map(delta):
    keys = ["patch_id", "candidate_id", "option_id", "feature", "x", "y", "reference_tree"]
    values = ["delta_SHAP_kg", "physical_point_delta_Q24_kg", "detailed_design_Q24_kg", "detailed_baseline_Q24_kg"]
    grouped = delta[keys + values].copy()
    grouped[values] = grouped[values].mul(delta.probability, axis=0)
    return grouped.groupby(keys, as_index=False)[values].sum()


class CompletedPatches:
    def __init__(self, ctx):
        self.ctx = ctx
        self.folder = ctx.out / "verification"
        self.results = {}
        for name in ("strategy_comparison", "scenario_performance", "demand_sensitivity"):
            path = self.folder / (name + ".parquet")
            if path.is_file():
                self.results[name] = dict(tuple(read_frame(path).groupby("patch_id", sort=False)))

    def recover(self, patch_id, runs, chosen, scenarios, cache, factors):
        folder = self.folder / patch_id
        delta_path = folder / "design_delta_shap.parquet"
        scenario_path = folder / "heldout_scenarios.parquet"
        if not delta_path.is_file() or not scenario_path.is_file():
            return None
        tables = [self.results.get(name, {}).get(patch_id) for name in
                  ("strategy_comparison", "scenario_performance", "demand_sensitivity")]
        if any(frame is None for frame in tables):
            return None
        summary, losses, sensitivity = tables
        run_keys = list(zip(runs.budget_CNY, runs.strategy))
        scenario_ids = scenarios.scenario_id.astype(str).tolist()
        def matches(frame, columns, expected):
            return list(frame[columns].itertuples(index=False, name=None)) == expected
        if not matches(summary, ["budget_CNY", "strategy"], run_keys):
            return None
        if not matches(losses, ["budget_CNY","strategy","scenario_id"],
                       [(*r, s) for r in run_keys for s in scenario_ids]):
            return None
        if not matches(sensitivity, ["budget_CNY","strategy","demand_multiplier"],
                       [(*r, f) for r in run_keys for f in factors]):
            return None
        paths = [folder / (str(run) + "_resident_allocation.parquet") for run in runs.run_id]
        if not all(path.is_file() for path in paths):
            return None
        for cid in chosen.candidate_id.astype(str).unique():
            if any(("reference_baseline_" + cid, s) not in cache for s in scenario_ids):
                return None
        discrepancies = []
        for option in chosen.option_id.astype(str):
            for scenario in scenario_ids:
                row = cache.get((option, scenario))
                if row is None:
                    return None
                pred, actual = row["predicted_Q24_kg"], row["Q24_kg"]
                discrepancies.append(dict(patch_id=patch_id, option_id=option, scenario_id=scenario,
                                          predicted_Q24_kg=pred, detailed_Q24_kg=actual, prediction_error_kg=pred-actual))
        delta_map = attribution_map(read_frame(delta_path))
        for path in [scenario_path, delta_path, *paths]:
            self.ctx.artifact(path)
        return (summary.to_dict("records"), losses.to_dict("records"), sensitivity.to_dict("records"),
                discrepancies, delta_path, delta_map)
