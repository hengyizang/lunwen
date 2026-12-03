"""E8--E9: constrained siting, design, service allocation and physical recheck.

The optimization is a mixed-integer linear program solved by HiGHS through
SciPy. Flow variables represent dry kilograms actually allocated to reachable
residential demand. Network service is recalculated after physical verification.
"""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

from .common import StageError, atomic_json, load_json, read_frame, write_frame
from .analysisModels import (_candidate_frame, _emit, _json, _physics, _records,
                              Surrogate, load_deployed, prepare_features, temporal_partitions)


def _cfg(ctx, key, default):
    return ctx.config.get("optimization", {}).get(key, ctx.config.get(key, default))


def weighted_cvar(loss, probability, alpha=0.9):
    """Exact upper-tail CVaR, including fractional mass at the VaR boundary."""
    import numpy as np
    loss, probability = np.asarray(loss, float), np.asarray(probability, float)
    if len(loss) != len(probability) or not len(loss) or np.any(probability < 0):
        raise ValueError("loss/probability must be equally sized with nonnegative probabilities")
    if not 0 <= alpha < 1 or probability.sum() <= 0:
        raise ValueError("alpha must be in [0,1), with positive total probability")
    probability = probability / probability.sum()
    order = np.argsort(loss)
    index = min(len(loss) - 1, int(np.searchsorted(np.cumsum(probability[order]), alpha, side="left")))
    eta = float(loss[order[index]])
    return eta + float(np.sum(probability * np.maximum(loss - eta, 0))) / (1 - alpha)


def compress_demand_nodes(demand, access, walking_limit_m=500.0):
    """Exactly aggregate nodes with identical reachable site sets.

    This retains feasibility and the dry-mass objective while greatly reducing
    MILP flows. Mapping rows retain each original node and its demand share for
    reconstruction of service outputs and true network walking distances.
    """
    import pandas as pd
    demand = demand.copy()
    demand["node_id"] = demand.node_id.astype(str)
    access = access.copy()
    access["node_id"] = access.node_id.astype(str)
    access["candidate_id"] = access.candidate_id.astype(str)
    access = access[(access.distance_m <= walking_limit_m) & access.node_id.isin(demand.node_id)]
    reachable = {node: tuple(sorted(set(group.candidate_id))) for node, group in access.groupby("node_id")}
    signatures = {}
    mapping_rows = []
    for row in demand.to_dict("records"):
        signature = reachable.get(str(row["node_id"]), ())
        if signature not in signatures:
            signatures[signature] = f"service_group_{len(signatures):04d}"
        mapping_rows.append({"node_id": str(row["node_id"]), "group_id": signatures[signature],
                             "demand_kg": float(row["demand_kg"]),
                             "population": float(row.get("population", 0))})
    mapping = pd.DataFrame(mapping_rows)
    grouped = mapping.groupby("group_id", as_index=False)[["demand_kg", "population"]].sum()
    grouped = grouped.rename(columns={"group_id": "node_id"})
    totals = grouped.set_index("node_id").demand_kg
    mapping["demand_share"] = [r.demand_kg / totals[r.group_id] if totals[r.group_id] > 0 else 0
                               for r in mapping.itertuples()]
    joined = access.merge(mapping, on="node_id")
    edges = []
    for (candidate, group), records in joined.groupby(["candidate_id", "group_id"]):
        weights = records.demand_kg.to_numpy(float)
        dist = float((records.distance_m.to_numpy(float) * weights).sum() / weights.sum()) if weights.sum() else 0
        edges.append({"candidate_id": candidate, "node_id": group, "distance_m": dist})
    return grouped, pd.DataFrame(edges, columns=["candidate_id", "node_id", "distance_m"]), mapping


def solve_facility_milp(options, demand, access, capacities, probabilities, budget,
                        alpha=.9, risk_lambda=1., conflicts=(), land_budget_m2=None,
                        fixed_selection=None, objective_mode="service", time_limit_s=600,
                        relative_gap=.01, epsilon_expected_unmet=None, solver_threads=None):
    """Solve the complete two-stage discrete-design/service-allocation MILP.

    options: one row per feasible candidate/design with option_id, candidate_id,
             cost_CNY, footprint_m2; optional nominal_load_kg and solar_score.
    capacities: S x M actual/predicted Q24 capacities, matching option row order.
    demand: node_id, demand_kg. access: candidate_id, node_id, distance_m.
    conflicts: iterable of (option_id_a, option_id_b), not dataframe row numbers.
    fixed_selection: selected option IDs, or None for free design decisions.
    """
    import numpy as np
    import pandas as pd
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import coo_matrix

    options, demand = options.reset_index(drop=True).copy(), demand.reset_index(drop=True).copy()
    options.option_id, options.candidate_id = options.option_id.astype(str), options.candidate_id.astype(str)
    demand.node_id = demand.node_id.astype(str)
    capacity = np.asarray(capacities, float)
    probability = np.asarray(probabilities, float)
    m, d = len(options), len(demand)
    if capacity.ndim != 2 or capacity.shape[1] != m or capacity.shape[0] != len(probability):
        raise ValueError("capacity dimensions must be scenarios × options")
    if not m or not d or np.any(~np.isfinite(capacity)) or np.any(capacity < 0):
        raise ValueError("finite nonnegative capacities and nonempty options/demand are required")
    if np.any(probability < 0) or probability.sum() <= 0:
        raise ValueError("scenario probabilities must be nonnegative with positive sum")
    if not 0 <= alpha < 1 or risk_lambda < 0 or budget < 0:
        raise ValueError("invalid risk/budget parameters")
    probability /= probability.sum()
    s = len(probability)
    need = demand.demand_kg.to_numpy(float)
    if np.any(~np.isfinite(need)) or np.any(need < 0) or (options.cost_CNY < 0).any() or (options.footprint_m2 <= 0).any():
        raise ValueError("demand, cost and footprint are invalid")
    if fixed_selection is not None:
        selected = set(map(str, fixed_selection))
        if selected.difference(options.option_id):
            raise ValueError("fixed selection contains unknown option IDs")
        mask = options.option_id.isin(selected).to_numpy()
        options = options.loc[mask].reset_index(drop=True)
        capacity = capacity[:, mask]
        m = len(options)
    cost = options.cost_CNY.to_numpy(float)
    area = options.footprint_m2.to_numpy(float)
    total_need = float(need.sum())
    node_index = {x: i for i, x in enumerate(demand.node_id)}
    option_index = {x: i for i, x in enumerate(options.option_id)}
    access = access.copy()
    access.candidate_id, access.node_id = access.candidate_id.astype(str), access.node_id.astype(str)
    access = access.drop_duplicates(["candidate_id", "node_id"])
    # Walking access depends on the site; at most one of its designs can be installed.
    site_groups = options.groupby("candidate_id", sort=False).indices
    site_ids = list(site_groups)
    site_index = {site: i for i, site in enumerate(site_ids)}
    edges = [(site_index[row.candidate_id], node_index[row.node_id], float(row.distance_m))
             for row in access.itertuples() if row.candidate_id in site_index and row.node_id in node_index]
    e = len(edges)
    # variable vector: site-design y[M], flow[S,E], unmet[S,D], eta, excess[S]
    flow0, unmet0, eta = m, m + s * e, m + s * e + s * d
    excess0, nvar = eta + 1, eta + 1 + s
    objective = np.zeros(nvar)
    lower, upper = np.zeros(nvar), np.full(nvar, np.inf)
    upper[:m] = 1
    upper[unmet0:eta] = np.tile(need, s)
    upper[eta:] = total_need
    integrality = np.zeros(nvar, dtype=np.uint8)
    if fixed_selection is None:
        integrality[:m] = 1
    else:
        lower[:m] = 1.
    if objective_mode == "service":
        objective[unmet0:eta] = np.repeat(probability, d)
        objective[eta] = risk_lambda
        objective[excess0:] = risk_lambda * probability / (1 - alpha)
        # Tiny deterministic cost tie-break cannot move one gram of primary benefit.
        objective[:m] = cost * 1e-4 / max(float(budget), 1.)
    elif objective_mode == "quantity":
        objective[:m] = -(1 + .001 * options.get("nominal_load_kg", pd.Series(1., index=options.index)).to_numpy(float))
    elif objective_mode == "solar":
        objective[:m] = -options.solar_score.to_numpy(float)
    elif objective_mode == "minimum_cost":
        objective[:m] = cost
    else:
        raise ValueError("unknown objective_mode")
    ri, ci, va, lb, ub = [], [], [], [], []

    def add(columns, coefficients, lo=-np.inf, hi=np.inf):
        r = len(lb)
        ri.extend([r] * len(columns)); ci.extend(columns); va.extend(coefficients)
        lb.append(lo); ub.append(hi)

    # Construction budget and common physical land constraint.
    add(list(range(m)), cost.tolist(), hi=float(budget))
    if land_budget_m2 is not None:
        add(list(range(m)), area.tolist(), hi=float(land_budget_m2))
    for group in site_groups.values():
        add(group.tolist(), [1.] * len(group), hi=1.)
    for a, b in conflicts:
        if str(a) in option_index and str(b) in option_index:
            add([option_index[str(a)], option_index[str(b)]], [1., 1.], hi=1.)
    site_edges = [[] for _ in site_ids]
    demand_edges = [[] for _ in range(d)]
    for j, (site, di, _) in enumerate(edges):
        site_edges[site].append(j)
        demand_edges[di].append(j)
    for scenario in range(s):
        for site, group in enumerate(site_groups.values()):
            columns = [flow0 + scenario * e + j for j in site_edges[site]] + group.tolist()
            add(columns, [1.] * len(site_edges[site]) + (-capacity[scenario, group]).tolist(), hi=0.)
        for di in range(d):
            columns = [flow0 + scenario * e + j for j in demand_edges[di]] + [unmet0 + scenario * d + di]
            add(columns, [1.] * len(columns), lo=float(need[di]), hi=float(need[di]))
        # excess_s >= sum_i unmet_si - eta
        add([unmet0 + scenario * d + di for di in range(d)] + [eta, excess0 + scenario],
            [1.] * d + [-1., -1.], hi=0.)
    if epsilon_expected_unmet is not None:
        add(list(range(unmet0, eta)), np.repeat(probability, d).tolist(),
            hi=float(epsilon_expected_unmet))
    matrix = coo_matrix((va, (ri, ci)), shape=(len(lb), nvar)).tocsc()
    solver_options = {"time_limit": float(time_limit_s), "mip_rel_gap": float(relative_gap),
                      "presolve": True, "disp": False}
    if solver_threads is not None:
        solver_options["threads"] = int(solver_threads)
    import warnings
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message=r"Unrecognized options detected: .*'threads'.*",
                                category=RuntimeWarning)
        result = milp(objective, integrality=integrality, bounds=Bounds(lower, upper),
                      constraints=LinearConstraint(matrix, np.asarray(lb), np.asarray(ub)), options=solver_options)
    if result.x is None:
        raise StageError(f"HiGHS 未找到可行方案（status={result.status}）：{result.message}")
    x = result.x
    ax = matrix @ x
    violation = max(float(np.max(np.maximum(np.asarray(lb) - ax, 0))),
                    float(np.max(np.maximum(ax - np.asarray(ub), 0))),
                    float(np.max(np.maximum(lower - x, 0))), float(np.max(np.maximum(x - upper, 0))))
    if violation > 2e-5 or (fixed_selection is None and np.max(abs(x[:m] - np.round(x[:m]))) > 1e-5):
        raise StageError(f"HiGHS 解的约束误差为 {violation:.3g}，不能作为安装方案保存。")
    selected = options.loc[x[:m] > .5, "option_id"].tolist()
    unmet = x[unmet0:eta].reshape(s, d)
    scenario_unmet = unmet.sum(axis=1)
    selected_sites = options.loc[x[:m] > .5].set_index("candidate_id").option_id.to_dict()
    node_ids = demand.node_id.tolist()
    allocations = []
    for scenario in range(s):
        for j, (site, di, distance) in enumerate(edges):
            kg = x[flow0 + scenario * e + j]
            if kg > 1e-7 and site_ids[site] in selected_sites:
                allocations.append({"scenario_index": scenario,
                                    "option_id": selected_sites[site_ids[site]],
                                    "candidate_id": site_ids[site],
                                    "node_id": node_ids[di],
                                    "served_kg": float(kg), "distance_m": distance})
    summary = {
        "solver": "scipy.optimize.milp / HiGHS", "solver_status": int(result.status),
        "solver_message": str(result.message), "optimal": int(result.status) == 0,
        "mip_gap": float(getattr(result, "mip_gap", 0) or 0),
        "constraint_max_violation": violation, "objective_mode": objective_mode,
        "total_demand_kg": total_need, "installed_count": len(selected),
        "cost_CNY": float(cost @ (x[:m] > .5)),
        "footprint_m2": float(area @ (x[:m] > .5)),
        "expected_unmet_kg": float(probability @ scenario_unmet),
        "expected_served_kg": float(total_need - probability @ scenario_unmet),
        "CVaR_unmet_kg": float(weighted_cvar(scenario_unmet, probability, alpha)),
        "alpha": alpha, "risk_lambda": risk_lambda,
        "full_service_probability": float(probability[scenario_unmet <= 1e-6].sum()),
        "variables": nvar, "constraints": len(lb), "budget_CNY": float(budget),
    }
    return {"selected_option_ids": selected, "summary": summary,
            "scenario_unmet_kg": scenario_unmet, "unmet_by_node": unmet,
            "allocations": pd.DataFrame(allocations, columns=["scenario_index", "option_id", "candidate_id", "node_id", "served_kg", "distance_m"])}


def _cost_value(costs, key, default=None):
    item = costs.get(key, default)
    if item is None:
        raise StageError("设施造价配置缺少 " + key)
    value = item.get("value") if isinstance(item, dict) else item
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise StageError("设施造价参数无效：" + key)
    return value


def design_cost(candidate, design, costs):
    """Bill of quantities; new canopy supports are counted separately from panels."""
    physics = _physics()
    geometry = physics.rack_geometry(candidate, design)
    area, rods = float(geometry["area_m2"]), float(geometry["rod_length_m"])
    length, width = float(geometry["length_m"]), float(geometry["width_m"])
    cover, openness = float(design.get("canopy_cover", 0)), float(design.get("side_openness", 1))
    roof_area = cover * area
    roof_support = (4 * float(design.get("height_m", 1.8)) + 2 * (length * cover + width) + 2 * width) if cover > 0 else 0.
    side_area = (1 - openness) * 2 * (length + width) * float(design.get("height_m", 1.8))
    components = {
        "rack_cost_CNY": rods * _cost_value(costs, "rack_CNY_per_m"),
        "base_cost_CNY": _cost_value(costs, "base_CNY_each", 0),
        "canopy_panel_cost_CNY": roof_area * _cost_value(costs, "canopy_CNY_per_m2"),
        "canopy_support_cost_CNY": roof_support * _cost_value(costs, "canopy_support_CNY_per_m"),
        "side_panel_cost_CNY": side_area * _cost_value(costs, "side_CNY_per_m2"),
        "fixed_site_cost_CNY": _cost_value(costs, "fixed_site_CNY", 0),
    }
    return {"cost_CNY": sum(components.values()), "rod_length_m": rods,
            "roof_area_m2": roof_area, "roof_support_length_m": roof_support,
            "side_area_m2": side_area, **components}


def _footprint(candidate, design):
    """Use the identical feasible oriented rectangle as the physical solver."""
    physics = _physics()
    geometry = physics.rack_geometry(candidate, design)
    polygon = physics.rack_footprint(candidate, design)
    return float(geometry["area_m2"]), polygon


def build_options(ctx, candidates, designs, costs):
    import pandas as pd
    physics = _physics()
    params = physics.load_params(ctx.out)
    rows, seen = [], set()
    for candidate in candidates.to_dict("records"):
        for d in designs:
            design = dict(d)
            area, polygon = _footprint(candidate, design)
            if area < float(_cfg(ctx, "minimum_installation_area_m2", 4)):
                continue
            design["footprint_m2"] = area
            geometry_key = tuple((k, float(design.get(k, 0))) for k in (
                "spacing_m", "orientation_deg", "canopy_cover", "solar_transmittance", "side_openness", "footprint_m2"))
            key = (str(candidate["candidate_id"]), geometry_key)
            if key in seen:
                continue
            seen.add(key)
            option_id = "option_" + hashlib.sha256(repr(key).encode()).hexdigest()[:20]
            bill = design_cost(candidate, design, costs)
            rows.append({"option_id": option_id, "candidate_id": str(candidate["candidate_id"]),
                         "patch_id": str(candidate["patch_id"]), "city": str(candidate["city"]),
                         "design_id": design["design_id"], "design_json": json.dumps(design, sort_keys=True),
                         "footprint_m2": area, "x": candidate["x"], "y": candidate["y"],
                         "footprint_radius_m": max(math.hypot(x - candidate["x"], y - candidate["y"])
                                                   for x, y in polygon.exterior.coords),
                         "footprint_wkb": polygon.wkb, "nominal_load_kg": physics.nominal_capacity(candidate, design, "cotton", params),
                         "solar_score": max(.001, float(candidate.get("sky_view_factor", .5))) * area,
                         **bill})
    if not rows:
        raise StageError("没有能够放入候选地块的实际设施方案，请检查候选空间几何。")
    return pd.DataFrame(rows)


def option_conflicts(options, separation_m=1.0):
    """Geometric rack-footprint clearance between different installation sites."""
    from shapely import wkb
    records = options.to_dict("records")
    geometries = [wkb.loads(r["footprint_wkb"]) for r in records]
    conflicts = []
    for i, a in enumerate(records):
        radius_a = a.get("footprint_radius_m", math.sqrt(a["footprint_m2"]))
        for j in range(i + 1, len(records)):
            b = records[j]
            if a["candidate_id"] == b["candidate_id"]:
                continue
            if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) > radius_a + b.get("footprint_radius_m", math.sqrt(b["footprint_m2"])) + separation_m:
                continue
            if geometries[i].distance(geometries[j]) < separation_m - 1e-8:
                conflicts.append((a["option_id"], b["option_id"]))
    return conflicts


def make_scenarios(windows, phase="design", cotton_share=.7):
    """Expand real historical windows by fabric and empirical regime frequencies."""
    import numpy as np
    import pandas as pd
    windows = windows.copy()
    partitions = temporal_partitions(windows)
    allowed = ["train", "validation"] if phase == "design" else ["test"]
    windows["partition"] = partitions
    windows = windows[windows.partition.isin(allowed)]
    if windows.empty:
        raise StageError("所需时间分区没有真实 72 h 气象场景：" + phase)
    if "scenario_weight" not in windows:
        raise StageError("天气窗口缺少真实历史频率 scenario_weight，请重新完成天气窗口索引。")
    rows = []
    split_years = {"train": 7, "validation": 1, "test": 2}
    for row in windows.to_dict("records"):
        for fabric, share in (("cotton", cotton_share), ("cotton_blend", 1 - cotton_share)):
            rows.append({"scenario_id": str(row["window_id"]) + "|" + fabric,
                         "window_id": str(row["window_id"]), "fabric": fabric,
                         "start_utc": row["start_utc"], "year": int(row["year"]),
                         "season": row["season"], "weather_type": row["weather_type"],
                         "partition": row["partition"], "phase": phase,
                         "probability": float(row["scenario_weight"]) * share * split_years[row["partition"]],
                         "represented_probability_mass": row.get("represented_probability_mass", np.nan)})
    result = pd.DataFrame(rows)
    result.probability /= result.probability.sum()
    result["scenario_index"] = np.arange(len(result))
    return result


def _capacity_feature_frames(ctx, candidates, options, scenarios):
    import pandas as pd
    from .analysisModels import DESIGN_COLUMNS
    physics = _physics()
    candidate_map = {str(r["candidate_id"]): r for r in candidates.to_dict("records")}
    params = physics.load_params(ctx.out)
    patch_id = str(options.iloc[0].patch_id)
    first_window = str(scenarios.iloc[0].window_id)
    first_fabric = scenarios.iloc[0].fabric
    first_weather = physics.load_weather_window(ctx, patch_id, first_window)
    design_columns = [*DESIGN_COLUMNS, "rod_length_m", "rack_rows"]
    sites = options.candidate_id.astype(str).tolist()
    nominal = {fabric: [] for fabric in scenarios.fabric.unique()}
    designs = {}
    geometry = []
    initial = {}
    for site, serialized in zip(sites, options.design_json):
        candidate = candidate_map[site]
        design = json.loads(serialized)
        row = physics.build_case_features(candidate, design, first_weather, first_fabric)
        geometry.append({key: row[key] for key in design_columns})
        if site not in initial:
            designs[site] = design
            initial[site] = row
        for fabric, loads in nominal.items():
            loads.append(physics.nominal_capacity(candidate, design, fabric, params))
    design_frame = pd.DataFrame(geometry)
    # The fitted geometry is fixed per option. Sky and weather vary per site/window.
    window_frames = {}
    for scenario in scenarios.itertuples(index=False):
        window = str(scenario.window_id)
        if window not in window_frames:
            if window == first_window:
                rows = initial
            else:
                weather = physics.load_weather_window(ctx, patch_id, window)
                rows = {site: physics.build_case_features(candidate_map[site], design, weather, scenario.fabric)
                        for site, design in designs.items()}
            window_frames[window] = pd.DataFrame.from_dict(rows, orient="index").drop(columns=design_columns + ["fabric_cotton"])
        site_frame = window_frames[window].loc[sites].reset_index(drop=True)
        frame = pd.concat([site_frame, design_frame], axis=1)
        frame["fabric_cotton"] = float(scenario.fabric == "cotton")
        frame["fabric"] = scenario.fabric
        frame["nominal_load_kg"] = nominal[scenario.fabric]
        yield frame


def predict_capacity_matrix(ctx, model, candidates, options, scenarios, progress=None):
    from concurrent.futures import ThreadPoolExecutor
    import numpy as np
    capacity = np.zeros((len(scenarios), len(options)))
    if scenarios.empty:
        return capacity
    frames = _capacity_feature_frames(ctx, candidates, options, scenarios)
    # Prepare the next CPU feature block while the GPU predicts the current scenario.
    with ThreadPoolExecutor(max_workers=1) as pool:
        next_frame = pool.submit(next, frames)
        for si in range(len(scenarios)):
            ctx.checkpoint()
            frame = next_frame.result()
            if si + 1 < len(scenarios):
                next_frame = pool.submit(next, frames)
            capacity[si] = model.predict(frame)
            if progress:
                progress((si + 1) / len(scenarios))
    return capacity


def add_solar_access_scores(ctx, candidates, options, scenarios):
    """The sunlight baseline uses ray-horizon access to real direct/diffuse sun."""
    import numpy as np
    import pandas as pd
    physics = _physics()
    scores = {str(c): 0. for c in candidates.candidate_id}
    weights = scenarios.groupby("window_id").probability.sum()
    candidate_rows = candidates.to_dict("records")
    for window_id, probability in weights.items():
        weather = physics.load_weather_window(ctx, str(options.iloc[0].patch_id), str(window_id)).iloc[:24]
        for candidate in candidate_rows:
            elevation, azimuth = physics.solar_position(pd.to_datetime(weather.time_utc, utc=True) + pd.Timedelta(minutes=30),
                                                       float(candidate["lat"]), float(candidate["lon"]))
            horizon = np.interp(azimuth, np.arange(72) * 5, physics._horizon(candidate), period=360)
            visible = (elevation > horizon) & (elevation > 0)
            tree_transmission, _, leaf_transmission = physics._tree_transmission(candidate, weather, elevation, azimuth)
            direct = weather.bhi_W_m2.to_numpy(float) * visible * tree_transmission
            effective_sky = float(candidate.get("sky_view_factor", .5)) - float(candidate.get("tree_sky_loss", 0)) * (1 - leaf_transmission)
            diffuse = weather.dhi_W_m2.to_numpy(float) * np.clip(effective_sky, 0, 1)
            scores[str(candidate["candidate_id"])] += float(probability) * float((direct + diffuse).sum()) / 1000
    options = options.copy()
    options["solar_access_kWh_m2_day"] = options.candidate_id.map(scores)
    options["solar_score"] = options.solar_access_kWh_m2_day * options.nominal_load_kg
    return options


def _nondominated_options(options, capacity):
    """Remove only same-site options dominated in cost, land and every scenario."""
    import numpy as np
    keep = np.ones(len(options), dtype=bool)
    baseline = options.design_id.to_numpy() == "baseline"
    orientations = np.array([json.loads(design).get("orientation_deg", 0) for design in options.design_json])
    costs, areas = options.cost_CNY.to_numpy(), options.footprint_m2.to_numpy()
    for group in options.groupby("candidate_id").indices.values():
        for i in group:
            if baseline[i]:
                continue  # retain the prescribed common baseline for comparisons
            eligible = ((group != i) & keep[group] & (orientations[group] == orientations[i]) &
                        (costs[group] <= costs[i] + 1e-8) & (areas[group] <= areas[i] + 1e-8))
            rivals = group[eligible]
            rival_capacity = capacity[:, rivals]
            reference = capacity[:, i, None]
            dominates = np.all(rival_capacity >= reference - 1e-10, axis=0)
            strict = (costs[rivals] < costs[i] - 1e-8) | np.any(rival_capacity > reference + 1e-8, axis=0)
            keep[i] = not np.any(dominates & strict)
    return options.loc[keep].reset_index(drop=True), capacity[:, keep]


def flag_frontier(frame):
    """Identify non-dominated cost/mean-deficit/tail-deficit points per patch."""
    import numpy as np
    frame = frame.copy()
    frame["pareto_nondominated"] = True
    for _, group in frame.groupby("patch_id"):
        values = group[["cost_CNY", "expected_unmet_kg", "CVaR_unmet_kg"]].to_numpy(float)
        for i, index in enumerate(group.index):
            dominates = np.all(values <= values[i] + 1e-7, axis=1) & np.any(values < values[i] - 1e-7, axis=1)
            frame.loc[index, "pareto_nondominated"] = not dominates.any()
    return frame


def _demand(ctx, patch_id, nodes, access):
    patch = nodes[nodes.patch_id.astype(str) == str(patch_id)].copy()
    patch["demand_kg"] = patch.population.clip(lower=0) * float(_cfg(ctx, "laundry_kg_per_person_day", .2))
    patch = patch[patch.demand_kg > 0]
    if patch.empty:
        raise StageError(f"示范样区 {patch_id} 没有正值人口需求节点。")
    edges = access[access.patch_id.astype(str) == str(patch_id)].copy()
    return compress_demand_nodes(patch, edges, float(_cfg(ctx, "walking_limit_m", 500)))


def _save_solution(ctx, result, options, scenarios, patch_id, budget, strategy, relative):
    import numpy as np
    import pandas as pd
    selected = options[options.option_id.isin(result["selected_option_ids"])].copy()
    selected["budget_CNY"], selected["strategy"], selected["patch_id"] = budget, strategy, patch_id
    _emit(ctx, selected, relative + "/selected_options.parquet")
    allocations = result["allocations"].merge(scenarios[["scenario_index", "scenario_id", "probability"]],
                                             on="scenario_index", how="left")
    _emit(ctx, allocations, relative + "/service_allocations.parquet")
    performance = scenarios.copy()
    performance["unmet_kg"] = result["scenario_unmet_kg"]
    performance["served_kg"] = result["summary"]["total_demand_kg"] - result["scenario_unmet_kg"]
    _emit(ctx, performance, relative + "/scenario_performance.parquet")
    summary = dict(result["summary"], patch_id=patch_id, budget_CNY=budget, strategy=strategy)
    if len(allocations) and allocations.served_kg.sum() > 0:
        weight = allocations.served_kg * allocations.probability
        summary["mean_service_walk_m"] = float(np.average(allocations.distance_m, weights=weight))
    else:
        summary["mean_service_walk_m"] = None
    _json(ctx, summary, relative + "/summary.json")
    return summary


def _solver_kwargs(ctx, conflicts, land_limit):
    return dict(alpha=float(_cfg(ctx, "cvar_alpha", .9)), conflicts=conflicts,
                land_budget_m2=land_limit, time_limit_s=float(_cfg(ctx, "milp_time_limit_s", 600)),
                relative_gap=float(_cfg(ctx, "milp_relative_gap", .01)))


def _prepare_design_patch(ctx, patch, candidates, nodes, access, windows, designs, costs,
                          model, signature, progress):
    import pandas as pd
    patch_id = str(patch.patch_id)
    folder = f"optimization/{patch_id}"
    local = candidates[candidates.patch_id.astype(str) == patch_id].copy()
    group_demand, group_access, mapping = _demand(ctx, patch_id, nodes, access)
    _emit(ctx, group_demand, folder + "/demand_groups.parquet")
    _emit(ctx, group_access, folder + "/group_access.parquet")
    _emit(ctx, mapping, folder + "/demand_group_mapping.parquet")
    scenarios = make_scenarios(windows[windows.patch_id.astype(str) == patch_id], "design",
                               float(_cfg(ctx, "cotton_share", .7)))
    _emit(ctx, scenarios, folder + "/design_scenarios.parquet")
    marker = ctx.out / folder / "capacity_complete.json"
    if (load_json(marker).get("signature") == signature and
            all((ctx.out / folder / f).exists() for f in ("options.parquet", "capacity_predictions.parquet"))):
        options = _records(ctx, folder + "/options.parquet")
        matrix = _records(ctx, folder + "/capacity_predictions.parquet").set_index("scenario_id")
        capacity = matrix.loc[scenarios.scenario_id, options.option_id].to_numpy(float)
    else:
        options = build_options(ctx, local, designs, costs)
        options = add_solar_access_scores(ctx, local, options, scenarios)
        capacity = predict_capacity_matrix(ctx, model, local, options, scenarios, progress)
        options, capacity = _nondominated_options(options, capacity)
        _emit(ctx, options, folder + "/options.parquet")
        matrix = pd.DataFrame(capacity, columns=options.option_id)
        matrix.insert(0, "scenario_id", scenarios.scenario_id.to_numpy())
        _emit(ctx, matrix, folder + "/capacity_predictions.parquet")
        atomic_json(marker, {"signature": signature})
    conflicts = option_conflicts(options, float(_cfg(ctx, "minimum_site_separation_m", 1.)))
    _emit(ctx, pd.DataFrame(conflicts, columns=["option_id_a", "option_id_b"]), folder + "/footprint_conflicts.parquet")
    land_limit = float(_cfg(ctx, "land_budget_m2", min(float(local.available_area_m2.sum()), 300.)))
    if not (options.design_id == "baseline").any():
        raise StageError(f"示范样区 {patch_id} 没有 baseline 可行方案。")
    progress(1.)
    return options, scenarios, group_demand, group_access, capacity, _solver_kwargs(ctx, conflicts, land_limit)


def _solve_design_job(inputs, budget, mode, risk):
    options, demand, access, capacity, probability, settings = inputs
    settings = dict(settings, solver_threads=1)
    if mode == "service":
        return solve_facility_milp(options, demand, access, capacity, probability, budget,
                                   risk_lambda=risk, **settings)
    mask = options.design_id == "baseline"
    primary = solve_facility_milp(options[mask].reset_index(drop=True), demand, access,
                                  capacity[:, mask.to_numpy()], probability, budget,
                                  risk_lambda=0, objective_mode=mode, **settings)
    result = solve_facility_milp(options, demand, access, capacity, probability, budget,
                                 risk_lambda=0, fixed_selection=primary["selected_option_ids"], **settings)
    result["summary"].update(selection_solver_status=primary["summary"]["solver_status"],
                             selection_mip_gap=primary["summary"]["mip_gap"])
    return result


def run_optimization(ctx):
    import pandas as pd
    from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, ThreadPoolExecutor, wait
    from .computePolicy import memory_limited_workers
    from .physics import _initialize_case_worker

    candidates = _candidate_frame(ctx)
    patches = _records(ctx, "clean/spatial/patches.parquet")
    nodes = _records(ctx, "clean/spatial/demand_nodes.parquet")
    access = _records(ctx, "clean/spatial/walk_access.parquet")
    windows = _records(ctx, "clean/weather/weather_windows.parquet")
    demonstrations = list(patches[patches.demo.astype(bool)].itertuples(index=False))
    if not demonstrations:
        raise StageError("样区索引没有 demo 示范样区。")
    designs = load_json(ctx.out / "models/design_options.json", [])
    costs = load_json(ctx.out / "clean/materials/facility_costs.json")
    if not designs or not costs:
        raise StageError("设计选项库或设施造价参数缺失。")
    model = load_deployed(ctx)
    budgets = [float(x) for x in _cfg(ctx, "budget_levels_CNY", [10000, 30000, 60000])]
    signature = hashlib.sha256(Path(__file__).read_bytes() + json.dumps({
        "models": load_json(ctx.out / "models/model_registry.json"), "designs": designs,
        "costs": costs, "config": ctx.config}, sort_keys=True, default=str).encode()).hexdigest()
    risk = float(_cfg(ctx, "cvar_weight", 1))
    weights = _cfg(ctx, "pareto_cvar_weights", [0, .25, .5, 1, 2, 4])
    strategies = [("quantity_first", "quantity", 0.), ("sun_first", "solar", 0.),
                  ("expected_service", "service", 0.), ("robust_joint", "service", risk)]
    runs_per_patch = len(budgets) * (len(strategies) + len(weights))
    jobs_per_patch = len(budgets) * (2 + len({0., risk, *map(float, weights)}))
    workers = memory_limited_workers(jobs_per_patch, 1536 * 1024**2)
    summaries, run_index, pareto = [], [], []
    capacity_state = [0.]
    def prepare(i, patch):
        def progress(f):
            capacity_state[0] = i + f
        progress(0.)
        ctx.checkpoint()
        return _prepare_design_patch(ctx, patch, candidates, nodes, access, windows, designs, costs,
                                     model, signature, progress)

    cpu = ProcessPoolExecutor(max_workers=workers, initializer=_initialize_case_worker)
    predictor = ThreadPoolExecutor(max_workers=1)
    try:
        prepared = {i: predictor.submit(prepare, i, patch) for i, patch in enumerate(demonstrations)}
        for pi, patch in enumerate(demonstrations):
            patch_id = str(patch.patch_id)
            folder = f"optimization/{patch_id}"
            strategy_rows, index_rows, points = {}, {}, {}
            def update():
                finished = len(strategy_rows) + len(points)
                predicted = capacity_state[0]
                pct = 100 * (.4 * predicted + .6 * (pi + finished / runs_per_patch)) / len(demonstrations)
                ctx.update(progress=pct, message=f"{patch.city} {patch_id}：方案与权衡点 {finished}/{runs_per_patch}；"
                           f"CPU 最多 {workers} 个并行求解；容量预测 {predicted:.1f}/{len(demonstrations)} 个片区")

            ready = prepared.pop(pi)
            while not ready.done():
                update()
                wait([ready], timeout=2.)
            options, scenarios, demand, edges, capacity, solver_kw = ready.result()
            columns = ["option_id", "candidate_id", "design_id", "cost_CNY", "footprint_m2",
                       "nominal_load_kg", "solar_score"]
            inputs = (options[columns], demand, edges, capacity, scenarios.probability.to_numpy(), solver_kw)
            pending_jobs = {}
            for budget in budgets:
                for strategy, mode, weight in strategies:
                    run_id = f"budget_{int(budget)}_{strategy}"
                    rel = folder + "/" + run_id
                    key = (budget, strategy)
                    index_rows[key] = dict(patch_id=patch_id, city=patch.city, budget_CNY=budget,
                                           strategy=strategy, run_id=run_id, relative_path=rel)
                    if (load_json(ctx.out / rel / "complete.json").get("signature") == signature and
                            all((ctx.out / rel / name).exists() for name in ("selected_options.parquet",
                                "service_allocations.parquet", "scenario_performance.parquet", "summary.json"))):
                        strategy_rows[key] = load_json(ctx.out / rel / "summary.json")
                    else:
                        pending_jobs.setdefault((budget, mode, weight), []).append(("strategy", strategy, rel))
                for weight in weights:
                    rel = folder + f"/pareto_batches/budget_{int(budget)}_risk_{weight}.json"
                    receipt = load_json(ctx.out / rel)
                    if receipt.get("signature") == signature:
                        points[budget, weight] = receipt["result"]
                    else:
                        pending_jobs.setdefault((budget, "service", float(weight)), []).append(("point", weight, rel))
            update()
            futures = {cpu.submit(_solve_design_job, inputs, *job): job for job in pending_jobs}
            while futures:
                done, _ = wait(futures, timeout=2., return_when=FIRST_COMPLETED)
                ctx.checkpoint()
                changed_strategy = False
                for future in done:
                    job = futures.pop(future)
                    budget = job[0]
                    result = future.result()
                    for kind, label, rel in pending_jobs[job]:
                        if kind == "strategy":
                            strategy_rows[budget, label] = _save_solution(
                                ctx, result, options, scenarios, patch_id, budget, label, rel)
                            atomic_json(ctx.out / rel / "complete.json", {"signature": signature})
                            changed_strategy = True
                        else:
                            point = dict(result["summary"], patch_id=patch_id, city=patch.city,
                                         pareto_cvar_weight=float(label),
                                         selected_option_ids="|".join(result["selected_option_ids"]))
                            points[budget, label] = point
                            atomic_json(ctx.out / rel, {"signature": signature, "result": point})
                if changed_strategy:
                    _emit(ctx, pd.DataFrame(summaries + [strategy_rows[k] for k in index_rows if k in strategy_rows]),
                          "optimization/strategy_comparison.parquet")
                    _emit(ctx, pd.DataFrame(run_index + [v for k, v in index_rows.items() if k in strategy_rows]),
                          "optimization/run_index.parquet")
                update()
            summaries.extend(strategy_rows[k] for k in index_rows)
            run_index.extend(index_rows.values())
            pareto.extend(points[budget, weight] for budget in budgets for weight in weights)
            _emit(ctx, flag_frontier(pd.DataFrame(pareto)), "optimization/cost_service_reliability_frontier.parquet")
            _emit(ctx, pd.DataFrame(summaries), "optimization/strategy_comparison.parquet")
            _emit(ctx, pd.DataFrame(run_index), "optimization/run_index.parquet")
    finally:
        predictor.shutdown(wait=True, cancel_futures=True)
        cpu.shutdown(wait=True, cancel_futures=True)
    _json(ctx, {"demonstration_patches": len(demonstrations), "run_count": len(run_index),
                "budget_levels_CNY": budgets, "alpha": _cfg(ctx, "cvar_alpha", .9),
                "laundry_demand_kg_person_day": _cfg(ctx, "laundry_kg_per_person_day", .2),
                "demand_basis": "WorldPop population × explicit laundry demand scenario",
                "weather_design_years": "2016-2023", "heldout_years": "2024-2025",
                "solver": "HiGHS mixed-integer linear programming",
                "land_budget_m2": _cfg(ctx, "land_budget_m2", 300),
                "decision_variables": ["site", "spacing", "orientation", "canopy_cover",
                    "solar_transmittance", "side_openness", "footprint", "walking_service_assignment"]},
          "optimization/experiment_summary.json")
    ctx.update(progress=100, message=f"{len(demonstrations)} 个示范样区的预算—设计—服务联合优化完成")


def _expand_allocations(allocations, mapping, original_access):
    """Recover original residential nodes from exact access-equivalence groups."""
    import pandas as pd
    if allocations.empty:
        return pd.DataFrame(columns=["scenario_index", "option_id", "candidate_id", "node_id", "served_kg", "distance_m"])
    expanded = allocations.rename(columns={"node_id": "group_id", "distance_m": "group_mean_distance_m"}).merge(mapping, on="group_id")
    expanded["served_kg"] *= expanded.demand_share
    original_access = original_access[["candidate_id", "node_id", "distance_m"]].copy()
    original_access.candidate_id, original_access.node_id = original_access.candidate_id.astype(str), original_access.node_id.astype(str)
    expanded = expanded.merge(original_access.drop_duplicates(["candidate_id", "node_id"]),
                              on=["candidate_id", "node_id"], how="left", validate="many_to_one")
    if expanded.distance_m.isna().any():
        raise StageError("服务分配回写到居民节点时发现不存在的步行连接。")
    return expanded


def _design_delta_shap(ctx, chosen, scenarios, candidate_map, params, cache,
                       physical_rows, weather_cache, physical_signature, checkpoints=None, baseline_progress=None):
    """Paired same-site attribution with separately recomputed physical effects.

    The reference tree remains LightGBM even if another model won the validation
    comparison. Its additive decomposition is explicitly a point-capacity
    explanation. Feasible network gains are calculated elsewhere by allocation.
    """
    import numpy as np
    import pandas as pd
    import shap
    from .e9Trajectories import compute_option
    physics = _physics()
    tree = Surrogate.load(ctx.out / "models/fitted/LightGBM_full")
    reference_design = dict(physics.default_designs()[0])
    base_features, design_features, meta = [], [], []
    reference_features = {}
    for option_index, option in enumerate(chosen.itertuples(), start=1):
        candidate = candidate_map[str(option.candidate_id)]
        design = json.loads(option.design_json)
        reference_id = "reference_baseline_" + str(option.candidate_id)
        compute_option(ctx, candidate, reference_design, reference_id, scenarios, weather_cache, params,
                       cache, physical_rows, checkpoints, physical_signature)
        for scenario in scenarios.itertuples():
            ctx.checkpoint()
            window = str(scenario.window_id)
            if window not in weather_cache:
                weather_cache[window] = physics.load_weather_window(ctx, str(option.patch_id), window)
            weather = weather_cache[window]
            key = (reference_id, str(scenario.scenario_id))
            if key not in reference_features:
                base = physics.build_case_features(candidate, reference_design, weather, str(scenario.fabric))
                base.update(fabric=str(scenario.fabric), nominal_load_kg=physics.nominal_capacity(candidate, reference_design, str(scenario.fabric), params))
                reference_features[key] = base
            proposed = physics.build_case_features(candidate, design, weather, str(scenario.fabric))
            proposed.update(fabric=str(scenario.fabric), nominal_load_kg=physics.nominal_capacity(candidate, design, str(scenario.fabric), params))
            base_features.append(reference_features[key]); design_features.append(proposed)
            actual = cache[(str(option.option_id), str(scenario.scenario_id))]
            meta.append({"patch_id": str(option.patch_id), "candidate_id": str(option.candidate_id),
                         "option_id": str(option.option_id), "scenario_id": str(scenario.scenario_id),
                         "probability": scenario.probability, "x": candidate["x"], "y": candidate["y"],
                         "lat": candidate.get("lat"), "lon": candidate.get("lon"),
                         "detailed_baseline_Q24_kg": cache[key]["Q24_kg"],
                         "detailed_design_Q24_kg": actual["Q24_kg"],
                         "physical_point_delta_Q24_kg": actual["Q24_kg"] - cache[key]["Q24_kg"],
                         "reference_tree": "LightGBM_full"})
        if baseline_progress is not None:
            baseline_progress(option_index)
    if not meta:
        return pd.DataFrame()
    baseline, _ = prepare_features(pd.DataFrame(base_features), tree.columns)
    proposed, _ = prepare_features(pd.DataFrame(design_features), tree.columns)
    xb, xp = tree.transformer.transform(baseline), tree.transformer.transform(proposed)
    explainer = shap.TreeExplainer(tree.estimator)
    sb = np.asarray(explainer(xb, check_additivity=False).values)
    sp = np.asarray(explainer(xp, check_additivity=False).values)
    metadata = pd.DataFrame(meta)
    metadata["baseline_tree_raw_prediction_kg"] = tree.estimator.predict(pd.DataFrame(xb, columns=tree.columns))
    metadata["design_tree_raw_prediction_kg"] = tree.estimator.predict(pd.DataFrame(xp, columns=tree.columns))
    rows = []
    for j, col in enumerate(tree.columns):
        piece = metadata.copy()
        piece["feature"] = col
        piece["baseline_feature_value"], piece["design_feature_value"] = baseline.iloc[:, j].to_numpy(), proposed.iloc[:, j].to_numpy()
        piece["baseline_SHAP_kg"], piece["design_SHAP_kg"] = sb[:, j], sp[:, j]
        piece["delta_SHAP_kg"] = sp[:, j] - sb[:, j]
        rows.append(piece)
    return pd.concat(rows, ignore_index=True)


def _merge_parquet_batches(ctx, paths, relative):
    """Stream many Figure-source batches without holding a province in memory."""
    import pyarrow.parquet as pq
    destination = ctx.out / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(".parquet.part")
    writer, schema = None, None
    try:
        for path in paths:
            for batch in pq.ParquetFile(path).iter_batches(batch_size=32768):
                ctx.checkpoint()
                import pyarrow as pa
                table = pa.Table.from_batches([batch])
                if writer is None:
                    schema = table.schema
                    writer = pq.ParquetWriter(temporary, schema, compression="zstd")
                writer.write_table(table.cast(schema))
    finally:
        if writer is not None:
            writer.close()
    if writer is None:
        raise StageError("配对特征贡献没有生成可合并批次。")
    temporary.replace(destination)
    ctx.artifact(destination)


def run_optimized_verification(ctx):
    from .e9DirectionPool import VerificationDirections
    with VerificationDirections(ctx) as directions:
        return _verify_optimized(ctx, directions)


def _verify_optimized(ctx, directions):
    import numpy as np
    import pandas as pd
    from .e9Trajectories import compute_option
    physics = _physics()
    candidates = _candidate_frame(ctx)
    candidate_map = {str(r["candidate_id"]): r for r in candidates.to_dict("records")}
    windows = _records(ctx, "clean/weather/weather_windows.parquet")
    original_access = _records(ctx, "clean/spatial/walk_access.parquet")
    index = _records(ctx, "optimization/run_index.parquet")
    params = physics.load_params(ctx.out)
    fingerprint = hashlib.sha256(json.dumps(params, sort_keys=True, default=str).encode())
    fingerprint.update(Path(physics.__file__).read_bytes())
    geometry_file = ctx.out / "physics/candidate_geometry.parquet"
    if geometry_file.exists():
        fingerprint.update(geometry_file.read_bytes())
    physical_signature = fingerprint.hexdigest()
    from .verificationCheckpoints import VerificationCheckpoints
    checkpoints = VerificationCheckpoints(ctx, physical_signature)
    physical_rows = checkpoints.rows
    cache = {(r["option_id"], r["scenario_id"]): r for r in physical_rows}
    summaries, scenario_rows, discrepancies, demand_sensitivity, attribution_paths, attribution_maps, selection_rows = [], [], [], [], [], [], []
    deployed = load_deployed(ctx)
    from .verificationReplay import CompletedPatches, attribution_map
    completed = CompletedPatches(ctx)
    patch_runs = list(index.groupby("patch_id", sort=True))
    prepared = {}

    def prepare_patch(position):
        if position >= len(patch_runs) or position in prepared:
            return
        patch_id, runs = patch_runs[position]
        patch_id = str(patch_id)
        options = _records(ctx, f"optimization/{patch_id}/options.parquet")
        scenarios = make_scenarios(windows[windows.patch_id.astype(str) == patch_id], "test",
                                   float(_cfg(ctx, "cotton_share", .7)))
        selected_all = set()
        selections = []
        for run in runs.itertuples():
            selected = _records(ctx, run.relative_path + "/selected_options.parquet")
            selected_all.update(selected.option_id.astype(str))
            selections.extend({"patch_id": patch_id, "option_id": str(option_id),
                                   "budget_CNY": run.budget_CNY, "strategy": run.strategy}
                                  for option_id in selected.option_id)
        chosen = options[options.option_id.isin(selected_all)].reset_index(drop=True)
        if chosen.empty:
            # The all-unmet solution remains a real feasible result at tiny budgets.
            chosen = options.iloc[0:1].copy().reset_index(drop=True)
        weather_cache = {}
        directions.prepare(chosen, scenarios, candidate_map, params, cache, weather_cache)
        prepared[position] = chosen, scenarios, selections, weather_cache

    for pi, (patch_id, runs) in enumerate(patch_runs):
        ctx.checkpoint()
        patch_id = str(patch_id)
        prepare_patch(pi)
        # As current bearings finish, workers can start the next patch during trajectory output and service assignment.
        prepare_patch(pi + 1)
        chosen, scenarios, selections, weather_cache = prepared.pop(pi)
        selection_rows.extend(selections)
        recovered = completed.recover(patch_id, runs, chosen, scenarios, cache, _cfg(ctx, "demand_multipliers", [.5, 1., 1.5]))
        if recovered is not None:
            patch_summaries, patch_scenarios, sensitivity, errors, delta_path, delta_map = recovered
            summaries.extend(patch_summaries)
            scenario_rows.extend(patch_scenarios)
            demand_sensitivity.extend(sensitivity)
            discrepancies.extend(errors)
            attribution_paths.append(delta_path)
            attribution_maps.append(delta_map)
            directions.release(patch_id)
            ctx.update(progress=100 * (pi + 1) / len(patch_runs), message=f"{patch_id} 已恢复完整物理复算与居民服务验证")
            continue
        folder = f"optimization/{patch_id}"
        groups = _records(ctx, folder + "/demand_groups.parquet")
        group_access = _records(ctx, folder + "/group_access.parquet")
        mapping = _records(ctx, folder + "/demand_group_mapping.parquet")
        conflict_frame = _records(ctx, folder + "/footprint_conflicts.parquet")
        conflicts = list(conflict_frame.itertuples(index=False, name=None))
        local = candidates[candidates.patch_id.astype(str) == patch_id]
        prediction = predict_capacity_matrix(ctx, deployed, local, chosen, scenarios)
        capacity = np.zeros((len(scenarios), len(chosen)))
        for oi, option in chosen.iterrows():
            candidate = candidate_map[str(option.candidate_id)]
            design = json.loads(option.design_json)
            compute_option(ctx, candidate, design, str(option.option_id), scenarios, weather_cache, params,
                           cache, physical_rows, checkpoints, physical_signature, prediction[:, oi])
            for si, scenario in scenarios.iterrows():
                ctx.checkpoint()
                key = (str(option.option_id), str(scenario.scenario_id))
                capacity[si, oi] = float(cache[key]["Q24_kg"])
                discrepancies.append({"patch_id": patch_id, "option_id": option.option_id,
                                      "scenario_id": scenario.scenario_id,
                                      "predicted_Q24_kg": prediction[si, oi],
                                      "detailed_Q24_kg": capacity[si, oi],
                                      "prediction_error_kg": prediction[si, oi] - capacity[si, oi]})
            ctx.update(progress=100 * (pi + .65 * (oi + 1) / len(chosen)) / index.patch_id.nunique(),
                       message=f"{patch_id} 真实物理复算：{oi + 1}/{len(chosen)} 个联合最优与基准设施")
        checkpoints.flush()
        _emit(ctx, scenarios, f"verification/{patch_id}/heldout_scenarios.parquet")
        def baseline_progress(completed):
            ctx.update(progress=100 * (pi + .65 + .27 * completed / len(chosen)) / index.patch_id.nunique(),
                       message=f"{patch_id} 同址基准物理复算与归因：{completed}/{len(chosen)} 个设施")
        delta = _design_delta_shap(ctx, chosen, scenarios, candidate_map, params,
                                  cache, physical_rows, weather_cache, physical_signature, checkpoints, baseline_progress)
        attribution_paths.append(_emit(ctx, delta, f"verification/{patch_id}/design_delta_shap.parquet"))
        attribution_maps.append(attribution_map(delta))
        del delta
        checkpoints.publish()
        p = scenarios.probability.to_numpy()
        # Adverse cases defined using observed forcing, before inspecting outcome.
        rain = scenarios.weather_type.astype(str).str.contains("雨|rain|precip", case=False, regex=True)
        low_solar = scenarios.weather_type.astype(str).str.contains("低|low|overcast", case=False, regex=True)
        adverse = (rain | low_solar).to_numpy()
        for ri, run in enumerate(runs.itertuples()):
            ctx.checkpoint()
            selected = _records(ctx, run.relative_path + "/selected_options.parquet").option_id.astype(str).tolist()
            solver_kw = _solver_kwargs(ctx, conflicts, float(_cfg(ctx, "land_budget_m2", 300)))
            result = solve_facility_milp(chosen, groups, group_access, capacity, p, float(run.budget_CNY),
                                        risk_lambda=0, fixed_selection=selected, **solver_kw)
            summary = dict(result["summary"], patch_id=patch_id, city=run.city,
                           strategy=run.strategy, evaluation="heldout_2024_2025_detailed_physics")
            losses = result["scenario_unmet_kg"]
            if adverse.any() and p[adverse].sum() > 0:
                ap = p[adverse] / p[adverse].sum()
                summary["adverse_expected_unmet_kg"] = float(ap @ losses[adverse])
                summary["adverse_CVaR_unmet_kg"] = weighted_cvar(losses[adverse], ap, float(_cfg(ctx, "cvar_alpha", .9)))
                summary["adverse_probability_mass"] = float(p[adverse].sum())
            else:
                summary["adverse_expected_unmet_kg"] = None
                summary["adverse_CVaR_unmet_kg"] = None
                summary["adverse_probability_mass"] = 0.
            expanded = _expand_allocations(result["allocations"], mapping,
                                           original_access[original_access.patch_id.astype(str) == patch_id])
            expanded = expanded.merge(scenarios[["scenario_index", "scenario_id", "probability"]],
                                      on="scenario_index", how="left")
            if len(expanded) and expanded.served_kg.sum() > 0:
                summary["mean_service_walk_m"] = float(np.average(expanded.distance_m,
                    weights=expanded.served_kg * expanded.probability))
            _emit(ctx, expanded, f"verification/{patch_id}/{run.run_id}_resident_allocation.parquet")
            # Demand uncertainty changes service assignment only, never physical labels.
            for factor in _cfg(ctx, "demand_multipliers", [.5, 1., 1.5]):
                shifted = groups.copy()
                shifted["demand_kg"] *= float(factor)
                shifted_result = result if factor == 1 else solve_facility_milp(
                    chosen, shifted, group_access, capacity, p, float(run.budget_CNY),
                    risk_lambda=0, fixed_selection=selected, **solver_kw)
                demand_sensitivity.append(dict(shifted_result["summary"], patch_id=patch_id,
                    strategy=run.strategy, demand_multiplier=float(factor),
                    demand_kg_person_day=float(_cfg(ctx, "laundry_kg_per_person_day", .2)) * float(factor)))
            summaries.append(summary)
            for si, scenario in scenarios.iterrows():
                scenario_rows.append({"patch_id": patch_id, "city": run.city,
                                      "budget_CNY": run.budget_CNY, "strategy": run.strategy,
                                      "scenario_id": scenario.scenario_id, "probability": p[si],
                                      "weather_type": scenario.weather_type, "fabric": scenario.fabric,
                                      "served_kg": summary["total_demand_kg"] - losses[si],
                                      "unmet_kg": losses[si], "adverse": bool(adverse[si])})
            _emit(ctx, pd.DataFrame(summaries), "verification/strategy_comparison.parquet")
            _emit(ctx, pd.DataFrame(scenario_rows), "verification/scenario_performance.parquet")
            _emit(ctx, pd.DataFrame(demand_sensitivity), "verification/demand_sensitivity.parquet")
            ctx.update(progress=100 * (pi + .92 + .08 * (ri + 1) / len(runs)) / index.patch_id.nunique(),
                       message=f"{patch_id} 居民服务与需求验证：{ri + 1}/{len(runs)} 个方案")
        directions.release(patch_id)
    _emit(ctx, pd.DataFrame(discrepancies), "verification/surrogate_vs_detailed.parquet")
    final = pd.DataFrame(summaries)
    # Pair each optimized strategy with its same-patch, same-budget quantity baseline.
    baseline = final[final.strategy == "quantity_first"][["patch_id", "budget_CNY", "expected_served_kg", "CVaR_unmet_kg"]]
    benefits = final.merge(baseline, on=["patch_id", "budget_CNY"], suffixes=("", "_quantity_baseline"))
    benefits["net_service_gain_kg"] = benefits.expected_served_kg - benefits.expected_served_kg_quantity_baseline
    benefits["tail_unmet_reduction_kg"] = benefits.CVaR_unmet_kg_quantity_baseline - benefits.CVaR_unmet_kg
    _emit(ctx, benefits, "verification/network_service_benefits.parquet")
    if attribution_paths:
        _merge_parquet_batches(ctx, attribution_paths, "verification/design_delta_shap.parquet")
        grouped = pd.concat(attribution_maps, ignore_index=True)
        selected_map = pd.DataFrame(selection_rows, columns=["patch_id", "option_id", "budget_CNY", "strategy"])
        grouped = grouped.merge(selected_map, on=["patch_id", "option_id"], how="inner")
        grouped = grouped.merge(benefits[["patch_id", "budget_CNY", "strategy", "net_service_gain_kg"]],
                                on=["patch_id", "budget_CNY", "strategy"], how="left")
        grouped = grouped.rename(columns={"net_service_gain_kg": "whole_plan_network_service_gain_kg"})
        _emit(ctx, grouped, "verification/design_delta_shap_maps.parquet")
    _json(ctx, {"physical_cases_recalculated": len(physical_rows), "strategy_runs": len(summaries),
                "evaluation_years": [2024, 2025], "detailed": True,
                "service_assignment_reoptimized_after_physics": True,
                "network_gain_basis": "difference in physically recomputed feasible allocations",
                "delta_SHAP_basis": "same-site baseline vs design, reference LightGBM tree; point capacity attribution",
                "weather_scenarios": "historical frequency weighted heldout 72 h windows",
                "alpha": _cfg(ctx, "cvar_alpha", .9)}, "verification/experiment_summary.json")
    ctx.update(progress=100, message="详细物理复算、居民服务重新分配与网络净收益验证完成")


def register_steps():
    return [
        {"id": "optimize_designs", "title": "E8 预算约束与 CVaR 鲁棒联合优化", "phase": "stage2",
         "handler": run_optimization, "depends": ["model_train", "model_robustness", "physics_detailed", "prep_costs"],
         "outputs": ["optimization/run_index.parquet", "optimization/strategy_comparison.parquet",
                     "optimization/cost_service_reliability_frontier.parquet"]},
        {"id": "verify_optimized", "title": "E9 最优方案物理复算与服务净收益", "phase": "stage2",
         "handler": run_optimized_verification, "depends": ["optimize_designs"],
         "outputs": ["verification/experiment_summary.json", "verification/network_service_benefits.parquet"]},
    ]
