"""
============================================================================
models/lstm_baseline.py — LSTM Baseline Model
============================================================================

最朴素的 LSTM 基线。结构：
    X(B, T, C_in) → LSTM(hidden=H) → 取最后时刻 h_T → MLP → 输出 (B, output_dim)

设计选择说明：
- 取最后时刻 h_T 作为序列表征（avg pooling 或 last 是两种常见做法，
  这里用 last 是为了跟 Attention-LSTM 的"加权聚合"形成清晰对照——
  pure LSTM 没有 attention，所以用 last）
- 单层 LSTM, hidden=64：小数据集小模型避免过拟合
- 输出层用 sigmoid 把输出夹到 [0, 1]（故障严重度 ε ∈ [0, 1]）
============================================================================
"""
import torch
import torch.nn as nn


class LSTMBaseline(nn.Module):
    """纯 LSTM 基线，无 attention，无物理约束。"""

    def __init__(self, input_dim: int = 5, hidden_dim: int = 64, output_dim: int = 2,
                 num_layers: int = 1, dropout: float = 0.0):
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

        # 输出 MLP（中间加一个非线性，避免直接线性投影丢信息）
        self.head = nn.Sequential(
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Linear(hidden_dim // 2, output_dim),
            nn.Sigmoid(),   # 故障严重度 ε ∈ [0, 1]
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        x: (B, T, C_in)
        Returns: (B, output_dim) — 故障严重度估计 [ε_R, ε_ψ]
        """
        # LSTM 输出 hidden state over time
        h_seq, (h_n, c_n) = self.lstm(x)   # h_seq: (B, T, H)
        # 取最后时刻
        h_last = h_seq[:, -1, :]            # (B, H)
        out = self.head(h_last)             # (B, output_dim)
        return out

    def num_params(self) -> int:
        return sum(p.numel() for p in self.parameters() if p.requires_grad)


if __name__ == "__main__":
    # smoke test
    model = LSTMBaseline(input_dim=5, hidden_dim=64, output_dim=2)
    x = torch.randn(8, 300, 5)
    y = model(x)
    print(f"LSTMBaseline:  input {tuple(x.shape)} → output {tuple(y.shape)}")
    print(f"  num params: {model.num_params():,}")
    print(f"  output range: [{y.min():.3f}, {y.max():.3f}] (应该在 [0,1] 内)")
