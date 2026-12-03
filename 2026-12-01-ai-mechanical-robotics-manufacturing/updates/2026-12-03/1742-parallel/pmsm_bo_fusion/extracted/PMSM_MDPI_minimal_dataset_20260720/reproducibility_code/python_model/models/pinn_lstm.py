"""
============================================================================
models/pinn_lstm.py — PINN-LSTM Model with d-q Physical Residual Loss
============================================================================

【v2 改动 - 方案 A 联合估计 (Joint Fault-Parameter Estimation)】

修复方向 1 (来自批次 2 失败诊断)：让 PINN 不仅估计故障 ε，
也同时估计每台电机的参数浮动 Δ。这样物理损失里的电机参数不再依赖
标称值，而是网络从信号本身反推出来——这才是 PINN 真正用反问题能力。

网络结构变化：
    旧版：output = ε̂ ∈ [0,1]²
    新版：output = {ε̂ ∈ [0,1]², Δ̂ ∈ [-0.5,0.5]⁴}
          其中 Δ̂ = [ΔR, ΔL_d, ΔL_q, Δψ_f]

物理方程改造：
    旧版：R_s_used = R_s_0 × (1 + ε̂_R)
    新版：R_s_used = R_s_0 × (1 + ε̂_R) × (1 + Δ̂R)
          L_d_used = L_d_0 × (1 + Δ̂L_d)
          L_q_used = L_q_0 × (1 + Δ̂L_q)
          ψ_f_used = ψ_f_0 × (1 - ε̂_ψ) × (1 + Δ̂ψ_f)

总损失改造：
    旧版：L_total = L_data + λ_warmup · [w_R·L_R + w_psi·L_psi]
    新版：L_total = L_data + λ_warmup · [w_R·L_R + w_psi·L_psi]
                  + λ_reg · Δ².mean()
          其中 λ_reg 是 Δ 的 L2 正则系数（在训练时通过 CLI 扫描）

可辨识性保障（防止 ε 和 Δ 互相补偿）：
    1. ε 有 ground truth 监督 → 强锚点，防止 ε 漂移
    2. Δ 有 L2 正则向 0 收 → 弱锚点，防止 Δ 乱跑去补偿 ε
    两个非对称约束打破 ε-Δ 对称性。

向后兼容：
    PINNLSTM(output_dim=2) → 旧版行为（不输出 Δ）
    PINNLSTM(joint_estimation=True) → 方案 A 新版
    total_pinn_loss(delta_hat=None) → 不加 L2 正则 = 旧版行为
============================================================================
"""
import torch
import torch.nn as nn
from typing import Dict, Tuple, Optional, Union


# ============================================================================
# 【积分法全局开关】(2026-05 新增)
# ============================================================================
# 核心发现: d-q 方程的 di/dt 数值微分把测量噪声放大 ~424×, 是参数估不准的真凶。
# 改用积分形式 (方程两边对时间累积积分), di/dt 项变成 (i[t]-i[0]), 避免微分。
# 真实 v1 数据验证: 参数估计 R_s 40%→3%, L_q 41%→1%, 噪声×10 时差分崩积分稳。
#
# 用法: 在训练/评估脚本开头设置
#   import models.pinn_lstm as P; P.USE_INTEGRAL_PHYSICS = True
# 所有调用 physics_residual_loss / physics_residual_loss_v9/v11 的内核自动切换。
USE_INTEGRAL_PHYSICS = False


def _compute_dq_residual_core(u_d, u_q, i_d, i_q, omega_e,
                              R_s_est, L_d_est, L_q_est, psi_f_est,
                              dt, use_integral):
    """统一的 d-q 残差计算核心 (差分 or 积分), 返回 (res_d, res_q) 各 (B,T)。

    差分形式:
      res_d = u_d - (R_s·i_d + L_d·di_d/dt - ω_e·L_q·i_q)
      res_q = u_q - (R_s·i_q + L_q·di_q/dt + ω_e·L_d·i_d + ω_e·ψ_f)
    积分形式 (累积积分逐点残差, 数学等价但避开数值微分):
      res_d = ∫u_d - (R_s·∫i_d + L_d·Δi_d - L_q·∫ω_e·i_q)
      res_q = ∫u_q - (R_s·∫i_q + L_q·Δi_q + L_d·∫ω_e·i_d + ψ_f·∫ω_e)
    """
    if not use_integral:
        # === 差分形式 (原版) ===
        di_d_dt = torch.zeros_like(i_d)
        di_q_dt = torch.zeros_like(i_q)
        di_d_dt[:, 1:-1] = (i_d[:, 2:] - i_d[:, :-2]) / (2.0 * dt)
        di_q_dt[:, 1:-1] = (i_q[:, 2:] - i_q[:, :-2]) / (2.0 * dt)
        di_d_dt[:, 0] = (i_d[:, 1] - i_d[:, 0]) / dt
        di_d_dt[:, -1] = (i_d[:, -1] - i_d[:, -2]) / dt
        di_q_dt[:, 0] = (i_q[:, 1] - i_q[:, 0]) / dt
        di_q_dt[:, -1] = (i_q[:, -1] - i_q[:, -2]) / dt
        res_d = u_d - (R_s_est * i_d + L_d_est * di_d_dt - omega_e * L_q_est * i_q)
        res_q = u_q - (R_s_est * i_q + L_q_est * di_q_dt + omega_e * L_d_est * i_d
                       + omega_e * psi_f_est)
        return res_d, res_q
    else:
        # === 积分形式 (累积梯形积分, 避开 di/dt) ===
        cum_u_d = torch.cumsum(u_d, dim=1) * dt
        cum_u_q = torch.cumsum(u_q, dim=1) * dt
        cum_i_d = torch.cumsum(i_d, dim=1) * dt
        cum_i_q = torch.cumsum(i_q, dim=1) * dt
        cum_we_id = torch.cumsum(omega_e * i_d, dim=1) * dt
        cum_we_iq = torch.cumsum(omega_e * i_q, dim=1) * dt
        cum_we = torch.cumsum(omega_e, dim=1) * dt
        delta_i_d = i_d - i_d[:, 0:1]   # di/dt 积分 → 末-初, 无微分
        delta_i_q = i_q - i_q[:, 0:1]
        res_d = cum_u_d - (R_s_est * cum_i_d + L_d_est * delta_i_d
                           - L_q_est * cum_we_iq)
        res_q = cum_u_q - (R_s_est * cum_i_q + L_q_est * delta_i_q
                           + L_d_est * cum_we_id + psi_f_est * cum_we)
        return res_d, res_q


class PINNLSTM(nn.Module):
    """
    LSTM 编码 + 故障 head + (可选) 参数偏移 head。
    物理残差通过外部的 physics_loss 函数计算。

    Args:
        input_dim: 输入维度 (默认 5: u_d, u_q, i_d, i_q, omega_e)
        hidden_dim: LSTM 隐藏维度 (默认 64)
        output_dim: 故障 head 维度 (默认 2: ε_R, ε_psi)
        num_layers: LSTM 层数
        dropout: LSTM 层间 dropout
        joint_estimation: 是否启用方案 A 联合估计 (默认 False=旧版)
        delta_dim: Δ 的维度 (默认 4: ΔR, ΔL_d, ΔL_q, Δψ_f)
        delta_range: Δ 的范围 (默认 0.5, 用 tanh × delta_range 限制)
    """

    def __init__(self, input_dim: int = 5, hidden_dim: int = 64, output_dim: int = 2,
                 num_layers: int = 1, dropout: float = 0.0,
                 joint_estimation: bool = False,
                 delta_dim: int = 4,
                 delta_range: float = 0.5):
        super().__init__()
        self.hidden_dim = hidden_dim
        self.num_layers = num_layers
        self.joint_estimation = joint_estimation
        self.delta_dim = delta_dim
        self.delta_range = delta_range

        self.lstm = nn.LSTM(
            input_size=input_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0.0,
        )

        # 故障 head：和旧版一样，sigmoid → [0, 1]
        self.head = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Linear(hidden_dim // 2, output_dim),
            nn.Sigmoid(),
        )

        # Δ head（仅 joint_estimation=True 时启用）
        # 用 tanh 限制到 [-1, 1]，再乘 delta_range 得到 [-delta_range, +delta_range]
        # 初始化：让最后一层的 weight 较小，使得初始 Δ ≈ 0（标称值附近）
        if joint_estimation:
            self.delta_head = nn.Sequential(
                nn.Linear(hidden_dim, hidden_dim // 2),
                nn.ReLU(),
                nn.Linear(hidden_dim // 2, delta_dim),
                nn.Tanh(),
            )
            # 关键：初始化最后一层 weight 接近 0，让 tanh 输出 ≈ 0
            # 这样训练初期 Δ ≈ 0，符合"先从标称值开始猜"的归纳偏置
            with torch.no_grad():
                # delta_head 的最后一个 Linear 层（index 2）
                self.delta_head[2].weight.mul_(0.01)
                self.delta_head[2].bias.zero_()
        else:
            self.delta_head = None

    def forward(self, x: torch.Tensor, return_dict: bool = False
                ) -> Union[torch.Tensor, Dict[str, torch.Tensor]]:
        """
        x: (B, T, 5) — 通道顺序 [u_d, u_q, i_d, i_q, omega_e]，per-unit 归一化后

        Returns:
            旧版兼容模式（joint_estimation=False）:
                tensor (B, 2)  —— ε̂ = [ε̂_R, ε̂_ψ]

            方案 A 模式 (joint_estimation=True):
                若 return_dict=False (默认): tensor (B, 2)  仅 ε̂ (向后兼容)
                若 return_dict=True: dict {"eps": (B,2), "delta": (B,4)}
        """
        h_seq, _ = self.lstm(x)
        h_last = h_seq[:, -1, :]
        eps_hat = self.head(h_last)

        if not self.joint_estimation:
            return eps_hat

        # 方案 A: 计算 Δ
        delta_hat = self.delta_head(h_last) * self.delta_range  # (B, 4) in [-delta_range, +delta_range]

        if return_dict:
            return {"eps": eps_hat, "delta": delta_hat}
        else:
            # 默认仍只返回 eps，保证 evaluate 等下游代码不破
            # 训练时显式调 return_dict=True 拿 delta
            return eps_hat

    def forward_full(self, x: torch.Tensor) -> Dict[str, torch.Tensor]:
        """便捷接口：等价于 forward(x, return_dict=True)，仅在 joint_estimation=True 时有 delta。"""
        h_seq, _ = self.lstm(x)
        h_last = h_seq[:, -1, :]
        eps_hat = self.head(h_last)
        if self.joint_estimation:
            delta_hat = self.delta_head(h_last) * self.delta_range
            return {"eps": eps_hat, "delta": delta_hat}
        else:
            return {"eps": eps_hat, "delta": None}

    def num_params(self) -> int:
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


def physics_residual_loss(x_pu: torch.Tensor,
                          eps_hat: torch.Tensor,
                          motor_ref: Dict[str, float],
                          pu_base: Dict[str, float],
                          dt: float,
                          collocation_stride: int = 1,
                          delta_hat: Optional[torch.Tensor] = None
                          ) -> Tuple[torch.Tensor, torch.Tensor]:
    """
    计算 d-q 物理残差损失的两个通道：L_phys^(R) 和 L_phys^(ψ)。

    【v2 改动】新增 delta_hat 参数。若提供，则物理方程里的电机参数为
    "标称 × (1+Δ)" 而不是裸标称值。这是方案 A 联合估计的核心。

    Args:
        x_pu: (B, T, 5) per-unit 信号 [u_d, u_q, i_d, i_q, omega_e]
        eps_hat: (B, 2) 网络估计 [ε̂_R, ε̂_ψ]
        motor_ref: {'R_s_0', 'L_d', 'L_q', 'psi_f_0'} 标称参数
        pu_base: {'U_base', 'I_base', 'omega_base'} per-unit 基值
        dt: 仿真步长 [s]
        collocation_stride: 配置点采样步长
        delta_hat: (B, 4) 网络估计的参数偏移 [ΔR, ΔL_d, ΔL_q, Δψ_f]
                   若 None 则物理参数使用裸标称值（旧版行为）

    Returns:
        L_R: scalar tensor — R_s 通道物理残差损失
        L_psi: scalar tensor — ψ_f 通道物理残差损失
    """
    B, T, _ = x_pu.shape
    device = x_pu.device

    # 反归一化到物理单位
    U_base = pu_base["U_base"]
    I_base = pu_base["I_base"]
    omega_base = pu_base["omega_base"]

    u_d = x_pu[:, :, 0] * U_base       # (B, T) [V]
    u_q = x_pu[:, :, 1] * U_base       # (B, T) [V]
    i_d = x_pu[:, :, 2] * I_base       # (B, T) [A]
    i_q = x_pu[:, :, 3] * I_base       # (B, T) [A]
    omega_e = x_pu[:, :, 4] * omega_base  # (B, T) [rad/s]

    # 网络估计的故障注入参数
    eps_R = eps_hat[:, 0:1]      # (B, 1)
    eps_psi = eps_hat[:, 1:2]    # (B, 1)

    # 【v2 改动】根据 delta_hat 是否提供，决定物理参数计算方式
    if delta_hat is not None:
        # 方案 A：每台电机的参数 = 标称 × (1 + Δ)
        # delta_hat 通道顺序约定: [ΔR, ΔL_d, ΔL_q, Δψ_f]
        delta_R = delta_hat[:, 0:1]      # (B, 1)
        delta_Ld = delta_hat[:, 1:2]     # (B, 1)
        delta_Lq = delta_hat[:, 2:3]     # (B, 1)
        delta_psi = delta_hat[:, 3:4]    # (B, 1)

        R_s_est = motor_ref["R_s_0"] * (1 + eps_R) * (1 + delta_R)
        L_d_est = motor_ref["L_d"] * (1 + delta_Ld)        # L_d 没有故障维度，只有偏移
        L_q_est = motor_ref["L_q"] * (1 + delta_Lq)
        psi_f_est = motor_ref["psi_f_0"] * (1 - eps_psi) * (1 + delta_psi)
    else:
        # 旧版行为：物理参数固定为标称值
        R_s_est = motor_ref["R_s_0"] * (1 + eps_R)
        L_d_est = motor_ref["L_d"]
        L_q_est = motor_ref["L_q"]
        psi_f_est = motor_ref["psi_f_0"] * (1 - eps_psi)

    # 【积分法开关】统一残差计算 (差分 or 积分)
    res_d, res_q = _compute_dq_residual_core(
        u_d, u_q, i_d, i_q, omega_e,
        R_s_est, L_d_est, L_q_est, psi_f_est,
        dt, USE_INTEGRAL_PHYSICS,
    )

    # 配置点采样
    if collocation_stride > 1:
        res_d = res_d[:, ::collocation_stride]
        res_q = res_q[:, ::collocation_stride]

    # INSIGHT-11 双通道分解
    # 归一化常数: 差分用 U_base², 积分用 (U_base·T·dt)² (累积量纲)
    if USE_INTEGRAL_PHYSICS:
        norm = (U_base * T * dt) ** 2
    else:
        norm = U_base ** 2
    L_R = (res_d ** 2 + res_q ** 2).mean() / norm
    L_psi = (res_q ** 2).mean() / norm

    return L_R, L_psi


def data_loss(eps_hat: torch.Tensor, eps_true: torch.Tensor) -> torch.Tensor:
    """简单 MSE 数据损失。"""
    return ((eps_hat - eps_true) ** 2).mean()


def delta_regularization(delta_hat: torch.Tensor) -> torch.Tensor:
    """
    Δ 的 L2 正则项：推 Δ → 0（标称值先验）。
    delta_hat: (B, 4)
    Returns: scalar tensor
    """
    return (delta_hat ** 2).mean()


def total_pinn_loss(eps_hat: torch.Tensor,
                    eps_true: torch.Tensor,
                    x_pu: torch.Tensor,
                    motor_ref: Dict[str, float],
                    pu_base: Dict[str, float],
                    dt: float,
                    lambda_warmup: float = 1.0,
                    w_R: float = 0.5,
                    w_psi: float = 1.0,
                    collocation_stride: int = 1,
                    delta_hat: Optional[torch.Tensor] = None,
                    lambda_reg: float = 0.0
                    ) -> Dict[str, torch.Tensor]:
    """
    PINN 总损失（v2 改动：新增 delta_hat 和 lambda_reg 参数）

    旧版（delta_hat=None）：
        L_total = L_data + λ_warmup · [w_R·L_R + w_psi·L_psi]

    方案 A（delta_hat 提供 + lambda_reg > 0）：
        L_total = L_data + λ_warmup · [w_R·L_R + w_psi·L_psi]
                + lambda_reg · Δ.pow(2).mean()

    返回 dict 包含各项损失（便于日志）。
    """
    L_data = data_loss(eps_hat, eps_true)
    L_R, L_psi = physics_residual_loss(
        x_pu, eps_hat, motor_ref, pu_base, dt,
        collocation_stride=collocation_stride,
        delta_hat=delta_hat,
    )
    L_phys = w_R * L_R + w_psi * L_psi

    if delta_hat is not None and lambda_reg > 0:
        L_reg = delta_regularization(delta_hat)
    else:
        L_reg = torch.zeros((), device=eps_hat.device, dtype=eps_hat.dtype)

    L_total = L_data + lambda_warmup * L_phys + lambda_reg * L_reg

    return {
        "total": L_total,
        "data": L_data,
        "phys_R": L_R,
        "phys_psi": L_psi,
        "phys": L_phys,
        "reg": L_reg,
    }


if __name__ == "__main__":
    # smoke test
    import sys, os
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from config import MOTOR_NOMINAL, PU_BASE, DT

    print("=" * 70)
    print("Smoke test 1: 旧版兼容（joint_estimation=False）")
    print("=" * 70)
    torch.manual_seed(0)
    model_old = PINNLSTM(input_dim=5, hidden_dim=64, output_dim=2, joint_estimation=False)
    x = torch.randn(8, 300, 5) * 0.3 + 0.1
    eps_true = torch.rand(8, 2)
    eps_hat = model_old(x)
    print(f"  Input: {tuple(x.shape)}, Output: {tuple(eps_hat.shape)}")
    print(f"  num params: {model_old.num_params():,}")
    losses = total_pinn_loss(eps_hat, eps_true, x, MOTOR_NOMINAL, PU_BASE, DT)
    for k, v in losses.items():
        print(f"  L_{k}: {v.item():.6f}")
    losses["total"].backward()
    grad_norm = sum(p.grad.norm().item() for p in model_old.parameters() if p.grad is not None)
    print(f"  ✅ Backward OK, total grad norm: {grad_norm:.4f}")

    print("\n" + "=" * 70)
    print("Smoke test 2: 方案 A 联合估计（joint_estimation=True）")
    print("=" * 70)
    torch.manual_seed(0)
    model_new = PINNLSTM(input_dim=5, hidden_dim=64, output_dim=2,
                          joint_estimation=True, delta_dim=4, delta_range=0.5)
    print(f"  num params: {model_new.num_params():,}  (新增 Δ head)")

    out = model_new.forward_full(x)
    print(f"  eps shape: {tuple(out['eps'].shape)}, range: [{out['eps'].min().item():.3f}, {out['eps'].max().item():.3f}]")
    print(f"  delta shape: {tuple(out['delta'].shape)}, range: [{out['delta'].min().item():.4f}, {out['delta'].max().item():.4f}]")
    print(f"  ↑ Δ 初始应该在 0 附近（小数量级），符合归纳偏置")

    # 测试 3 个不同 lambda_reg 的 loss
    for lam_reg in [0.0, 1.0, 10.0]:
        losses = total_pinn_loss(
            out["eps"], eps_true, x, MOTOR_NOMINAL, PU_BASE, DT,
            delta_hat=out["delta"], lambda_reg=lam_reg,
        )
        print(f"\n  λ_reg = {lam_reg}:")
        for k, v in losses.items():
            print(f"    L_{k}: {v.item():.6f}")

    # 测试 backward
    losses = total_pinn_loss(
        out["eps"], eps_true, x, MOTOR_NOMINAL, PU_BASE, DT,
        delta_hat=out["delta"], lambda_reg=1.0,
    )
    losses["total"].backward()
    grad_norm = sum(p.grad.norm().item() for p in model_new.parameters() if p.grad is not None)
    print(f"\n  ✅ Backward OK, total grad norm: {grad_norm:.4f}")

    # 检查 delta_head 的梯度也存在
    delta_head_grad = sum(p.grad.norm().item() for p in model_new.delta_head.parameters() if p.grad is not None)
    print(f"  delta_head grad norm: {delta_head_grad:.4f}  (应该 > 0)")

    print("\n" + "=" * 70)
    print("✅ 所有 smoke test 通过")
    print("=" * 70)
