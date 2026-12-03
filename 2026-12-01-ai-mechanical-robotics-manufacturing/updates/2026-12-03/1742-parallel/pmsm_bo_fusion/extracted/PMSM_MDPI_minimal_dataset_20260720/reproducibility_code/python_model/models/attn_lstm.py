"""
============================================================================
models/attn_lstm.py — Attention-LSTM Model (结构 A: 1-D Time Attention Pooling)
============================================================================

结构 A（与项目锁定）：
    X(B, T, C_in) → LSTM(hidden=H) → h_seq(B, T, H)
                  → attention score α_t = softmax_t(MLP(h_t))    [B, T]
                  → 聚合表征 z = Σ_t α_t · h_t                   [B, H]
                  → MLP head → 输出 (B, output_dim)

关键设计点：
1. attention 是 1-D 时间权重 α ∈ R^T，softmax 沿时间维归一化（每个样本 Σ α_t = 1）
2. score 网络是简单的 2 层 MLP（Linear → tanh → Linear → scalar），不引入额外结构
3. forward 同时返回输出和 attention 权重，便于阶段 2.3 的可视化与 entropy 分析

⚠️ 实现正确性的关键检验（由阶段 2.3 Sanity Check 完成）：
   - softmax 必须沿时间维 (dim=1)，不能错沿 batch 维或 hidden 维
   - attention 权重 sum 必须 == 1（数值上 ≈ 1.000）
   - 在 Sanity Check 任务（带噪正弦振幅估计）上，attention 应聚焦在波峰附近
============================================================================
"""
import torch
import torch.nn as nn
import torch.nn.functional as F


class AttentionLSTM(nn.Module):
    """LSTM + 1-D 时间 Attention Pooling。"""

    def __init__(self, input_dim: int = 5, hidden_dim: int = 64, output_dim: int = 2,
                 num_layers: int = 1, attn_hidden: int = 32, dropout: float = 0.0):
        super().__init__()
        self.hidden_dim = hidden_dim
        self.num_layers = num_layers

        self.lstm = nn.LSTM(
            input_size=input_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0.0,
        )

        # Attention score 网络：对每个时间步 h_t ∈ R^H 输出一个标量分数
        # 结构：h_t → Linear(H → attn_hidden) → tanh → Linear(attn_hidden → 1) → score_t
        self.attn_score_net = nn.Sequential(
            nn.Linear(hidden_dim, attn_hidden),
            nn.Tanh(),
            nn.Linear(attn_hidden, 1),
        )

        # 输出 MLP
        self.head = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Linear(hidden_dim // 2, output_dim),
            nn.Sigmoid(),
        )

    def forward(self, x: torch.Tensor, return_attention: bool = False):
        """
        x: (B, T, C_in)
        Returns:
            out: (B, output_dim)
            attn (if return_attention): (B, T) — softmax 后的 attention 权重
        """
        # LSTM 编码
        h_seq, _ = self.lstm(x)                  # (B, T, H)

        # 计算 attention scores
        scores = self.attn_score_net(h_seq)      # (B, T, 1)
        scores = scores.squeeze(-1)              # (B, T)

        # Softmax 沿时间维归一化
        # ⚠️ 关键：dim=1 沿时间维，不要写错成 dim=0 (batch) 或 dim=-1
        # 在这里 dim=1 和 dim=-1 都对（因为 attn 是 2D），但显式写 dim=1 更清楚
        attn = F.softmax(scores, dim=1)          # (B, T)

        # 加权聚合
        # attn: (B, T) → (B, T, 1)，h_seq: (B, T, H)
        # weighted = (B, T, 1) × (B, T, H) → (B, T, H) → sum over T → (B, H)
        z = (attn.unsqueeze(-1) * h_seq).sum(dim=1)   # (B, H)

        out = self.head(z)                       # (B, output_dim)

        if return_attention:
            return out, attn
        return out

    def num_params(self) -> int:
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


def attention_entropy(attn: torch.Tensor, eps: float = 1e-9) -> torch.Tensor:
    """
    计算 attention 权重的 Shannon entropy（沿时间维）。
    attn: (B, T)
    返回: (B,) 每个样本的 entropy（单位：nat）

    用途：阶段 2.3 / 2.5 判断 attention 是否真的"聚焦"
    - entropy = log(T): 完全均匀（没学到聚焦）
    - entropy < 0.7 * log(T): 显著聚焦（v2.0 pilot 判据 1）
    """
    return -(attn * torch.log(attn + eps)).sum(dim=1)


if __name__ == "__main__":
    # smoke test + 关键正确性自检
    torch.manual_seed(0)
    model = AttentionLSTM(input_dim=5, hidden_dim=64, output_dim=2)
    x = torch.randn(8, 300, 5)
    y, attn = model(x, return_attention=True)

    print(f"AttentionLSTM:  input {tuple(x.shape)} → output {tuple(y.shape)}, attn {tuple(attn.shape)}")
    print(f"  num params: {model.num_params():,}")
    print(f"  output range: [{y.min():.3f}, {y.max():.3f}]")

    # 关键自检 1: attention 沿时间维 sum == 1
    attn_sum = attn.sum(dim=1)   # (B,)
    print(f"  attention sum per sample: mean={attn_sum.mean():.6f}, std={attn_sum.std():.2e}")
    assert torch.allclose(attn_sum, torch.ones_like(attn_sum), atol=1e-5), \
        "❌ attention 沿时间维 sum != 1，softmax 维度可能写错"
    print("  ✅ attention sum == 1 自检通过")

    # 关键自检 2: 初始化时 entropy 接近 log(T)（均匀分布）
    T = 300
    ent = attention_entropy(attn)
    ent_uniform = torch.log(torch.tensor(float(T)))
    print(f"  attention entropy: mean={ent.mean():.3f}, log(T)={ent_uniform:.3f}")
    print(f"  ratio = {(ent.mean() / ent_uniform).item():.3f} (初始化时应该接近 1.0)")
