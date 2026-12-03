"""
============================================================================
dq_simulator.py — PMSM d-q 数学模型数值仿真
============================================================================

实现 PMSM 在 d-q 旋转坐标系下的状态方程数值积分：

    u_d = R_s · i_d + L_d · (di_d/dt) − ω_e · L_q · i_q                   (1)
    u_q = R_s · i_q + L_q · (di_q/dt) + ω_e · L_d · i_d + ω_e · ψ_f        (2)

整理成状态方程形式（i_d, i_q 为状态变量）：

    di_d/dt = (u_d − R_s · i_d + ω_e · L_q · i_q) / L_d                    (3)
    di_q/dt = (u_q − R_s · i_q − ω_e · L_d · i_d − ω_e · ψ_f) / L_q        (4)

使用 scipy.integrate.solve_ivp（RK45）或手写 Forward Euler。

[MATLAB-SYNC] 这套理想 d-q 模型（INSIGHT-13）不含饱和、谐波、铁损。
             正式实验阶段会替换为 MATLAB 高保真仿真数据。
============================================================================
"""
import numpy as np
from scipy.integrate import solve_ivp
from typing import Dict, Tuple, Callable
import torch


def dq_derivatives(t: float, state: np.ndarray, params: Dict,
                   input_funcs: Dict[str, Callable]) -> np.ndarray:
    """
    计算 d-q 状态方程的导数 [di_d/dt, di_q/dt]

    Args:
        t: 当前时间 [s]
        state: [i_d, i_q]
        params: {'R_s', 'L_d', 'L_q', 'psi_f'} 当前时刻的电机参数（含故障）
        input_funcs: {'u_d': callable(t), 'u_q': callable(t), 'omega_e': callable(t)}

    Returns:
        [di_d/dt, di_q/dt]
    """
    i_d, i_q = state
    R_s, L_d, L_q, psi_f = params["R_s"], params["L_d"], params["L_q"], params["psi_f"]

    u_d = input_funcs["u_d"](t)
    u_q = input_funcs["u_q"](t)
    omega_e = input_funcs["omega_e"](t)

    di_d_dt = (u_d - R_s * i_d + omega_e * L_q * i_q) / L_d
    di_q_dt = (u_q - R_s * i_q - omega_e * L_d * i_d - omega_e * psi_f) / L_q

    return np.array([di_d_dt, di_q_dt])


def steady_state_currents(motor_params: Dict, input_funcs: Dict[str, Callable], t0: float = 0.0) -> Tuple[float, float]:
    """
    在 t = t0 时刻，求稳态电流 (i_d, i_q) 解析解。

    将 di_d/dt = di_q/dt = 0 代入式 (1)(2)：
        u_d = R_s · i_d − ω_e · L_q · i_q
        u_q = R_s · i_q + ω_e · L_d · i_d + ω_e · ψ_f
    解线性方程组：
        [R_s,    −ω_e·L_q] [i_d]   [u_d]
        [ω_e·L_d,  R_s   ] [i_q] = [u_q − ω_e·ψ_f]

    这样初始化可以让窗口从一开始就处于稳态，避免初始瞬态淹没扰动段信号。
    """
    R_s, L_d, L_q, psi_f = motor_params["R_s"], motor_params["L_d"], motor_params["L_q"], motor_params["psi_f"]
    u_d = input_funcs["u_d"](t0)
    u_q = input_funcs["u_q"](t0)
    omega_e = input_funcs["omega_e"](t0)

    A = np.array([[R_s, -omega_e * L_q],
                  [omega_e * L_d, R_s]])
    b = np.array([u_d, u_q - omega_e * psi_f])
    try:
        sol = np.linalg.solve(A, b)
        return float(sol[0]), float(sol[1])
    except np.linalg.LinAlgError:
        return 0.0, 0.0


def simulate_window(motor_params: Dict,
                    fault: Tuple[float, float],
                    input_funcs: Dict[str, Callable],
                    t_span: Tuple[float, float],
                    dt: float,
                    initial_state: Tuple[float, float] = None,
                    noise_rng: np.random.Generator = None) -> Dict[str, np.ndarray]:
    """
    仿真一个完整的时序窗口。

    Args:
        motor_params: {'R_s_0', 'L_d', 'L_q', 'psi_f_0', ...} 健康标称值
        fault: (eps_R, eps_psi) 故障严重度，样本内 quasi-static
        input_funcs: 驱动信号（u_d, u_q, omega_e 关于 t 的函数）
        t_span: (t_start, t_end)
        dt: 采样间隔
        initial_state: 初始 (i_d, i_q)

    Returns:
        {
            't':      [T,] 时间向量
            'u_d':    [T,] d 轴电压
            'u_q':    [T,] q 轴电压
            'i_d':    [T,] d 轴电流
            'i_q':    [T,] q 轴电流
            'omega_e':[T,] 电角速度
        }
    """
    eps_R, eps_psi = fault
    # 注入故障（INSIGHT-14: R_s = R_s,0·(1+ε_R); ψ_f = ψ_f,0·(1-ε_ψ)）
    faulted_params = {
        "R_s":   motor_params["R_s_0"]   * (1 + eps_R),
        "L_d":   motor_params["L_d"],
        "L_q":   motor_params["L_q"],
        "psi_f": motor_params["psi_f_0"] * (1 - eps_psi),
    }

    # 初始条件：默认用稳态解析解（消除初始瞬态淹没扰动段信号的问题）
    if initial_state is None:
        initial_state = steady_state_currents(faulted_params, input_funcs, t0=t_span[0])

    # 采样时间点
    t_eval = np.arange(t_span[0], t_span[1], dt)

    # 数值积分（RK45，比 Forward Euler 稳定）
    sol = solve_ivp(
        fun=lambda t, y: dq_derivatives(t, y, faulted_params, input_funcs),
        t_span=t_span,
        y0=np.array(initial_state),
        t_eval=t_eval,
        method="RK45",
        rtol=1e-6,
        atol=1e-8,
    )

    if not sol.success:
        raise RuntimeError(f"ODE integration failed: {sol.message}")

    # 计算实际的输入信号（用于网络输入和后处理）
    u_d_arr = np.array([input_funcs["u_d"](t) for t in sol.t])
    u_q_arr = np.array([input_funcs["u_q"](t) for t in sol.t])
    omega_e_arr = np.array([input_funcs["omega_e"](t) for t in sol.t])

    i_d_arr = sol.y[0]
    i_q_arr = sol.y[1]

    # 电流测量噪声（注入到输出，不影响 ODE 积分本身）
    # 注：归一化在后续 normalize_to_pu 完成；这里加的是物理量级噪声
    if noise_rng is not None:
        from config import NOISE_CONFIG, PU_BASE
        noise_std_phys = NOISE_CONFIG["current_meas_noise"] * PU_BASE["I_base"]  # 转回物理 A
        i_d_arr = i_d_arr + noise_rng.normal(0, noise_std_phys, size=i_d_arr.shape)
        i_q_arr = i_q_arr + noise_rng.normal(0, noise_std_phys, size=i_q_arr.shape)

    return {
        "t":       sol.t,
        "u_d":     u_d_arr,
        "u_q":     u_q_arr,
        "i_d":     i_d_arr,
        "i_q":     i_q_arr,
        "omega_e": omega_e_arr,
    }


def normalize_to_pu(signals: Dict[str, np.ndarray], pu_base: Dict[str, float]) -> Dict[str, np.ndarray]:
    """
    将物理信号归一化到 per-unit 表示。
    电压 / I_base, 电流 / I_base, omega_e / omega_base
    """
    return {
        "t":       signals["t"],
        "u_d":     signals["u_d"] / pu_base["U_base"],
        "u_q":     signals["u_q"] / pu_base["U_base"],
        "i_d":     signals["i_d"] / pu_base["I_base"],
        "i_q":     signals["i_q"] / pu_base["I_base"],
        "omega_e": signals["omega_e"] / pu_base["omega_base"],
    }


def stack_to_tensor(signals: Dict[str, np.ndarray]) -> torch.Tensor:
    """
    把归一化的信号 dict 堆叠成 [T, 5] 的 tensor
    通道顺序：[u_d, u_q, i_d, i_q, omega_e]
    """
    return torch.tensor(
        np.stack([signals["u_d"], signals["u_q"], signals["i_d"], signals["i_q"], signals["omega_e"]], axis=-1),
        dtype=torch.float32,
    )
