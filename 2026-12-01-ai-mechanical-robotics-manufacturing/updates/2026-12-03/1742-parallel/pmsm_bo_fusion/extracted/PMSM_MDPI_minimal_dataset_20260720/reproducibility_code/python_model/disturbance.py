"""
============================================================================
disturbance.py — 扰动工况信号生成
============================================================================

按你的指示：扰动限定在两个 d-q 微分方程涉及的常见类型——
    - speed_step:    电角速度阶跃（影响反电势项）
    - load_step:     负载阶跃（通过 i_q 参考电流间接体现，需要闭环控制器）
    - voltage_step:  电压阶跃（直接驱动方程左侧）

每个样本随机选一种工况。工况内的时间分段：
    [0, T_STEADY_PRE):                  初始稳态
    [T_STEADY_PRE, T_STEADY_PRE+T_DISTURBANCE): 扰动段
    [T_STEADY_PRE+T_DISTURBANCE, T_WINDOW): 恢复段

⚠️ [PILOT-ONLY] 这里用开环简化版本——负载阶跃通过给定 u_d/u_q 参考间接产生 i_q 变化，
              而不实现完整的 FOC 控制器（vector control with PI controllers）。
              正式 MATLAB 仿真会用闭环控制，电流响应会更真实。
============================================================================
"""
import numpy as np
from typing import Dict, Callable, Tuple
from config import (
    SAMPLING_RATE, DT, T_WINDOW, T_STEADY_PRE, T_DISTURBANCE,
    DISTURBANCE_PARAMS, MOTOR_NOMINAL, NOISE_CONFIG,
)


def _smooth_step(t: float, t0: float, t1: float, val0: float, val1: float) -> float:
    """
    平滑阶跃函数：在 [t0, t1] 之间用 5 阶平滑过渡，避免数值积分时硬阶跃震荡。
    """
    if t < t0:
        return val0
    if t > t1:
        return val1
    # 归一化到 [0, 1]
    s = (t - t0) / (t1 - t0)
    # 5 阶平滑插值（C2 连续）：6s^5 − 15s^4 + 10s^3
    smooth = 6 * s**5 - 15 * s**4 + 10 * s**3
    return val0 + (val1 - val0) * smooth


def _add_voltage_jitter(base_val: float, t: float, rng_state: dict) -> float:
    """
    在基础电压值上叠加低频正弦抖动 + 随机相位，模拟工业电源的天然小幅波动。
    rng_state 是预先生成的随机相位/幅度，保证函数在不同 t 调用时一致。
    """
    sigma = NOISE_CONFIG["voltage_jitter_std"]
    freq = NOISE_CONFIG["voltage_jitter_freq"]
    # 用 3 个不同频率的正弦叠加，更接近真实抖动
    jitter = (rng_state["a1"] * np.sin(2 * np.pi * freq * t + rng_state["p1"]) +
              rng_state["a2"] * np.sin(2 * np.pi * freq * 1.7 * t + rng_state["p2"]) +
              rng_state["a3"] * np.sin(2 * np.pi * freq * 2.3 * t + rng_state["p3"]))
    return base_val + sigma * jitter


def _make_jitter_state(rng: np.random.Generator) -> dict:
    """为每个扰动函数预生成一组抖动参数。"""
    return {
        "a1": rng.uniform(0.3, 0.6),
        "a2": rng.uniform(0.2, 0.4),
        "a3": rng.uniform(0.1, 0.3),
        "p1": rng.uniform(0, 2 * np.pi),
        "p2": rng.uniform(0, 2 * np.pi),
        "p3": rng.uniform(0, 2 * np.pi),
    }


def make_speed_step_disturbance(rng: np.random.Generator) -> Dict[str, Callable]:
    """
    速度阶跃工况：ω_e 在扰动段从 low 跳到 high（或反过来）。
    u_d, u_q 维持小幅常值（用于维持电流环境）。
    """
    omega_low = DISTURBANCE_PARAMS["speed_step"]["omega_e_low"]
    omega_high = DISTURBANCE_PARAMS["speed_step"]["omega_e_high"]
    # 随机方向：升速或降速
    if rng.random() < 0.5:
        omega_a, omega_b = omega_low, omega_high
    else:
        omega_a, omega_b = omega_high, omega_low

    # 扰动起止时间
    t_dist_start = T_STEADY_PRE * DT
    t_dist_end = (T_STEADY_PRE + T_DISTURBANCE) * DT
    # 平滑过渡占扰动段的 30%
    t_transition_end = t_dist_start + 0.3 * (t_dist_end - t_dist_start)

    # 给一个保持电流流动的小电压（必须非零，否则 i_d, i_q 为 0 → 反电势 ω_e·ψ_f 主导一切）
    u_d_const = 5.0 + rng.uniform(-1.0, 1.0)   # [V]
    u_q_const = 20.0 + rng.uniform(-2.0, 2.0)  # [V]，比 u_d 大以产生稳态 i_q（与反电势平衡）

    # 电压抖动状态
    j_d = _make_jitter_state(rng)
    j_q = _make_jitter_state(rng)

    return {
        "u_d":     lambda t, _ud=u_d_const, _jd=j_d: _add_voltage_jitter(_ud, t, _jd),
        "u_q":     lambda t, _uq=u_q_const, _jq=j_q: _add_voltage_jitter(_uq, t, _jq),
        "omega_e": lambda t, _ta=t_dist_start, _tb=t_transition_end, _oa=omega_a, _ob=omega_b:
                       _smooth_step(t, _ta, _tb, _oa, _ob),
    }


def make_load_step_disturbance(rng: np.random.Generator) -> Dict[str, Callable]:
    """
    负载阶跃工况：通过 u_q 在扰动段的变化间接驱动 i_q 变化（开环简化版）。
    omega_e 保持中速恒定。
    """
    omega_const = 0.5 * (DISTURBANCE_PARAMS["speed_step"]["omega_e_low"] +
                         DISTURBANCE_PARAMS["speed_step"]["omega_e_high"])
    omega_const += rng.uniform(-10.0, 10.0)  # 加点抖动

    # u_q 在扰动段做阶跃（间接代表负载变化）
    u_q_pre = 15.0 + rng.uniform(-2.0, 2.0)
    u_q_post = u_q_pre + (1 if rng.random() < 0.5 else -1) * (8.0 + rng.uniform(-1.0, 1.0))

    t_dist_start = T_STEADY_PRE * DT
    t_dist_end = (T_STEADY_PRE + T_DISTURBANCE) * DT
    t_transition_end = t_dist_start + 0.3 * (t_dist_end - t_dist_start)

    u_d_const = rng.uniform(-2.0, 2.0)

    # 电压抖动状态
    j_d = _make_jitter_state(rng)
    j_q = _make_jitter_state(rng)

    return {
        "u_d":     lambda t, _ud=u_d_const, _jd=j_d: _add_voltage_jitter(_ud, t, _jd),
        "u_q":     lambda t, _ta=t_dist_start, _tb=t_transition_end, _uqa=u_q_pre, _uqb=u_q_post, _jq=j_q:
                       _add_voltage_jitter(_smooth_step(t, _ta, _tb, _uqa, _uqb), t, _jq),
        "omega_e": lambda t, _o=omega_const: _o,
    }


def make_voltage_step_disturbance(rng: np.random.Generator) -> Dict[str, Callable]:
    """
    电压阶跃工况：u_d 或 u_q 在扰动段瞬间跳变。
    omega_e 保持中速。
    """
    omega_const = 0.5 * (DISTURBANCE_PARAMS["speed_step"]["omega_e_low"] +
                         DISTURBANCE_PARAMS["speed_step"]["omega_e_high"])
    omega_const += rng.uniform(-10.0, 10.0)

    mag = DISTURBANCE_PARAMS["voltage_step"]["u_step_magnitude"]

    # 随机选 u_d 还是 u_q 来阶跃
    axis = rng.choice(["u_d", "u_q"])
    direction = 1 if rng.random() < 0.5 else -1
    step_size = direction * (mag + rng.uniform(-1.0, 1.0))

    t_dist_start = T_STEADY_PRE * DT
    t_dist_end = (T_STEADY_PRE + T_DISTURBANCE) * DT
    t_transition_end = t_dist_start + 0.3 * (t_dist_end - t_dist_start)

    if axis == "u_d":
        u_d_pre = 2.0 + rng.uniform(-1.0, 1.0)
        u_d_post = u_d_pre + step_size
        u_q_const = 18.0 + rng.uniform(-2.0, 2.0)
        j_d = _make_jitter_state(rng)
        j_q = _make_jitter_state(rng)
        return {
            "u_d":     lambda t, _ta=t_dist_start, _tb=t_transition_end, _a=u_d_pre, _b=u_d_post, _jd=j_d:
                           _add_voltage_jitter(_smooth_step(t, _ta, _tb, _a, _b), t, _jd),
            "u_q":     lambda t, _uq=u_q_const, _jq=j_q: _add_voltage_jitter(_uq, t, _jq),
            "omega_e": lambda t, _o=omega_const: _o,
        }
    else:
        u_d_const = rng.uniform(-2.0, 2.0)
        u_q_pre = 18.0 + rng.uniform(-2.0, 2.0)
        u_q_post = u_q_pre + step_size
        j_d = _make_jitter_state(rng)
        j_q = _make_jitter_state(rng)
        return {
            "u_d":     lambda t, _ud=u_d_const, _jd=j_d: _add_voltage_jitter(_ud, t, _jd),
            "u_q":     lambda t, _ta=t_dist_start, _tb=t_transition_end, _a=u_q_pre, _b=u_q_post, _jq=j_q:
                           _add_voltage_jitter(_smooth_step(t, _ta, _tb, _a, _b), t, _jq),
            "omega_e": lambda t, _o=omega_const: _o,
        }


# 工况工厂表
DISTURBANCE_FACTORY = {
    "speed_step":   make_speed_step_disturbance,
    "load_step":    make_load_step_disturbance,
    "voltage_step": make_voltage_step_disturbance,
}


def sample_disturbance(disturbance_type: str, rng: np.random.Generator) -> Dict[str, Callable]:
    """根据类型生成一组随机化的扰动驱动信号函数。"""
    return DISTURBANCE_FACTORY[disturbance_type](rng)
