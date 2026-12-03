"""
baseline_sasen.py — 竞品复现 #1: SASEN (Self-Attention Severity Estimation)

═══ 出处 ═══
  Lee, Jeong, Kim, Kim. "Severity Estimation for Interturn Short-Circuit and
  Demagnetization Faults through Self-Attention Network." Sensors 22(12) 4639, 2022.
  原文: Transformer encoder-decoder + 多头自注意力, 双输出连续严重度回归
  (ISCF severity + demagnetization severity), 纯数据驱动 (无物理约束)。
  —— 这是已发表方法里和本项目 [ε_R, ε_ψ] 双通道严重度回归"结构最像"的纯数据基线。

═══ 公平性声明 (写进论文必须如实) ═══
  原文输入是 3 相正/负序电压电流 (PSV/PSC/NSV/NSC), 由 3 相信号带通滤波得到。
  本项目数据是 d-q 帧 (无 3 相原始信号可重算正负序)。最干净、最公平的适配是:
  把原文"序列特征 → Transformer encoder-decoder → 双严重度"的架构原样保留,
  输入改为本项目相同的 (X_ref, X_diag) 5 通道 d-q 窗口 (沿通道维 concat → 10 通道),
  与本项目所有 paired baseline 完全相同的信息口径。架构 (d_model=64, 8 heads,
  2 层, L2 损失) 严格照原文。这样比的是"自注意力回归器 vs 本项目方法",信息对等。
  ⚠️ 注意: 原文的部分判别力来自正负序分量 (依赖不对称/谐波); 本项目理想 d-q 仿真
  无谐波, 故 SASEN 在本数据上可能低于其原文报告精度 —— 这点对 SASEN 不利,
  论文须注明 (避免"赢得不明不白")。

═══ 与本项目完全一致的口径 ═══
  · 输入 (X_ref, X_diag) concat → (B,300,10); 双输出 [ε_R, ε_ψ] sigmoid
  · train 训练, val 报 (本身无 α 要选), test 三档 + stress 桶报
  · 3 seed (42/43/44), MSE 损失, lr/epoch 对齐本项目 paired baseline (120ep, lr 5e-4)

用法:
  python baseline_sasen.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
    --seeds 42 43 44 --epochs 120 [--save-dir <dir>]
"""
import sys, os, math, time, argparse, glob
import torch, torch.nn as nn, torch.nn.functional as F, torch.optim as optim
import numpy as np


# ───────────────────────── SASEN 模型 (照原文架构) ─────────────────────────
class PositionalEncoding(nn.Module):
    def __init__(self, d_model, max_len=400):
        super().__init__()
        pe = torch.zeros(max_len, d_model)
        pos = torch.arange(0, max_len).unsqueeze(1).float()
        div = torch.exp(torch.arange(0, d_model, 2).float() * (-math.log(10000.0)/d_model))
        pe[:, 0::2] = torch.sin(pos*div); pe[:, 1::2] = torch.cos(pos*div)
        self.register_buffer("pe", pe.unsqueeze(0))
    def forward(self, x):  # x: (B,T,d)
        return x + self.pe[:, :x.size(1)]


class SASEN(nn.Module):
    """
    自注意力严重度估计网络。输入 (B,300,10)=concat(X_ref,X_diag), 输出 (B,2).
    Transformer encoder (多头自注意力) + decoder query 聚合 → 双严重度回归。
    d_model=64, nhead=8, 2 层, 照原文规模。
    """
    def __init__(self, in_ch=10, d_model=64, nhead=8, nlayers=2, out_dim=2, ff=128, drop=0.1):
        super().__init__()
        self.inp = nn.Linear(in_ch, d_model)
        self.pos = PositionalEncoding(d_model)
        enc = nn.TransformerEncoderLayer(d_model=d_model, nhead=nhead, dim_feedforward=ff,
                                         dropout=drop, batch_first=True, activation="gelu")
        self.encoder = nn.TransformerEncoder(enc, num_layers=nlayers)
        # decoder: 用一个可学习 query 对编码序列做 cross-attention 聚合 (替代原文 decoder)
        self.query = nn.Parameter(torch.randn(1, 1, d_model)*0.02)
        self.cross = nn.MultiheadAttention(d_model, nhead, dropout=drop, batch_first=True)
        self.head = nn.Sequential(nn.Linear(d_model, d_model//2), nn.GELU(),
                                  nn.Linear(d_model//2, out_dim), nn.Sigmoid())
    def forward(self, x_ref, x_diag):
        x = torch.cat([x_ref, x_diag], dim=2)        # (B,300,10)
        h = self.pos(self.inp(x))                     # (B,300,64)
        h = self.encoder(h)                           # (B,300,64)
        q = self.query.expand(x.size(0), -1, -1)      # (B,1,64)
        z, _ = self.cross(q, h, h)                    # (B,1,64)
        return self.head(z.squeeze(1))                # (B,2)
    def num_params(self): return sum(p.numel() for p in self.parameters() if p.requires_grad)


def load_split_any(data_dir, candidates):
    for name in candidates:
        p = os.path.join(data_dir, name)
        if os.path.exists(p):
            raw = torch.load(p, weights_only=False)
            return {"X_ref": raw["X_ref"], "X_diag": raw["X_diag"], "y": raw["y"]}, name
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42,43,44])
    ap.add_argument("--epochs", type=int, default=120)
    ap.add_argument("--lr", type=float, default=5e-4)
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--save-dir", default=None, help="存 SASEN ckpt 的目录")
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    from data_adapter import load_matlab_split

    dev = torch.device("mps" if torch.backends.mps.is_available()
                       else ("cuda" if torch.cuda.is_available() else "cpu"))
    print(f"device = {dev}")

    train = load_matlab_split(args.data_dir, "train")
    val   = load_matlab_split(args.data_dir, "val")
    MAIN = [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far")]
    data = {lab: load_matlab_split(args.data_dir, sp) for lab,sp in MAIN}
    # stress 桶 (可选; 找不到就跳过)
    dx, fx = load_split_any(args.data_dir, ["test_ood_xtm.pt","test_ood_xtm_v2.pt","test_xtm.pt"])
    de, fe = load_split_any(args.data_dir, ["test_ood_ext.pt","test_ood_ext_v2.pt","test_ext.pt"])
    if dx: data["xtm"]=dx; print(f"  + stress xtm←{fx}")
    if de: data["ext"]=de; print(f"  + stress ext←{fe}")
    BUCKETS = ["ID","mid","far"] + (["xtm"] if dx else []) + (["ext"] if de else [])
    DEV = {"ID":"±10%","mid":"±20%","far":"±30%","xtm":"±40%","ext":"±50%"}

    Xr, Xd, Y = train["X_ref"].to(dev), train["X_diag"].to(dev), train["y"].to(dev)
    Xrv, Xdv, Yv = val["X_ref"].to(dev), val["X_diag"].to(dev), val["y"].to(dev)
    n = Xr.size(0); B = args.batch; nb = (n+B-1)//B
    def clr(ep,tot): return 1e-4+(args.lr-1e-4)*0.5*(1+math.cos(math.pi*ep/max(1,tot)))

    def train_one(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        m = SASEN().to(dev); opt = optim.Adam(m.parameters(), lr=args.lr); lf = nn.MSELoss()
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"]=clr(ep,args.epochs)
            perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*B:(b+1)*B]
                opt.zero_grad(); out = m(Xr[idx], Xd[idx]); loss = lf(out, Y[idx])
                loss.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),2.0); opt.step()
            if (ep+1)%30==0 or ep==0:
                m.eval()
                with torch.no_grad(): vmae=(m(Xrv,Xdv)-Yv).abs().mean().item()
                print(f"    seed{seed} ep{ep+1:3d}/{args.epochs} val_mae={vmae:.4f}")
        m.eval(); return m

    print("="*88); print(f"SASEN 训练 (照原文架构, 输入对齐本项目 paired 口径); params≈{SASEN().num_params():,}")
    print("="*88)
    preds = {b: [] for b in BUCKETS}; vpred=[]
    for s in args.seeds:
        m = train_one(s)
        if args.save_dir:
            os.makedirs(args.save_dir, exist_ok=True)
            torch.save({"state_dict":m.state_dict()}, os.path.join(args.save_dir, f"sasen_seed{s}.pt"))
        for b in BUCKETS:
            d = data[b]
            with torch.no_grad(): out = m(d["X_ref"].to(dev), d["X_diag"].to(dev)).cpu()
            preds[b].append({"pred": out, "y": d["y"]})
        with torch.no_grad(): vpred.append((m(Xrv,Xdv).cpu(), val["y"]))

    def mae(b): return float(np.mean([(d["pred"]-d["y"]).abs().mean().item() for d in preds[b]]))
    def mae_ch(b,ch): return float(np.mean([(d["pred"][:,ch]-d["y"][:,ch]).abs().mean().item() for d in preds[b]]))
    vmae = float(np.mean([(p-y).abs().mean().item() for p,y in vpred]))

    print("\n" + "="*88)
    print(f"SASEN 结果 (ε MAE, 3 seed 均值)   [val MAE={vmae:.4f}]")
    print("="*88)
    print(f"{'桶':<5s} | {'偏移':<6s} | {'总 MAE':<9s} | {'ε_R':<9s} | {'ε_ψ':<9s}")
    print("-"*88)
    for b in BUCKETS:
        print(f"{b:<5s} | {DEV[b]:<6s} | {mae(b):<9.4f} | {mae_ch(b,0):<9.4f} | {mae_ch(b,1):<9.4f}")
    print("-"*88)
    print("\n复制下面这行进对比表 (far 档总 MAE 是关键对标点):")
    print(f"  SASEN: ID={mae('ID'):.4f}  mid={mae('mid'):.4f}  far={mae('far'):.4f}"
          + (f"  xtm={mae('xtm'):.4f}" if 'xtm' in BUCKETS else "")
          + (f"  ext={mae('ext'):.4f}" if 'ext' in BUCKETS else ""))

if __name__ == "__main__":
    main()
