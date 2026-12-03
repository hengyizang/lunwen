#!/usr/bin/env python3
"""
mat_to_pt_v2_fixed.py — mat_to_pt_v2.py 的非理想兼容版 (drop-in 替换)

═══ 为什么需要这个修订版 ═══
  原 mat_to_pt_v2.py 的 _basic_checks 有两条按【理想/mild 数据】校准的硬断言:
      assert np.all(np.abs(X_ref)  < 5)
      assert np.all(np.abs(X_diag) < 5)
  以及 physics_residual_check 里的 `assert worst < 5`。
  强饱和 / 全开非理想变体 (matlab_data_v2_full_sat / matlab_data_v2_full) 会:
    · i_d 在极少数最激进扰动窗口顶到 ~5.17 pu (3000 窗口里 ~4 个, 0.0121% 时间点)
      —— 物理上合理 (饱和降 L_d → 开环电流过冲), 不是 bug;
    · 物理残差用常参数 (标称 L) 计算时飙到 mean≈8 / p90≈15 / worst≈62
      —— 这是【饱和破坏常参数 d-q 假设】的预期结果, 正是这批数据要测的东西。
  原脚本在这两步直接 AssertionError 中断, 导致 full_sat / full 无法转换。

═══ 本版的修法 (诚实, 不裁剪数据, 不回炉) ═══
  把"硬中断"改成【分层检查】:
    · 真·损坏 → 永远硬失败:  NaN/Inf、形状错、y 越界 [0,1]、motor 分组错、|X| >= HARD_CEIL(50)
    · 轻微越界 (max_abs < |X| < HARD_CEIL) → 报告超界比例 (点/窗口) 后:
         默认 = 失败并提示加 --relax;  --relax = 仅告警, 继续转换
    · 物理残差 → 报告 mean/p50/p90/worst; 仅当 worst >= --max-residual 才失败
         (理想默认 5; --relax 把上限抬到极大, 即"只报告不拦")
  → 干净变体仍享严格 sanity (能抓真 bug); 非理想变体可转换且如实记录退化。

═══ 输出文件名 (重要的接口统一) ═══
  默认【去掉 _v2 后缀】写出:  train_v2.mat -> train.pt,  test_id_v2.mat -> test_id.pt ...
  原因: 项目里两条数据加载路径口径不同 ——
    · fair_retrain_eval.load_pt 能认 _v2 / 无后缀 (灵活);
    · 竞品走 data_adapter.load_matlab_split, 只认【无后缀】(train.pt/val.pt/test_id.pt...)。
  统一成无后缀, 两条路径都能读; fair_retrain_eval 用 --suffix "" 即可。
  若想保留 _v2 名 (旧约定), 加 --keep-split-names。

用法:
  # 干净变体 (严格 sanity):
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2        --out-dir pt_kit/ideal
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2_noise  --out-dir pt_kit/noise
  # 非理想变体 (放宽, 如实报告退化):
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2_full_sat --out-dir pt_kit/full_sat --relax
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2_full     --out-dir pt_kit/full     --relax
  # 只校验不写盘 (无需 torch):
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2_full --check-only --relax
  # 单独转耦合桶:
  python mat_to_pt_v2_fixed.py --data-dir matlab_data_v2 --splits test_coupled_v2 --out-dir pt_kit/ideal
"""
from __future__ import annotations

import argparse
import os
import sys

import h5py
import numpy as np

# --- Constants mirrored from constants.m (round-trip physics check) ---
U_BASE = 50.0
I_BASE = 10.0
P_POLES = 4
OMEGA_BASE = 1500 * P_POLES * 2 * np.pi / 60.0
DT = 1.0 / 10000.0

CHANNELS = ["u_d", "u_q", "i_d", "i_q", "omega_e"]
DEFAULT_SPLITS = ["train_v2", "val_v2", "test_id_v2", "test_ood_mid_v2",
                  "test_ood_far_v2", "test_ood_xtm_v2", "test_ood_ext_v2"]
MOTOR_FIELDS = ["R_s", "L_d", "L_q", "psi_f"]
ALL_DISTURBANCES = ["speed_step", "speed_ramp", "load_step", "load_ramp", "voltage_step"]

HARD_CEIL = 50.0  # |X| 超过这个一定是单位错/损坏, 任何模式都硬失败


# ───────────────────────── .mat (v7.3) 读取 (与原脚本一致) ─────────────────────────
def _read_ndarray(f: h5py.File, name: str) -> np.ndarray:
    arr = f[name][()]
    return np.ascontiguousarray(arr.T)


def _read_struct_array(f: h5py.File, name: str, fields) -> dict:
    grp = f[name]
    out = {}
    for fld in fields:
        refs = np.asarray(grp[fld]).ravel()
        vals = np.empty(refs.shape[0], dtype=np.float64)
        for i, r in enumerate(refs):
            vals[i] = np.asarray(f[r]).ravel()[0]
        out[fld] = vals
    return out


def _read_cell_strings(f: h5py.File, name: str) -> list:
    refs = np.asarray(f[name]).ravel()
    out = []
    for r in refs:
        codes = np.asarray(f[r]).ravel()
        out.append("".join(chr(int(c)) for c in codes))
    return out


def _read_motor_id(f: h5py.File, name: str = "motor_id") -> np.ndarray:
    arr = np.asarray(f[name][()]).ravel()
    return arr.astype(np.int64)


def load_mat_v73(path: str) -> dict:
    with h5py.File(path, "r") as f:
        for key in ("X_ref", "X_diag", "y"):
            if key not in f:
                raise KeyError(f"{path}: missing variable '{key}'. v7.3 dataset?")
        data = {
            "X_ref": _read_ndarray(f, "X_ref").astype(np.float32),
            "X_diag": _read_ndarray(f, "X_diag").astype(np.float32),
            "y": _read_ndarray(f, "y").astype(np.float32),
            "motor_params": _read_struct_array(f, "motor_params", MOTOR_FIELDS),
            "disturbance_type": _read_cell_strings(f, "disturbance_type"),
        }
        if "motor_id" in f:
            data["motor_id"] = _read_motor_id(f, "motor_id")
        else:
            raise KeyError(f"{path}: missing 'motor_id' -- v2 dataset? (use mat_to_pt.py for v1)")
    return data


# ───────────────────────── 分层检查 (本版核心改动) ─────────────────────────
def _range_report(X: np.ndarray, key: str) -> str:
    """返回 X 的逐通道范围 + 超界统计字符串 (诊断用)."""
    amax = float(np.abs(X).max())
    over = np.abs(X) > 5.0
    frac = float(over.mean()) * 100
    wins = float(np.any(over.reshape(X.shape[0], -1), axis=1).mean()) * 100
    worst_ch = CHANNELS[int(np.argmax([np.abs(X[:, :, c]).max() for c in range(X.shape[2])]))]
    return (f"{key}: max|.|={amax:.3f} (worst ch={worst_ch}), "
            f">|5|: {frac:.4f}% points / {wins:.2f}% windows")


def _basic_checks(data: dict, path: str, max_abs: float, relax: bool) -> int:
    """分层检查. 返回 N. 真损坏永远硬失败; 轻微越界按 relax 决定告警/失败."""
    n = data["X_ref"].shape[0]
    # --- 硬性结构检查 (任何模式都必须过) ---
    assert data["X_ref"].shape == (n, 300, 5), f"{path}: X_ref shape {data['X_ref'].shape}"
    assert data["X_diag"].shape == (n, 300, 5), f"{path}: X_diag shape {data['X_diag'].shape}"
    assert data["y"].shape == (n, 2), f"{path}: y shape {data['y'].shape}"
    assert len(data["disturbance_type"]) == n, f"{path}: disturbance_type len mismatch"
    for fld in MOTOR_FIELDS:
        assert data["motor_params"][fld].shape == (n,), f"{path}: motor_params[{fld}] shape"
    mid = data["motor_id"]
    assert mid.shape == (n,), f"{path}: motor_id shape {mid.shape}"
    assert n % 5 == 0, f"{path}: N={n} not a multiple of 5 (motor grouping)"
    um, counts = np.unique(mid, return_counts=True)
    assert np.all(counts == 5), f"{path}: not all motors have exactly 5 windows"
    for m in um[:min(len(um), 50)]:
        idx = np.where(mid == m)[0]
        for fld in MOTOR_FIELDS:
            v = data["motor_params"][fld][idx]
            assert np.all(v == v[0]), f"{path}: motor {m} param {fld} not constant"
    assert np.all((data["y"] >= 0) & (data["y"] <= 1)), f"{path}: y not in [0,1]"

    # --- 范围检查 (分层: NaN/Inf 与 >=HARD_CEIL 硬失败; max_abs~HARD_CEIL 之间按 relax) ---
    for key in ("X_ref", "X_diag"):
        X = data[key]
        if not np.all(np.isfinite(X)):
            raise AssertionError(f"{path}: {key} contains NaN/Inf (corruption)")
        amax = float(np.abs(X).max())
        if amax >= HARD_CEIL:
            raise AssertionError(
                f"{path}: {key} |.|max={amax:.2f} >= {HARD_CEIL} "
                f"-> almost certainly a unit/scaling bug, NOT relaxable. Check generation.")
        if amax > max_abs:
            rep = _range_report(X, key)
            if relax:
                print(f"  [warn] {rep}  -> tolerated (--relax); physical saturation overshoot expected")
            else:
                raise AssertionError(
                    f"{path}: {rep}  -> exceeds ±{max_abs}. "
                    f"For nonideal (sat/full) variants this is expected; re-run with --relax.")
    return n


def physics_residual_check(data: dict, max_residual: float, n_samples: int = 8, rng=None):
    """报告物理残差统计 (nominal-L). 仅当 worst >= max_residual 才失败."""
    if rng is None:
        rng = np.random.default_rng(0)
    n = data["X_ref"].shape[0]
    mp = data["motor_params"]
    vals = []
    print(f"  Physics residual (X_ref, nominal-L) on {n_samples} samples:")
    for _ in range(n_samples):
        idx = int(rng.integers(n))
        s = data["X_ref"][idx]
        u_d = s[:, 0] * U_BASE; u_q = s[:, 1] * U_BASE
        i_d = s[:, 2] * I_BASE; i_q = s[:, 3] * I_BASE
        we = s[:, 4] * OMEGA_BASE
        R_s, L_d, L_q, psi_f = (float(mp[k][idx]) for k in MOTOR_FIELDS)
        di_d = (i_d[2:] - i_d[:-2]) / (2 * DT)
        di_q = (i_q[2:] - i_q[:-2]) / (2 * DT)
        r_d = u_d[1:-1] - R_s * i_d[1:-1] - L_d * di_d + we[1:-1] * L_q * i_q[1:-1]
        r_q = (u_q[1:-1] - R_s * i_q[1:-1] - L_q * di_q
               - we[1:-1] * L_d * i_d[1:-1] - we[1:-1] * psi_f)
        mrd, mrq = float(np.mean(np.abs(r_d))), float(np.mean(np.abs(r_q)))
        vals.append(max(mrd, mrq))
    vals = np.array(vals)
    worst = float(vals.max())
    print("    mean=%.3f  p50=%.3f  p90=%.3f  worst=%.3f"
          % (vals.mean(), np.percentile(vals, 50), np.percentile(vals, 90), worst))
    if worst >= max_residual:
        raise AssertionError(
            f"physics residual worst={worst:.3f} >= max_residual={max_residual:.1f}. "
            f"For sat/full this is expected (constant-L assumption broken); raise --max-residual "
            f"or use --relax.")
    status = "OK" if worst < 5 else "ELEVATED (expected for nonideal; reported, not failed)"
    print(f"  worst mean residual = {worst:.3f} (limit {max_residual:.0f}) -> {status}")
    return worst


def to_torch_payload(data: dict, split: str, src: str):
    import torch
    return {
        "X_ref": torch.from_numpy(data["X_ref"]),
        "X_diag": torch.from_numpy(data["X_diag"]),
        "y": torch.from_numpy(data["y"]),
        "motor_id": torch.from_numpy(data["motor_id"]),
        "motor_params": {k: torch.from_numpy(data["motor_params"][k].astype(np.float32))
                         for k in MOTOR_FIELDS},
        "disturbance_type": list(data["disturbance_type"]),
        "meta": {
            "channels": CHANNELS, "U_base": U_BASE, "I_base": I_BASE,
            "omega_base": OMEGA_BASE, "dt": DT, "split": split,
            "source_file": os.path.basename(src),
            "n_motors": int(np.unique(data["motor_id"]).size),
            "note": "per-unit; motor_params are ground truth -- do not feed the network; "
                    "motor_id ties each motor's 5 windows for joint integral-LS",
        },
    }


def _out_name(split: str, keep: bool) -> str:
    """默认去掉 _v2 后缀写出 (兼容 data_adapter); keep=True 保留原名."""
    if keep:
        return f"{split}.pt"
    base = split[:-3] if split.endswith("_v2") else split
    return f"{base}.pt"


def convert_split(split, data_dir, out_dir, verify, check_only,
                  max_abs, max_residual, relax, keep_names):
    src = os.path.join(data_dir, f"{split}.mat")
    if not os.path.isfile(src):
        print(f"[skip] {src} not found")
        return
    print(f"\n=== {split} ===")
    data = load_mat_v73(src)
    n = _basic_checks(data, src, max_abs=max_abs, relax=relax)
    n_motor = int(np.unique(data["motor_id"]).size)
    print(f"  loaded N={n}  n_motor={n_motor}  X_ref{data['X_ref'].shape}  dtype={data['X_ref'].dtype}")
    print("  X_diag mean=%.3f std=%.3f | heavy-fault ratio=%.3f"
          % (data["X_diag"].mean(), data["X_diag"].std(),
             float(np.mean((data["y"][:, 0] > 0.5) | (data["y"][:, 1] > 0.5)))))
    print("  " + _range_report(data["X_ref"], "X_ref"))
    counts = {k: data["disturbance_type"].count(k) for k in ALL_DISTURBANCES}
    print(f"  disturbance: {counts}")
    if verify:
        physics_residual_check(data, max_residual=max_residual)

    if check_only:
        print("  [check-only] no .pt written")
        return

    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, _out_name(split, keep_names))
    import torch
    torch.save(to_torch_payload(data, split, src), out)
    size_mb = os.path.getsize(out) / 1024 / 1024
    print(f"  wrote {out} ({size_mb:.2f} MB)")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Convert v7.3 v2 PMSM .mat -> .pt (nonideal-tolerant)")
    ap.add_argument("--data-dir", default="matlab_data_v2")
    ap.add_argument("--out-dir", default="pt_data_v2")
    ap.add_argument("--splits", nargs="*", default=DEFAULT_SPLITS)
    ap.add_argument("--no-verify", action="store_true", help="skip physics-residual check")
    ap.add_argument("--check-only", action="store_true", help="validate only, no .pt (no torch needed)")
    ap.add_argument("--max-abs", type=float, default=5.0,
                    help="per-unit range soft limit; |X| over this warns(--relax)/fails")
    ap.add_argument("--max-residual", type=float, default=5.0,
                    help="hard ceiling for physics residual; raised automatically by --relax")
    ap.add_argument("--relax", action="store_true",
                    help="tolerate range overshoot & elevated residual (for sat/full variants)")
    ap.add_argument("--keep-split-names", action="store_true",
                    help="keep _v2 in output names (default strips it -> train.pt etc.)")
    args = ap.parse_args(argv)

    max_residual = args.max_residual
    if args.relax and max_residual <= 5.0:
        max_residual = 1e9  # relax => residual is report-only

    if not args.check_only:
        try:
            import torch  # noqa: F401
        except ImportError:
            print("ERROR: PyTorch not installed. Install it, or use --check-only.", file=sys.stderr)
            return 2

    for split in args.splits:
        convert_split(split, args.data_dir, args.out_dir,
                      verify=not args.no_verify, check_only=args.check_only,
                      max_abs=args.max_abs, max_residual=max_residual,
                      relax=args.relax, keep_names=args.keep_split_names)
    print("\nDone.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
