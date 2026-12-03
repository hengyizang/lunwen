"""
============================================================================
dataset_generator_v2.py — 方案 3 数据生成
============================================================================

变化 vs v1:
  - 每个样本同时生成 X_ref + X_diag 配对
  - X_ref: 同电机参数 + ε=(0,0) 仿真 + 噪声 seed_ref
  - X_diag: 同电机参数 + 真实 ε 仿真 + 噪声 seed_diag (不同 seed)
  - 输出: data/{split}_paired.pt 包含 X_ref, X_diag, y, meta

注意:
  - X_ref 和 X_diag 共享同一组工况驱动函数 (同 disturbance type + 同随机参数)
  - 这是方案 3 的核心前提: 让网络通过对比看到"健康基线 vs 当前状态"
============================================================================
"""
import numpy as np
import torch
from typing import Dict, Tuple, List
from tqdm import tqdm
import os

from config import (
    SEED, MOTOR_NOMINAL, DT, T_WINDOW, FAULT_RANGE_LIGHT_MEDIUM, FAULT_RANGE_HEAVY,
    HEAVY_FAULT_RATIO, PARAMETER_PERTURBATION, PERTURBED_PARAMS, DATASET_SIZES,
    PU_BASE, DISTURBANCE_TYPES, DATA_DIR,
)
from dq_simulator import simulate_window, normalize_to_pu, stack_to_tensor
from disturbance import sample_disturbance


def sample_motor_params(perturbation: float, rng: np.random.Generator) -> Dict[str, float]:
    params = dict(MOTOR_NOMINAL)
    for key in PERTURBED_PARAMS:
        factor = 1.0 + rng.uniform(-perturbation, perturbation)
        params[key] = MOTOR_NOMINAL[key] * factor
    return params


def sample_fault(rng: np.random.Generator) -> Tuple[float, float]:
    def one_eps():
        if rng.random() < HEAVY_FAULT_RATIO:
            lo, hi = FAULT_RANGE_HEAVY
        else:
            lo, hi = FAULT_RANGE_LIGHT_MEDIUM
        return rng.uniform(lo, hi)
    return one_eps(), one_eps()


def simulate_single_window(motor_params: Dict, fault: Tuple[float, float],
                            input_funcs: Dict, noise_rng: np.random.Generator
                            ) -> torch.Tensor:
    """单次窗口仿真，返回归一化后的 (T, 5) tensor。"""
    t_span = (0.0, T_WINDOW * DT)

    signals = simulate_window(
        motor_params=motor_params,
        fault=fault,
        input_funcs=input_funcs,
        t_span=t_span,
        dt=DT,
        initial_state=None,
        noise_rng=noise_rng,
    )

    # 截断/补齐到 T_WINDOW
    for key in ["u_d", "u_q", "i_d", "i_q", "omega_e", "t"]:
        if len(signals[key]) > T_WINDOW:
            signals[key] = signals[key][:T_WINDOW]
        elif len(signals[key]) < T_WINDOW:
            pad = np.full(T_WINDOW - len(signals[key]), signals[key][-1])
            signals[key] = np.concatenate([signals[key], pad])

    signals_pu = normalize_to_pu(signals, PU_BASE)
    return stack_to_tensor(signals_pu)


def generate_paired_sample(motor_params: Dict, fault: Tuple[float, float],
                            disturbance_type: str, rng: np.random.Generator
                            ) -> Tuple[torch.Tensor, torch.Tensor, np.ndarray, Dict]:
    """
    生成一个配对样本: (X_ref, X_diag, y, meta)
    
    关键设计:
    - 同 disturbance: 用同一个 input_funcs（同 disturbance type + 同随机参数）
    - 不同噪声: ref 和 diag 用从主 rng 派生的不同噪声子流
    """
    # 主工况采样（消耗 rng 的状态）
    input_funcs = sample_disturbance(disturbance_type, rng)

    # 派生两个独立噪声子流（不影响主 rng 状态）
    # 这样保证 X_ref 和 X_diag 的工况一致但噪声不同
    seed_ref = int(rng.integers(0, 2**31 - 1))
    seed_diag = int(rng.integers(0, 2**31 - 1))
    rng_ref = np.random.default_rng(seed_ref)
    rng_diag = np.random.default_rng(seed_diag)

    # X_ref: 同电机 + ε=(0, 0) + 噪声实例 ref
    X_ref = simulate_single_window(motor_params, fault=(0.0, 0.0),
                                     input_funcs=input_funcs, noise_rng=rng_ref)
    # X_diag: 同电机 + 真实 ε + 噪声实例 diag  
    X_diag = simulate_single_window(motor_params, fault=fault,
                                      input_funcs=input_funcs, noise_rng=rng_diag)

    y = np.array(fault, dtype=np.float32)
    meta = {
        "motor_params":     {k: float(v) for k, v in motor_params.items()},
        "disturbance_type": disturbance_type,
        "fault":            tuple(float(f) for f in fault),
    }

    return X_ref, X_diag, y, meta


def generate_split_paired(split_name: str, n_samples: int, perturbation: float,
                           rng: np.random.Generator) -> Dict:
    """生成一个配对数据集 split。"""
    X_ref_list, X_diag_list, y_list, meta_list = [], [], [], []
    failures = 0

    pbar = tqdm(range(n_samples), desc=f"Generating {split_name}")
    for _ in pbar:
        for retry in range(3):
            try:
                motor_params = sample_motor_params(perturbation, rng)
                fault = sample_fault(rng)
                disturbance_type = rng.choice(DISTURBANCE_TYPES)
                X_ref, X_diag, y, meta = generate_paired_sample(
                    motor_params, fault, disturbance_type, rng
                )

                # 健全性检查
                for X, name in [(X_ref, "X_ref"), (X_diag, "X_diag")]:
                    if torch.isnan(X).any() or torch.isinf(X).any():
                        raise ValueError(f"NaN/Inf in {name}")
                    if X.abs().max() > 100:
                        raise ValueError(f"{name} magnitude too large: {X.abs().max():.2f}")

                X_ref_list.append(X_ref)
                X_diag_list.append(X_diag)
                y_list.append(y)
                meta_list.append(meta)
                break
            except Exception:
                if retry == 2:
                    failures += 1
                continue

    if failures > 0:
        print(f"  ⚠️  {split_name}: {failures}/{n_samples} samples failed after 3 retries")

    X_ref = torch.stack(X_ref_list)
    X_diag = torch.stack(X_diag_list)
    y = torch.tensor(np.stack(y_list))

    return {"X_ref": X_ref, "X_diag": X_diag, "y": y, "meta": meta_list}


def main():
    print("=" * 70)
    print("V2' Pilot 方案 3 — Paired Dataset Generation (X_ref + X_diag)")
    print("=" * 70)
    print(f"Output directory: {DATA_DIR}")
    print(f"Window length T = {T_WINDOW}, dt = {DT*1000:.2f} ms")
    print()

    rng = np.random.default_rng(SEED)

    for split_name, n_samples in DATASET_SIZES.items():
        perturbation = PARAMETER_PERTURBATION[split_name]
        print(f"\n▶ Split = {split_name:14s} | N = {n_samples:5d} | Param perturbation = ±{perturbation*100:.0f}%")

        data = generate_split_paired(split_name, n_samples, perturbation, rng)

        out_path = os.path.join(DATA_DIR, f"{split_name}_paired.pt")
        torch.save(data, out_path)

        print(f"  Saved: {out_path}")
        print(f"  X_ref shape:  {data['X_ref'].shape}")
        print(f"  X_diag shape: {data['X_diag'].shape}")
        print(f"  y shape:      {data['y'].shape}")
        print(f"  X_ref:  mean={data['X_ref'].mean():+.3f}, std={data['X_ref'].std():.3f}")
        print(f"  X_diag: mean={data['X_diag'].mean():+.3f}, std={data['X_diag'].std():.3f}")

        # sanity: X_ref 和 X_diag 应该有可观察的差异（因为 ε ≠ 0）
        # 但不能差太多（同电机同工况，只是 ε 和 噪声不同）
        diff = (data['X_ref'] - data['X_diag']).abs().mean()
        print(f"  Mean |X_ref - X_diag|: {diff:.4f}")


if __name__ == "__main__":
    main()
