"""
============================================================================
config.py — V2' Pilot Experiment Configuration
============================================================================

所有可调参数集中在这一个文件，方便后续与负责人的 MATLAB 仿真对齐。

⚠️ 标记说明
   [MATLAB-SYNC]  → 该参数需要等负责人 MATLAB 仿真定下来后对齐替换
   [PILOT-ONLY]   → 该参数是预实验的精简设定，正式实验时会改
   [FIXED]        → 该参数已锁定（来自 INSIGHT-XX 决策，不应再改）

============================================================================
"""
import torch

# ============================================================================
# §1  执行环境
# ============================================================================
# 设备自动检测：优先 MPS（Apple Silicon），不可用则 CPU
# 注意：PINN 的 autograd 二阶/混合操作在 MPS 上可能不稳定，必要时降级到 CPU
def get_device(prefer_mps: bool = True) -> torch.device:
    if prefer_mps and torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")

# PINN 训练用 CPU（autograd 兼容性最稳），LSTM / Attn-LSTM 用 MPS
DEVICE_PINN = torch.device("cpu")      # PINN 物理损失算 autograd 用，避免 MPS 兼容性问题
DEVICE_DATA = get_device()             # 纯数据驱动模型用 MPS 加速

SEED = 42                              # [PILOT-ONLY] 精简版单 seed；正式实验扩到 3 个 seed


# ============================================================================
# §2  PMSM 电机标称参数  [MATLAB-SYNC]
# ============================================================================
# ⚠️ 以下参数为通用小功率 PMSM 参考值，畅轩/负责人 MATLAB 仿真定下来后需统一替换
# 参考来源：典型表贴式 PMSM（surface-mounted, SPMSM），L_d = L_q

MOTOR_NOMINAL = {
    "R_s_0":  1.0,      # 定子电阻标称值 [Ω]      [MATLAB-SYNC]
    "L_d":    5.0e-3,   # d 轴电感 [H]            [MATLAB-SYNC]
    "L_q":    5.0e-3,   # q 轴电感 [H]            [MATLAB-SYNC]
    "psi_f_0": 0.1,     # 永磁体磁链标称值 [Wb]   [MATLAB-SYNC]
    "p":      4,        # 极对数                  [MATLAB-SYNC]
    "J":      1.0e-3,   # 转动惯量 [kg·m²]        [MATLAB-SYNC]（仅在机械方程用到时需要）
}


# ============================================================================
# §3  仿真时间设置  [FIXED + MATLAB-SYNC]
# ============================================================================
SAMPLING_RATE = 10_000          # 采样率 [Hz]   [MATLAB-SYNC]（典型工业 10kHz，若 MATLAB 用 20kHz 则改这里）
DT = 1.0 / SAMPLING_RATE        # 仿真步长 [s] = 0.1 ms
T_WINDOW = 300                  # 时序窗口长度 [步] [FIXED] (INSIGHT-15: T ∈ [200, 500])

# 窗口内的工况分段（与 V2' pilot 设计文档对齐）
T_STEADY_PRE = 100              # 0~100 步：初始稳态  [FIXED]
T_DISTURBANCE = 80              # 100~180 步：扰动段  [FIXED]
T_RECOVERY = 120                # 180~300 步：恢复段  [FIXED]
# 注：原文档 350 步，按你的指示压到 300 步对应 T_WINDOW


# ============================================================================
# §4  扰动工况设计  [PILOT-ONLY]
# ============================================================================
# 限定在两个 d-q 微分方程涉及的常见扰动（按你的指示）：
#   - 速度阶跃 (ω_e)：影响反电势项 ω_e·L_d·i_d 和 ω_e·ψ_f
#   - 负载阶跃（通过 i_d/i_q 参考变化体现）：影响电流响应
#   - 电压阶跃 (u_d / u_q)：直接驱动方程左侧
#
# 每个样本随机选一种工况

DISTURBANCE_TYPES = ["speed_step", "load_step", "voltage_step"]

DISTURBANCE_PARAMS = {
    "speed_step": {
        "omega_e_low":  800.0 * 2 * 3.14159 / 60 * MOTOR_NOMINAL["p"],   # 800 rpm → rad/s 电角速度
        "omega_e_high": 1200.0 * 2 * 3.14159 / 60 * MOTOR_NOMINAL["p"],  # 1200 rpm
    },
    "load_step": {
        # 通过 i_q 参考阶跃模拟负载变化（i_q ∝ T_e）
        "i_q_ref_low":   2.0,   # [A] 轻载
        "i_q_ref_high":  8.0,   # [A] 重载
    },
    "voltage_step": {
        # u_d, u_q 在扰动段瞬时变化
        "u_step_magnitude": 5.0,  # [V] 阶跃幅度
    },
}


# ============================================================================
# §5  故障参数化  [FIXED]  (INSIGHT-14)
# ============================================================================
# ε_R, ε_ψ ∈ [0, 1]，样本内 quasi-static（INSIGHT-16: 点估计）
FAULT_RANGE_LIGHT_MEDIUM = (0.0, 0.5)    # 80% 样本落在此区间
FAULT_RANGE_HEAVY = (0.5, 1.0)            # 20% 样本落在此区间
HEAVY_FAULT_RATIO = 0.2


# ============================================================================
# §6  参数偏移设置（OOD 设计）  [PILOT-ONLY]
# ============================================================================
# [v1.5 更新] 增加 ±20% 中间子域 (test_ood_mid)
# 这样有 ID / OOD_mid / OOD_far 三个点，可以画 α* vs OOD 距离曲线雏形
# 直接呼应 SQ2（机制证据 INSIGHT-10）：α* 是否随 OOD 距离系统性偏向 PINN
# 正式实验会扩到 ±10/20/30/40%
PARAMETER_PERTURBATION = {
    "train":         0.10,   # ±10% in-distribution
    "val":           0.10,
    "test_id":       0.10,
    "test_ood_mid":  0.20,   # ±20% out-of-distribution (中间子域)
    "test_ood_far":  0.30,   # ±30% out-of-distribution (远子域)
}

# 哪些电机参数会受到偏移（模拟制造公差/温漂/老化）
PERTURBED_PARAMS = ["R_s_0", "L_d", "L_q", "psi_f_0"]


# ============================================================================
# §7  数据集规模  [PILOT-ONLY]
# ============================================================================
DATASET_SIZES = {
    "train":         2000,
    "val":           500,
    "test_id":       500,
    "test_ood_mid":  500,    # [v1.5] ±20% OOD 中间子域
    "test_ood_far":  500,    # [v1.5] ±30% OOD 远子域（原 test_ood）
}


# ============================================================================
# §8  归一化（per-unit）参考量  [MATLAB-SYNC]
# ============================================================================
# 为避免不同物理量量级差异巨大，所有信号在喂入网络前做 per-unit 归一化
# 这里的 base 值需要跟最终 MATLAB 仿真的电机额定值对齐
PU_BASE = {
    "U_base": 50.0,     # [V]  额定电压量级  [MATLAB-SYNC]
    "I_base": 10.0,     # [A]  额定电流量级  [MATLAB-SYNC]
    "omega_base": 1500.0 * 2 * 3.14159 / 60 * MOTOR_NOMINAL["p"],  # 额定电角速度  [MATLAB-SYNC]
}


# ============================================================================
# §9  测量噪声 & 参考抖动  [PILOT-ONLY]
# ============================================================================
# 真实工业系统的电压参考和电流测量都有自然抖动。在仿真里加入这些是为了：
# (1) 让稳态段也有低水平信号，避免 attention 学成"扰动段=非零，稳态段=零"的位置偏见
# (2) 更接近真实部署条件，提高 Python→MATLAB 的可迁移性
NOISE_CONFIG = {
    "voltage_jitter_std":   0.5,     # [V]  电压参考的低频抖动幅度（标准差）
    "voltage_jitter_freq":  200.0,   # [Hz] 抖动频率
    "current_meas_noise":   0.003,   # [pu] 电流测量噪声（注：噪声对 di/dt 影响是 σ·√2/dt，需保持小量级）
}


# ============================================================================
# §10 数据生成保存路径
# ============================================================================
import os
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)
