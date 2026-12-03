# MATLAB 建模指导文档（给人看的版本）

> **致负责 MATLAB 仿真的同学**:
>
> 这份文档是基于 Python pilot 阶段大量预实验（包括两轮失败诊断、4 轮训练实验、敏感度分析）总结出来的**完整建模规范**。请你和你的 Codex/AI 一起按这份文档执行——这些不是"建议"，是用预实验时间和教训换来的**经验性约束**，绕开任何一条都会导致重训。
>
> 一份并行的 **AI 指令文档**（`MATLAB_AI_INSTRUCTIONS.md`）和 **AI 项目背景文档**（`PROJECT_CONTEXT_FOR_CLAUDE.md`）已经给你 Codex/Claude 准备好。你的 AI 会读那两份，你读这份。
>
> 完整阅读约 30 分钟。请**完整读完再开工**——后面会有"快速参考"和"checklist"，但前提是先理解整体设计。

---

## 目录

- §1 项目简介与你的具体任务
- §2 我们需要什么数据：完整数据需求规格
- §3 PMSM d-q 数学模型（仿真核心）
- §4 故障注入与电机参数浮动设计
- §5 工况设计：稳态 + 扰动 + 恢复
- §6 噪声与抖动设置
- §7 数据生成流程与输出格式
- §8 验证 checklist（你完成数据生成后必须自检的项）
- §9 跟 Python pilot 的对齐要求（确保数据可直接喂进现有模型）
- §10 预实验教训摘要（避免重蹈覆辙）

---

## §1 项目简介与你的具体任务

### 1.1 项目一句话总结

我们做 PMSM（永磁同步电机）故障诊断。**核心创新**是用贝叶斯优化在不同参数 OOD 区域内调配 PINN 分支和 LSTM 分支的融合权重，证明物理结构在参数空间内泛化更好。

### 1.2 当前架构（重要——影响数据需求）

跟之前讨论的方案 A 不同，**我们已经升级到两阶段架构**：

```
阶段 1（参数辨识）:
  输入: X_ref (该电机出厂健康窗口)
  网络: PINN-LSTM，强制 ε=0
  输出: Δ̂ = [ΔR, ΔLd, ΔLq, Δψ]
  目的: 从健康参考信号反推这台电机自己的参数偏移

阶段 2（故障诊断）:
  输入: X_diag (该电机当前诊断窗口) + 阶段 1 锁定的 Δ̂
  网络: PINN-LSTM（同一网络架构）
  输出: ε̂ = [ε_R, ε_ψ]
  目的: 已知电机参数后，纯粹诊断故障
```

**这意味着每个样本需要两个窗口** —— 一个 X_ref（健康状态，同电机参数）+ 一个 X_diag（当前状态，可能有故障，同电机参数）。这是关键的数据规格变化。

### 1.3 你的具体任务

**用 MATLAB Simulink 或 MATLAB 脚本**生成高保真 PMSM 仿真数据集，包括：

1. 训练集（2000 样本，±10% 电机参数扰动）
2. 验证集（500 样本，±10%）
3. 测试集 ID（500 样本，±10%）
4. 测试集 OOD_mid（500 样本，±20%）
5. 测试集 OOD_far（500 样本，±30%）

每个样本是一个**三元组 (X_ref, X_diag, ε)**：
- X_ref 形状 (T=300, 5)，5 个通道为 [u_d, u_q, i_d, i_q, ω_e]
- X_diag 形状 (T=300, 5)，同上
- ε 形状 (2,) 为 [ε_R, ε_ψ]

**总仿真量**：约 4000 × 2 = 8000 个时序窗口。

### 1.4 为什么用 MATLAB 而不是继续用 Python 仿真

Python pilot 用的是**理想 d-q 模型**（INSIGHT-13），不含饱和、谐波、铁损。这种简化对预实验够用，但论文实验需要更高保真度：

- MATLAB Simulink 的 SPMSM 块可以包含磁饱和（Park 变换的非线性项）
- 死区时间、PWM 谐波可以建模
- 工况控制可以用真实的 FOC（Field-Oriented Control）闭环
- 这些非理想效应**让数据更接近真实工业场景**，论文的"sim-to-real"可信度提升

---

## §2 我们需要什么数据：完整数据需求规格

### 2.1 总览表格

| 数据集 | 样本数 | 参数扰动 | 故障范围 | 用途 |
|---|---|---|---|---|
| train | 2000 | ±10% | ε ∈ [0, 1] | 训练 |
| val | 500 | ±10% | ε ∈ [0, 1] | 训练时验证（early stop 参考） |
| test_id | 500 | ±10% | ε ∈ [0, 1] | 测试集（in-distribution）|
| test_ood_mid | 500 | ±20% | ε ∈ [0, 1] | 测试集（OOD 中间）|
| test_ood_far | 500 | ±30% | ε ∈ [0, 1] | 测试集（OOD 远）|

### 2.2 每个样本的结构

```
sample = {
  "X_ref":  [300, 5]   // 该电机健康状态的窗口，ε=(0, 0)
  "X_diag": [300, 5]   // 该电机当前状态窗口，ε 按 §2.3 分布采样
  "y":      [ε_R, ε_ψ]  // 当前样本的真实故障严重度，标签
  "motor_params": {     // 这台电机的真实参数（用于 sanity check 和未来扩展，不直接喂网络）
    "R_s":   该电机实际定子电阻
    "L_d":   该电机实际 d 轴电感
    "L_q":   该电机实际 q 轴电感
    "psi_f": 该电机实际永磁体磁链
  },
  "disturbance_type": "speed_step" / "load_step" / "voltage_step"   // 工况类型
}
```

**关键**：**X_ref 和 X_diag 必须用同一组电机参数仿真**——只是 ε 不同。这是两阶段架构的核心前提。

**关键**：**X_ref 的工况和 X_diag 的工况必须用同一组**（同样的 u_d/u_q/ω_e 驱动）。否则阶段 1 学的是"在工况 A 下的 Δ"，阶段 2 看到的是"在工况 B 下的信号"——参考没用了。

### 2.3 故障 ε 的采样分布

参考 Python pilot 的 INSIGHT-14 设定：

```
对每个样本：
  概率 80%: ε_R 和 ε_ψ 各自独立从 [0, 0.5] 均匀采样     // 轻-中故障
  概率 20%: ε_R 和 ε_ψ 各自独立从 [0.5, 1.0] 均匀采样   // 重故障
```

⚠️ **ε_R = 0** 不需要特殊处理——80% 区间已经覆盖 0 附近的轻微故障。但 **X_ref 必须严格 ε = (0, 0)**。

### 2.4 电机参数的采样

```
对每个样本，先采样这台电机的参数：
  R_s     = R_s_nom   × (1 + uniform(-pert, +pert))
  L_d     = L_d_nom   × (1 + uniform(-pert, +pert))
  L_q     = L_q_nom   × (1 + uniform(-pert, +pert))
  psi_f   = psi_f_nom × (1 + uniform(-pert, +pert))

其中 pert 按 §2.1 表格取 0.10 / 0.20 / 0.30
```

注意：每个参数**独立**采样（不是同一个随机因子放大缩小）。这跟 Python pilot 一致。

### 2.5 输出文件格式

输出 5 个 .mat 文件（每个数据集一个）：

```matlab
train.mat 内容:
  X_ref:  (2000, 300, 5)  double 或 single
  X_diag: (2000, 300, 5)  double 或 single
  y:      (2000, 2)       double 或 single  
  motor_params: 2000 × 1 struct array, 每个含 R_s, L_d, L_q, psi_f
  disturbance_type: 2000 × 1 cell of strings
```

**重要**：我们最终会把 .mat 转成 PyTorch .pt 格式。请保证：
- 数据类型是 single (float32) 或 double (float64)
- 通道顺序严格是 **[u_d, u_q, i_d, i_q, ω_e]** （5 个通道按这个顺序）
- 第一个维度是样本数，第二个维度是时间步，第三个维度是通道

---

## §3 PMSM d-q 数学模型（仿真核心）

### 3.1 基本 d-q 方程（理想模型）

旋转 d-q 坐标系下的 PMSM 定子电压方程：

```
u_d = R_s · i_d + L_d · (di_d/dt) − ω_e · L_q · i_q                  (1)
u_q = R_s · i_q + L_q · (di_q/dt) + ω_e · L_d · i_d + ω_e · ψ_f      (2)
```

整理成状态方程（以 i_d, i_q 为状态）：

```
di_d/dt = (u_d − R_s · i_d + ω_e · L_q · i_q) / L_d                  (3)
di_q/dt = (u_q − R_s · i_q − ω_e · L_d · i_d − ω_e · ψ_f) / L_q      (4)
```

这是 Python pilot 用的方程。**你的 MATLAB 仿真应当严格遵守这套方程**（可在此基础上加非理想效应，见 §3.3）。

### 3.2 标称参数（必须严格用这套，跟 Python pilot 对齐）

```matlab
MOTOR_NOMINAL = struct( ...
    'R_s',   1.0,    ...   % 定子电阻 [Ω]
    'L_d',   5e-3,   ...   % d 轴电感 [H]
    'L_q',   5e-3,   ...   % q 轴电感 [H]   (注: SPMSM 表贴式，L_d=L_q)
    'psi_f', 0.1,    ...   % 永磁体磁链 [Wb]
    'p',     4,      ...   % 极对数
    'J',     1e-3    ...   % 转动惯量 [kg·m²]（仅机械方程用）
);
```

⚠️ 这套数值跟 Python pilot 的 `MOTOR_NOMINAL` **完全一致**。改这些数值会导致 sim-to-real 评估不可对比。

### 3.3 非理想效应（可选，根据时间允许的情况下加入）

按优先级排：

**P0（必加）**：电压参考抖动 + 电流测量噪声（见 §6）

**P1（强烈推荐）**：
- **磁饱和效应**：让 L_d, L_q 随 i_d, i_q 大小有 5-10% 变化（基础 PMSM 文献都有公式）
- **死区时间**：PWM 死区时间约 1-3 μs

**P2（如果时间充裕）**：
- **PWM 谐波**：实际驱动器输出不是纯 sin，有 PWM 调制谐波
- **铁损**：通过等效铁损电阻并联在 d-q 等效电路中

如果加 P1、P2，**请记录这些非理想项的参数**，作为论文的"仿真高保真度"卖点。

### 3.4 数值积分

Python pilot 用 RK45（`scipy.integrate.solve_ivp`），步长 0.1 ms。

MATLAB 选项：
- **推荐 1**: Simulink + Continuous solver (ode45 或 ode23tb), 输出步长 = 1/SAMPLING_RATE
- **推荐 2**: MATLAB 脚本用 `ode45`，但要注意 event-based solver 在长仿真中性能可能不好
- **不推荐**: Forward Euler / 简单显式方法，会在快暂态时数值不稳定

**采样率**：必须 **10 kHz**（DT = 0.1 ms），跟 Python pilot 完全一致。这是 INSIGHT 数据规格。

### 3.5 初始条件

**关键**：用**稳态解析解**作为初始 (i_d, i_q)，不要用零。

设 di/dt = 0，从公式 (1)(2) 解：

```
[R_s,    -ω_e·L_q ] [i_d ]   [u_d                ]
[ω_e·L_d,    R_s  ] [i_q ] = [u_q - ω_e·ψ_f      ]
```

这样窗口从 t=0 就在稳态，**不会被初始瞬态淹没扰动段信号**。Python pilot 用 `steady_state_currents()` 函数实现，你 MATLAB 也要做同样的事。

---

## §4 故障注入与电机参数浮动设计

### 4.1 故障注入的数学形式（严格遵守）

```
真实定子电阻      R_s_used   = R_s_motor   × (1 + ε_R)
真实永磁体磁链   ψ_f_used   = ψ_f_motor   × (1 − ε_ψ)

其中:
  R_s_motor, ψ_f_motor   = 这台电机的"健康"参数（已含 ±10/20/30% 浮动）
  ε_R ∈ [0, 1]            = R_s 故障严重度
  ε_ψ ∈ [0, 1]            = ψ_f 故障严重度
```

**注意 ε_R 是 (1+ε_R) 而 ε_ψ 是 (1-ε_ψ)**——这是 INSIGHT-14 锁定的物理直觉：
- R_s 故障（绝缘老化、过热、匝间短路）→ R_s **增大**
- ψ_f 故障（高温退磁、机械冲击）→ ψ_f **减小**

### 4.2 故障在样本内是 quasi-static

在一个 T=300 步的窗口内，**ε_R 和 ε_ψ 保持常数**（INSIGHT-16: 点估计，不是变化率）。

虽然真实故障是渐进的，但单个窗口长度（30 ms）相对于故障演化时间尺度（小时到月）足够短，可以近似为常数。

### 4.3 电机参数浮动的物理含义

**重要概念区分**：

- **故障 ε**：单个电机的临时状态变化（故障）
- **参数浮动 Δ**：不同电机之间的固有差异

```
对于一台电机 m:
  R_s_motor_m = R_s_nominal × (1 + Δ_R_m)         // Δ_R_m 是该电机的固有偏移
  L_d_motor_m = L_d_nominal × (1 + Δ_L_d_m)
  L_q_motor_m = L_q_nominal × (1 + Δ_L_q_m)
  ψ_f_motor_m = ψ_f_nominal × (1 + Δ_ψ_m)

  在该电机出现故障后:
  R_s_used = R_s_motor_m × (1 + ε_R)
           = R_s_nominal × (1 + Δ_R_m) × (1 + ε_R)
```

每台电机的 Δ 是一次采样、永久固定的；ε 是按故障情况采样的。**X_ref 和 X_diag 用同一台电机的 Δ**。

### 4.4 X_ref 和 X_diag 的差别

```
对于一个样本 i:
  Step 1: 采样这台电机的参数 (R_s_motor_i, L_d_motor_i, L_q_motor_i, ψ_f_motor_i)
          扰动范围 ±10/20/30% 看是哪个数据集

  Step 2: 采样这次故障 (ε_R_i, ε_ψ_i)（按 §2.3 分布）

  Step 3: 仿真 X_ref_i：
          使用 (R_s_motor_i, L_d_motor_i, L_q_motor_i, ψ_f_motor_i, ε_R=0, ε_ψ=0)
          → 工况 1（健康参考时的工况）

  Step 4: 仿真 X_diag_i：
          使用 (R_s_motor_i, L_d_motor_i, L_q_motor_i, ψ_f_motor_i, ε_R_i, ε_ψ_i)
          → 工况 2（诊断时的工况）

⚠️ 关键约束: 步骤 3 和步骤 4 必须用相同的工况
           （同一个 u_d/u_q/ω_e 驱动函数，同一个 disturbance type）
```

**为什么相同工况**：阶段 1 网络要学的是"从这个特定工况下的健康信号反推 Δ"。如果阶段 1 看到工况 A，阶段 2 看到工况 B，那"参考"就没意义了。

---

## §5 工况设计：稳态 + 扰动 + 恢复

### 5.1 时序窗口的分段

每个 T=300 步的窗口分为三段：

| 步 | 时长 | 阶段 | 内容 |
|---|---|---|---|
| 0 ~ 100 | 10 ms | 初始稳态 | 信号稳定，无扰动 |
| 100 ~ 180 | 8 ms | 扰动段 | 速度/负载/电压发生变化 |
| 180 ~ 300 | 12 ms | 恢复段 | 系统重新进入新稳态 |

**理由**：网络的 attention 需要"信息密集区"才能学到东西。如果窗口全是稳态，attention 没东西看；如果一上来就扰动，网络看不到对比。

### 5.2 三种工况类型（每个样本随机选一种）

#### 5.2.1 Speed Step（速度阶跃）

```
ω_e: 在扰动段从 omega_low 平滑过渡到 omega_high（或反向）
  omega_low  = 800 rpm × p × 2π/60 = 800 × 4 × 2π/60 ≈ 335 rad/s
  omega_high = 1200 rpm × p × 2π/60 ≈ 502 rad/s
  
u_d, u_q: 保持小幅常值 + 抖动（见 §6）
  u_d_const = 5.0 ± 1.0 V（带 1V 随机偏置）
  u_q_const = 20.0 ± 2.0 V
```

#### 5.2.2 Load Step（负载阶跃，开环简化版）

```
ω_e: 保持中速恒定（带 ±10 rad/s 随机偏置）
  omega_const ≈ 419 rad/s

u_q: 在扰动段做 ±8 V 阶跃（间接代表负载变化）
  u_q_pre = 15.0 ± 2.0 V
  u_q_post = u_q_pre ± (8.0 ± 1.0) V

u_d: 小幅常值
  u_d_const = ± 2.0 V
```

注：Python pilot 用的是开环简化版（不实现 FOC 控制器）。**如果 MATLAB 用真实 FOC 闭环**，需要：
- PI 控制器调 i_q 到指定参考值
- 实现 i_q_ref 从 2A → 8A 的阶跃（轻载→重载）
- 这样会更真实，但实现复杂度高

**推荐**：先用开环（跟 Python pilot 一致），如果时间允许再升级到 FOC。

#### 5.2.3 Voltage Step（电压阶跃）

```
ω_e: 保持中速 ≈ 419 rad/s

随机选 u_d 或 u_q 做阶跃:
  阶跃幅度 mag = 5.0 ± 1.0 V
  方向随机正/负
  
  例如 u_q 阶跃:
    u_q_pre = 18.0 ± 2.0 V
    u_q_post = u_q_pre + ± 5.0 V
```

### 5.3 平滑阶跃函数

为避免数值积分时硬阶跃震荡，所有阶跃用 **5 阶平滑过渡**：

```
对于 t ∈ [t0, t1]:
  s = (t - t0) / (t1 - t0)
  smooth(s) = 6 s^5 − 15 s^4 + 10 s^3      // C2 连续
  value(t) = val0 + (val1 − val0) × smooth(s)
  
其中 t0 = 扰动段起点，t1 = t0 + 0.3 × 扰动段时长
即过渡占扰动段的 30%
```

### 5.4 工况比例（数据集中的分布）

每个数据集中三种工况大致**均等分布**（各约 1/3）：

```
对于 N 个样本:
  约 N/3 个用 speed_step
  约 N/3 个用 load_step
  约 N/3 个用 voltage_step
  
(可以严格 1:1:1 也可以随机均匀采样，差别不大)
```

---

## §6 噪声与抖动设置

这是 Python pilot 中**血泪教训得来的关键设置**。直接抄。

### 6.1 电压参考抖动（必须加）

真实工业电源电压参考有低频抖动。我们在 u_d 和 u_q 上各叠加一个三正弦合成的低频抖动：

```matlab
function val = add_voltage_jitter(base_val, t, jitter_state)
    sigma = 0.5;        % 抖动标准差 [V]
    freq = 200.0;       % 基础频率 [Hz]
    
    jitter = jitter_state.a1 * sin(2*pi*freq*t + jitter_state.p1) ...
           + jitter_state.a2 * sin(2*pi*freq*1.7*t + jitter_state.p2) ...
           + jitter_state.a3 * sin(2*pi*freq*2.3*t + jitter_state.p3);
    
    val = base_val + sigma * jitter;
end
```

其中 `jitter_state` 是每个样本独立采样的抖动参数：

```matlab
jitter_state.a1 = uniform(0.3, 0.6);
jitter_state.a2 = uniform(0.2, 0.4);
jitter_state.a3 = uniform(0.1, 0.3);
jitter_state.p1 = uniform(0, 2π);
jitter_state.p2 = uniform(0, 2π);
jitter_state.p3 = uniform(0, 2π);
```

**为什么用三个不同频率的正弦合成而不是高斯白噪声**：
- 让稳态段也有非零信号（避免 attention 退化为"非零的地方就关注"的位置偏见）
- 频谱内容更接近真实电源
- 不同样本的抖动相位不一样，增强数据多样性

### 6.2 电流测量噪声（必须加）

在仿真出的 i_d, i_q 上**叠加高斯白噪声**（模拟传感器测量噪声）：

```matlab
sigma_pu = 0.003;                  % per-unit
sigma_phys = sigma_pu * I_base;    % 物理单位 [A]，I_base = 10.0

i_d_noisy = i_d + sigma_phys * randn(size(i_d));
i_q_noisy = i_q + sigma_phys * randn(size(i_q));
```

⚠️ **注意**：噪声是**测量后加**到输出信号上，**不能加到 ODE 状态变量上**（会让 ODE 不稳定）。

⚠️ **σ = 0.003 pu** 是经过严肃考量的：太大会让 di/dt 有限差分失真（噪声对差分是 σ·√2/dt 量级），太小则稳态段几乎没信号。**不要随意改这个数值**。

### 6.3 X_ref 和 X_diag 的噪声实例化

**关键**：X_ref 和 X_diag 应该用**不同的噪声实例**（不同的随机种子）。

```matlab
% 同一个电机的两个窗口:
rng_ref = ...;   % 用样本 id × 2 作为种子
rng_diag = ...;  % 用样本 id × 2 + 1 作为种子

X_ref = simulate(motor_params, fault=(0,0), disturbance, rng_ref);
X_diag = simulate(motor_params, fault=(ε_R, ε_ψ), disturbance, rng_diag);
```

这样两个窗口的"宏观规律"相同（同电机、同工况、同故障）但"微观信号"不同（不同噪声实例）——更接近真实场景（不同时刻采集的两个窗口）。

---

## §7 数据生成流程与输出格式

### 7.1 完整流程伪代码

```matlab
function generate_dataset(split_name, n_samples, param_perturbation, output_file)
    
    % 设置全局随机种子（基于数据集名 + 一个全局 SEED）
    rng_global = rng_factory(split_name);
    
    % 预分配
    X_ref_all  = zeros(n_samples, 300, 5);
    X_diag_all = zeros(n_samples, 300, 5);
    y_all      = zeros(n_samples, 2);
    motor_params_all = struct('R_s', cell(n_samples, 1), ...);
    disturbance_type_all = cell(n_samples, 1);
    
    for i = 1:n_samples
        % 1. 采样这个样本的电机参数
        R_s = MOTOR_NOMINAL.R_s   * (1 + uniform(-param_perturbation, +param_perturbation));
        L_d = MOTOR_NOMINAL.L_d   * (1 + uniform(...));
        L_q = MOTOR_NOMINAL.L_q   * (1 + uniform(...));
        psi_f = MOTOR_NOMINAL.psi_f * (1 + uniform(...));
        motor_params_i = struct('R_s', R_s, 'L_d', L_d, 'L_q', L_q, 'psi_f', psi_f);
        
        % 2. 采样故障 (ε_R, ε_ψ)
        if rand() < 0.8
            eps_R = uniform(0, 0.5);
            eps_psi = uniform(0, 0.5);
        else
            eps_R = uniform(0.5, 1.0);
            eps_psi = uniform(0.5, 1.0);
        end
        
        % 3. 选择工况类型
        disturbance_type = randomly_choose({'speed_step', 'load_step', 'voltage_step'});
        
        % 4. 生成工况驱动函数（u_d(t), u_q(t), omega_e(t)）
        %    + 抖动参数 jitter_state
        [u_d_func, u_q_func, omega_e_func, jitter_state] = make_disturbance(disturbance_type, rng);
        
        % 5. 仿真 X_ref（健康状态）
        rng_ref = ...;
        X_ref = simulate_window( ...
            motor_params_i, ...
            fault=[0, 0], ...
            u_d_func, u_q_func, omega_e_func, ...
            rng_ref);
        
        % 6. 仿真 X_diag（当前状态）
        rng_diag = ...;
        X_diag = simulate_window( ...
            motor_params_i, ...
            fault=[eps_R, eps_psi], ...
            u_d_func, u_q_func, omega_e_func, ...   % 同样的工况！
            rng_diag);
        
        % 7. 归一化到 per-unit
        X_ref = normalize_to_pu(X_ref);
        X_diag = normalize_to_pu(X_diag);
        
        % 8. 存储
        X_ref_all(i, :, :)  = X_ref;
        X_diag_all(i, :, :) = X_diag;
        y_all(i, :) = [eps_R, eps_psi];
        motor_params_all(i) = motor_params_i;
        disturbance_type_all{i} = disturbance_type;
    end
    
    % 保存
    save(output_file, 'X_ref_all', 'X_diag_all', 'y_all', 'motor_params_all', 'disturbance_type_all', '-v7.3');
end
```

### 7.2 simulate_window 函数核心

```matlab
function X = simulate_window(motor_params, fault, u_d_func, u_q_func, omega_e_func, noise_rng)
    
    % 注入故障
    R_s_used   = motor_params.R_s   * (1 + fault(1));
    L_d_used   = motor_params.L_d;
    L_q_used   = motor_params.L_q;
    psi_f_used = motor_params.psi_f * (1 - fault(2));
    
    % 稳态初始条件
    [i_d_0, i_q_0] = steady_state_currents(R_s_used, L_d_used, L_q_used, psi_f_used, ...
                                             u_d_func, u_q_func, omega_e_func, 0);
    
    % 数值积分（用 ode45 或者 Simulink 的 Continuous solver）
    t_span = [0, T_WINDOW * DT];   % [0, 0.03]
    t_eval = 0 : DT : (T_WINDOW-1)*DT;
    
    dydt = @(t, y) [
        (u_d_func(t) - R_s_used * y(1) + omega_e_func(t) * L_q_used * y(2)) / L_d_used;
        (u_q_func(t) - R_s_used * y(2) - omega_e_func(t) * L_d_used * y(1) - omega_e_func(t) * psi_f_used) / L_q_used;
    ];
    
    [t_out, y_out] = ode45(dydt, t_eval, [i_d_0; i_q_0]);
    
    % 提取信号
    i_d = y_out(:, 1);
    i_q = y_out(:, 2);
    
    % 计算驱动信号在采样点的值
    u_d = arrayfun(u_d_func, t_out);
    u_q = arrayfun(u_q_func, t_out);
    omega_e = arrayfun(omega_e_func, t_out);
    
    % 加电流测量噪声
    sigma = 0.003 * I_base;
    i_d = i_d + sigma * randn(size(i_d));
    i_q = i_q + sigma * randn(size(i_q));
    
    % 堆叠成 [T, 5]
    X = [u_d, u_q, i_d, i_q, omega_e];
end
```

### 7.3 输出文件格式（必须严格遵守）

```matlab
% train.mat 结构:
%   X_ref:  (2000, 300, 5)  single 或 double
%   X_diag: (2000, 300, 5)  single 或 double
%   y:      (2000, 2)       single 或 double
%   motor_params: 2000 × 1 struct array, 含 R_s, L_d, L_q, psi_f
%   disturbance_type: 2000 × 1 cell, 字符串
%
% 全部归一化（除 motor_params 是物理单位）
% 第二维度是时间，第三维度是通道
% 通道顺序严格: [u_d, u_q, i_d, i_q, omega_e]

% 保存命令:
save('train.mat', 'X_ref', 'X_diag', 'y', 'motor_params', 'disturbance_type', '-v7.3');
```

⚠️ 用 `-v7.3` HDF5 格式，**不要**用旧的 `-v7` 格式（5GB+ 的数组在 v7 下会失败）。

---

## §8 验证 checklist

你完成数据生成后，请按这个 checklist 自检。每一条都做完再交付。

### 8.1 形状检查

```matlab
data = load('train.mat');
assert(isequal(size(data.X_ref), [2000, 300, 5]),  'X_ref 形状错!');
assert(isequal(size(data.X_diag), [2000, 300, 5]), 'X_diag 形状错!');
assert(isequal(size(data.y), [2000, 2]),           'y 形状错!');
fprintf('✅ 形状检查通过\n');
```

### 8.2 数值范围检查

```matlab
% 归一化后的信号应在合理范围
assert(all(abs(data.X_ref(:)) < 3),  'X_ref 数值过大，归一化可能错');
assert(all(abs(data.X_diag(:)) < 3), 'X_diag 数值过大');
assert(all(data.y(:) >= 0 & data.y(:) <= 1), 'y 不在 [0,1] 范围');

% 故障分布检查
heavy_fault_ratio = mean(data.y(:, 1) > 0.5);
assert(abs(heavy_fault_ratio - 0.2) < 0.05, '重故障比例偏离 20%');
fprintf('✅ 数值范围检查通过\n');
```

### 8.3 物理 sanity check

**最重要的检查**：仿真出的信号是否符合 d-q 方程？

```matlab
% 随机选 5 个样本，用 X_ref 上每个时刻的 (u_d, u_q, i_d, i_q, ω_e) 
% 算物理方程残差，应该非常小（仅由 ODE 数值积分误差导致）

for k = 1:5
    idx = randi(2000);
    sample = squeeze(data.X_ref(idx, :, :));  % (300, 5)
    motor = data.motor_params(idx);
    
    % 反归一化到物理单位
    u_d = sample(:, 1) * U_base;
    u_q = sample(:, 2) * U_base;
    i_d = sample(:, 3) * I_base;
    i_q = sample(:, 4) * I_base;
    omega_e = sample(:, 5) * omega_base;
    
    % 计算 di/dt（中心差分）
    di_d_dt = (i_d(3:end) - i_d(1:end-2)) / (2 * DT);
    di_q_dt = (i_q(3:end) - i_q(1:end-2)) / (2 * DT);
    
    % d-q 方程残差（X_ref 是健康状态 ε=0）
    r_d = u_d(2:end-1) - motor.R_s * i_d(2:end-1) - motor.L_d * di_d_dt + omega_e(2:end-1) .* motor.L_q .* i_q(2:end-1);
    r_q = u_q(2:end-1) - motor.R_s * i_q(2:end-1) - motor.L_q * di_q_dt - omega_e(2:end-1) .* motor.L_d .* i_d(2:end-1) - omega_e(2:end-1) * motor.psi_f;
    
    % 残差应该接近 0 (只有噪声 + 数值误差)
    fprintf('Sample %d: max|r_d|=%.4f, max|r_q|=%.4f\n', idx, max(abs(r_d)), max(abs(r_q)));
    assert(mean(abs(r_d)) < 0.1 * U_base, 'r_d 残差过大，仿真可能错');
    assert(mean(abs(r_q)) < 0.1 * U_base, 'r_q 残差过大，仿真可能错');
end
fprintf('✅ 物理 sanity check 通过\n');
```

### 8.4 X_ref 和 X_diag 的差异检查

```matlab
% X_ref 是健康（ε=0），X_diag 有故障——两个应该看起来不一样
% 但工况是相同的，所以宏观形态应该接近

idx = randi(2000);
diff = squeeze(data.X_diag(idx, :, :)) - squeeze(data.X_ref(idx, :, :));
fprintf('Sample %d: 平均差异 = %.4f, ε=[%.2f, %.2f]\n', ...
        idx, mean(abs(diff(:))), data.y(idx, 1), data.y(idx, 2));

% 差异应该跟 ε 大小相关
if data.y(idx, 1) > 0.3 || data.y(idx, 2) > 0.3
    assert(mean(abs(diff(:))) > 0.01, '故障明显但 X_ref 和 X_diag 差异太小');
end
fprintf('✅ X_ref vs X_diag 差异检查通过\n');
```

### 8.5 工况分布检查

```matlab
counts = zeros(3, 1);
for i = 1:length(data.disturbance_type)
    switch data.disturbance_type{i}
        case 'speed_step',   counts(1) = counts(1) + 1;
        case 'load_step',    counts(2) = counts(2) + 1;
        case 'voltage_step', counts(3) = counts(3) + 1;
    end
end
fprintf('工况分布: speed=%d, load=%d, voltage=%d\n', counts(1), counts(2), counts(3));
% 应该大致均等
assert(all(counts > 0.25 * length(data.disturbance_type)), '某工况比例太低');
fprintf('✅ 工况分布检查通过\n');
```

### 8.6 跟 Python pilot 对照（信号量级）

```matlab
% 归一化后的信号统计应跟 Python pilot 接近:
% 参考: train 的 X mean=0.099, std=0.431
mean_X = mean(data.X_diag(:));
std_X = std(data.X_diag(:));
fprintf('X_diag: mean=%.3f, std=%.3f\n', mean_X, std_X);
% 偏离过多可能意味着 U_base / I_base / omega_base 设置不一致
assert(abs(mean_X) < 0.3, '信号均值偏离 Python pilot 太多');
assert(std_X > 0.2 && std_X < 0.8, '信号标准差偏离 Python pilot 太多');
fprintf('✅ Python pilot 对齐检查通过\n');
```

---

## §9 跟 Python pilot 的对齐要求

### 9.1 必须严格相同的常量

| 常量 | 数值 | 单位 | 备注 |
|---|---|---|---|
| R_s (标称) | 1.0 | Ω | |
| L_d (标称) | 5e-3 | H | |
| L_q (标称) | 5e-3 | H | |
| ψ_f (标称) | 0.1 | Wb | |
| 极对数 p | 4 | - | |
| 采样率 | 10,000 | Hz | DT = 0.1 ms |
| 窗口长度 T | 300 | 步 | = 30 ms |
| U_base | 50.0 | V | per-unit 基值 |
| I_base | 10.0 | A | per-unit 基值 |
| omega_base | 1500 × 4 × 2π/60 ≈ 628.3 | rad/s | 1500 rpm × p × 2π/60 |
| 电压抖动 σ | 0.5 | V | |
| 电压抖动频率 | 200 | Hz | |
| 电流测量噪声 σ | 0.003 | pu | |

### 9.2 时序窗口分段必须一致

| 阶段 | 步范围 | 时间范围 |
|---|---|---|
| 初始稳态 | 0 ~ 100 | 0 ~ 10 ms |
| 扰动段 | 100 ~ 180 | 10 ~ 18 ms |
| 恢复段 | 180 ~ 300 | 18 ~ 30 ms |

### 9.3 通道顺序必须严格

```
索引 0: u_d (d 轴电压, per-unit)
索引 1: u_q (q 轴电压, per-unit)
索引 2: i_d (d 轴电流, per-unit)
索引 3: i_q (q 轴电流, per-unit)
索引 4: ω_e (电角速度, per-unit)
```

### 9.4 数据集划分要相互独立

train / val / test_id / test_ood_mid / test_ood_far **必须用不同的随机种子**，确保电机参数实例没有重复。

---

## §10 预实验教训摘要

这是我们 Python pilot 中**血泪学到的教训**。请认真读，避免你重蹈覆辙。

### 教训 1: 物理损失对 Δ 是 quadratic 敏感的

在 ±10% 扰动下，物理残差量级约 1e-3；在 ±30% 下约 1e-2。残差跟 Δ 是平方关系。

**对你的意义**：MATLAB 生成的数据**必须严格遵守 d-q 方程**——任何方程偏离（比如非理想效应没建模好）都会让 PINN 在训练时"以为 Δ 没学好"而徒劳学习。

### 教训 2: 稳态段需要小幅信号，不能"完全死寂"

如果稳态段（步 0~100）的信号完全是恒定的，attention 会学成"扰动段权重大，稳态段权重为零"的位置偏见——这破坏物理结构学习。

**对你的意义**：**电压抖动必须加**——这不是可选项。

### 教训 3: 初始条件必须是稳态解析解

如果初始 (i_d, i_q) = (0, 0)，前 50 步会被初始瞬态淹没，扰动段反而看不清。

**对你的意义**：每个窗口的初始电流必须用稳态解析解。

### 教训 4: σ=0.003 的电流测量噪声不能改

- σ 太大 → di/dt 有限差分被噪声放大（σ·√2/dt ≈ 42 倍 σ），物理损失永远收敛不到合理值
- σ 太小 → 跟真实工业不匹配，sim-to-real 失败

**对你的意义**：严格用 σ = 0.003 pu。

### 教训 5: 噪声不能加到 ODE 状态上

噪声只能加到"测量输出"上，不能在 ODE 积分时把 di_d/dt 加噪——会让 ODE 数值不稳定。

**对你的意义**：MATLAB 用 ode45 时，噪声在 `ode45` 调用结束后**叠加**到 `y_out` 上。

### 教训 6: 平滑阶跃必须用 C2 连续

我们用过硬阶跃（jump discontinuity），ode45 在阶跃点附近的步长被无限细化，仿真极慢。用 5 阶平滑后正常。

**对你的意义**：所有 u_d / u_q / ω_e 的阶跃必须用 5 阶平滑函数（或者用 Simulink 的 Rate Limiter 模块）。

### 教训 7: X_ref 和 X_diag 的相同性约束

X_ref 和 X_diag **同电机参数、同工况、不同噪声实例、不同故障**。

**对你的意义**：这是两阶段架构的核心前提。如果工况不一致，参考就不再起作用。

### 教训 8: 数据集大小是 2000/500/500/500/500

不要随意改大小。这是经过严肃考虑的：
- 2000 train: PINN 收敛所需的最小量
- 500 各 test：足以做 3 seeds 均值统计
- 太小会让评估方差不可靠，太大会让训练时间爆炸

### 教训 9: motor_params 是 ground truth，不喂网络

motor_params 字段是我们后续做 sanity check 用的（验证阶段 1 学到的 Δ 是否合理）。**不要直接喂给网络**——网络只能从 X_ref 反推 Δ。

如果你写错把 motor_params 喂网络了，那就是作弊（"上帝视角"）。

---

## §11 时间预算与里程碑

按重要性和难度排：

| 里程碑 | 工作内容 | 预计时间 |
|---|---|---|
| M1 | 搭建 d-q 仿真核心（公式 3、4，单个窗口仿真） | 1 天 |
| M2 | 工况设计（3 种扰动 + 抖动 + 平滑阶跃） | 1 天 |
| M3 | 故障注入 + 电机参数浮动 | 0.5 天 |
| M4 | 数据生成循环 + 输出格式 | 0.5 天 |
| M5 | **物理 sanity check（关键！）** | 0.5 天 |
| M6 | 跟 Python pilot 对齐验证 | 0.5 天 |
| M7 | 5 个数据集全生成完毕 | 0.5 天 |
| **总计** | | **~4-5 天全职** |

如果时间紧，**P1（磁饱和、死区时间）可以砍掉**，先用理想 d-q 模型走通流程。

---

## §12 交付清单

完成后请把以下东西放在一起交给我们：

```
matlab_data/
├── train.mat
├── val.mat  
├── test_id.mat
├── test_ood_mid.mat
├── test_ood_far.mat
├── generate_dataset.m         (主仿真脚本)
├── dq_simulator.m             (核心 d-q 仿真函数)
├── disturbance.m              (工况生成函数)
├── verify_dataset.m           (§8 的 sanity check 脚本)
├── README.md                  (你的简短使用说明)
└── physics_residual_log.txt   (§8.3 sanity check 的运行日志)
```

我们这边会写 .mat → .pt 转换脚本，让你的数据直接喂进现有 Python 训练 pipeline。

---

## §13 联系与同步

每个里程碑完成后**简短同步**：
- 数据生成完一个 split 后跑 §8 的 verify_dataset.m
- 把验证输出粘给我们
- 我们这边会用 Python 加载你的 .mat 文件做二次验证

**有任何疑问或者你的 MATLAB 实现跟我们文档冲突，立刻问，不要自己估计**。这些约束都是用预实验时间换来的，每一条都有具体理由。

祝顺利。
