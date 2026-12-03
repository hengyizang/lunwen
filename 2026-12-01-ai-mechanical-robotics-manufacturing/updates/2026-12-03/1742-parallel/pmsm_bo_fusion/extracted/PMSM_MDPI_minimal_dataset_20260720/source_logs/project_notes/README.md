# V2' Pilot Experiment — All Batches

PMSM 故障诊断 V2' 架构预实验 (BO-Fusion-PINN 论文 pilot study)

## 目录结构

```
v2prime_pilot/
├── README.md                            ← 本文件 (项目总览)
├── requirements.txt
├── config.py                            ← 全部可调参数 + [MATLAB-SYNC] 标注
├── 【阶段 1.5: 仿真平台】
│   ├── dq_simulator.py                  ← PMSM d-q 数值积分 + 稳态初值
│   ├── disturbance.py                   ← 3 种扰动工况 + 电压抖动
│   ├── dataset_generator.py             ← 5 个 split 数据集生成
│   └── visualize_sim.py                 ← 仿真合理性 + sensitivity proxy 检查
├── models/【批次 1: 模型实现】
│   ├── lstm_baseline.py                 ← LSTM baseline
│   ├── attn_lstm.py                     ← AttentionLSTM (结构 A)
│   └── pinn_lstm.py                     ← PINN-LSTM + 双通道物理损失
├── sanity_check/【批次 1: 实现正确性验证】
│   ├── dataset.py                       ← 带噪正弦振幅估计任务
│   └── train_sanity.py                  ← 训练 + 4 条数值正确性判据
└── electric_motor_eval/【批次 2: V2' pilot 最终评估】
    ├── README.md                        ← 批次 2 详细说明
    ├── alignment_metrics.py             ← 5 种 attention-sensitivity 对齐度量
    ├── train_motor.py                   ← 3 模型 × N seeds 训练
    └── evaluate_v2prime.py              ← V2' 5 判据评估 + 最终报告
```

---

## 一次完整跑通的流程

```bash
conda activate cs441

# 阶段 1.5: 仿真平台
python dataset_generator.py        # ~11 秒
python visualize_sim.py            # 看图 + sensitivity proxy 双边判据

# 批次 1: 模型实现正确性
python sanity_check/dataset.py
python sanity_check/train_sanity.py    # ~50 秒 in M4，4 条判据应全过

# 批次 2: V2' pilot 最终评估
python electric_motor_eval/train_motor.py --seeds 42 43 44 --epochs 60
# ~15-30 分钟 in M4
python electric_motor_eval/evaluate_v2prime.py --seeds 42 43 44
# ~10 秒，输出 V2' 最终决策报告
```

详细说明见对应目录的 README。

---

## 各阶段交付状态

| 阶段 | 状态 | 通过判据 |
|---|---|---|
| 阶段 1.5 仿真平台 | ✅ M4 验证通过 | sensitivity median = 8.95 ∈ [3, 100] |
| 批次 1 模型实现 | ✅ M4 验证通过 | 4/4 数值正确性判据 |
| 批次 2 V2' 评估 | 🔄 待 M4 运行 | V2' 5 条 pilot 判据 |

---

## 关键设计决策（不可再改）

- **架构选择**：结构 A — Hidden state attention pooling（待批次 2 结果决定是否换 input attention）
- **任务类型**：故障严重度回归，双故障 R_s + ψ_f 同时
- **输出**：点估计
- **PMSM 模型**：理想 d-q，不含饱和谐波铁损
- **物理损失**：双通道 R_s + ψ_f 分解，w_R=0.5, w_psi=1
- **训练**：60 epochs, batch=32, lr=1e-3, grad clip max_norm=1, PINN warmup T=20
- **PINN 设备**：CPU 强制（autograd 在 MPS 上不稳定）

---

## 待 MATLAB 仿真对齐项

代码里所有 `[MATLAB-SYNC]` 标注的参数（集中在 `config.py`），等畅轩 MATLAB 仿真定下来后需统一替换：

- §2 MOTOR_NOMINAL：R_s, L_d, L_q, ψ_f, p, J
- §3 SAMPLING_RATE：10 kHz
- §8 PU_BASE
- §9 NOISE_CONFIG（pilot-only 简化值）
