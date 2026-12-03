"""
baseline_demag_pinn.py — 竞品复现 #2: Demagnetization-Severity PINN

═══ 出处 ═══
  Mazaheri-Tehrani, Faiz, Garaei, Kalhor, Lai. "Physics-Informed Neural Network
  Approach to Diagnosing Uniform Demagnetization Faults in PMSM." IEEE Access 2025.
  原文: 紧凑 MLP (2 隐层 ×32, swish) 预测 î_d, î_q; 损失 = W_data·L_data +
  W_ODE·L_ODE, d-q 电压方程作软约束; R_s,L_d,L_q 固定, λ_m (=磁链) 是唯一
  可学习物理参数, 与网络权重联合优化。在线估计 λ_m → 量化退磁严重度。
  关键: 这是唯一报告"参数失配 OOD"的竞品 (R_s/L_d/L_q 各 ±30%, 误差 <2.1%),
  也是本项目 ε_ψ (退磁) 通道最直接的物理对标。

═══ 公平适配 (写进论文如实) ═══
  原文是"单窗口在线估 λ_m", 不天然估 ε_R (R_s 固定)。为了和本项目"双通道严重度
  回归 + train/test OOD 协议"公平对比, 做最小且诚实的扩展:
    1. 把可学习物理参数从 {λ_m} 扩成 {R_s 偏移, λ_m 偏移}, 对应 [ε_R, ε_ψ]
       (这正是原文 future work 点名的方向, 扩展合理且必要, 否则无法比 ε_R)。
    2. 输入用本项目相同 (X_ref, X_diag): X_ref(健康)定标称基线, X_diag 估严重度。
       原文用 commissioning λ_m 当基线, 这里等价用 X_ref。
    3. 物理损失 = d-q 电压方程积分残差 (用本项目相同的 per-unit 基准与积分口径,
       避免 di/dt 噪声放大; 与项目主线一致)。
    4. 训练/评测协议、3 seed、桶划分全部对齐本项目。
  ⚠️ 诚实边界: 原文是"在线、逐样本拟合", 本复现为可比改成"训练一个共享网络"。
     这对 Demag-PINN 略不利 (失去逐样本拟合的灵活), 但保证与本项目同口径对比。
     若要严格在线版, 需逐样本 L-BFGS, 成本极高且无法和 batch 训练的本项目对齐。

═══ 物理方程 (per-unit, 积分形式; 与项目 §2.4 一致) ═══
  q 轴: ∫u_q = R_used·∫i_q + L_q·Δi_q + L_d·∫(ω·i_d) + ψ_used·∫ω
  d 轴: ∫u_d = R_used·∫i_d + L_d·Δi_d − L_q·∫(ω·i_q)
  R_used = R0·(1+ΔR_LS)·(1+ε_R);  ψ_used = ψ0·(1+Δψ_LS)·(1−ε_ψ)
  Δ_LS 由 X_ref 用积分 LS 解出 (与本项目 v15 同一来源, 公平)。

用法:
  python baseline_demag_pinn.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
    --seeds 42 43 44 --epochs 120 --lam-phys 1.0 [--save-dir <dir>]
"""
import sys, os, math, time, argparse
import torch, torch.nn as nn, torch.optim as optim
import numpy as np


def load_split_any(data_dir, candidates):
    for name in candidates:
        p = os.path.join(data_dir, name)
        if os.path.exists(p):
            raw = torch.load(p, weights_only=False)
            return {"X_ref": raw["X_ref"], "X_diag": raw["X_diag"], "y": raw["y"]}, name
    return None, None


class DemagPINN(nn.Module):
    """
    照原文: 紧凑 MLP + swish, 但输出双严重度 [ε_R, ε_ψ] (原文单 λ_m 的扩展)。
    输入 concat(X_ref,X_diag) 经一个轻编码 (mean+last pooling) → MLP → sigmoid。
    物理约束在损失里 (见 total_loss)。
    """
    def __init__(self, in_ch=10, hidden=32, out_dim=2):
        super().__init__()
        # 轻量序列编码: 不抢物理风头, 照原文"紧凑"精神
        self.enc = nn.GRU(in_ch, hidden, batch_first=True)
        self.mlp = nn.Sequential(
            nn.Linear(hidden, hidden), nn.SiLU(),   # SiLU = swish
            nn.Linear(hidden, hidden), nn.SiLU(),
            nn.Linear(hidden, out_dim), nn.Sigmoid())
    def forward(self, x_ref, x_diag):
        x = torch.cat([x_ref, x_diag], dim=2)   # (B,300,10)
        h,_ = self.enc(x)                         # (B,300,32)
        return self.mlp(h[:, -1, :])              # (B,2)
    def num_params(self): return sum(p.numel() for p in self.parameters() if p.requires_grad)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42,43,44])
    ap.add_argument("--epochs", type=int, default=120)
    ap.add_argument("--lr", type=float, default=1e-3)
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--lam-phys", type=float, default=1.0, help="物理损失权重")
    ap.add_argument("--save-dir", default=None)
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from config import MOTOR_NOMINAL
    from data_adapter import load_matlab_split
    # 复用项目积分 LS 解 Δ (与 v15 同源, 保证物理输入公平)
    from test_scheme3_v13_pilot import solve_delta_LS_batch

    R0 = MOTOR_NOMINAL["R_s_0"]; Ld0=MOTOR_NOMINAL["L_d"]; Lq0=MOTOR_NOMINAL["L_q"]; ps0=MOTOR_NOMINAL["psi_f_0"]
    Ub=50.0; Ib=10.0; Wb=628.32; DT=1e-4
    # per-unit 物理基准缩放 (与项目一致)
    dev = torch.device("cpu")  # PINN 物理残差强制 CPU (与项目一致, MPS autograd 不稳)
    print(f"device = {dev} (PINN 物理残差强制 CPU)")

    def phys_residual(Xdiag, eps, delta):
        """积分形式 d-q 残差。Xdiag:(B,300,5)=[u_d,u_q,i_d,i_q,w] pu; eps,delta:(B,*)."""
        ud,uq,idc,iqc,w = [Xdiag[...,k] for k in range(5)]  # 各 (B,300)
        # 还原到物理量纲
        ud=ud*Ub; uq=uq*Ub; idc=idc*Ib; iqc=iqc*Ib; w=w*Wb
        def integ(z): return torch.cumsum(z,dim=1)[:, -1]*DT     # ∫ over window → (B,)
        dR, dLd, dLq, dps = delta[:,0],delta[:,1],delta[:,2],delta[:,3]
        epsR, epsP = eps[:,0], eps[:,1]
        R_used  = R0*(1+dR)*(1+epsR)
        Ld_used = Ld0*(1+dLd); Lq_used=Lq0*(1+dLq)
        ps_used = ps0*(1+dps)*(1-epsP)
        di_q = iqc[:, -1]-iqc[:, 0]; di_d = idc[:, -1]-idc[:, 0]
        # q 轴
        rq = integ(uq) - (R_used*integ(iqc) + Lq_used*di_q + Ld_used*integ(w*idc) + ps_used*integ(w))
        # d 轴
        rd = integ(ud) - (R_used*integ(idc) + Ld_used*di_d - Lq_used*integ(w*iqc))
        return rq, rd

    train = load_matlab_split(args.data_dir, "train")
    val   = load_matlab_split(args.data_dir, "val")
    MAIN = [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far")]
    data = {lab: load_matlab_split(args.data_dir, sp) for lab,sp in MAIN}
    dx,fx = load_split_any(args.data_dir, ["test_ood_xtm.pt","test_ood_xtm_v2.pt","test_xtm.pt"])
    de,fe = load_split_any(args.data_dir, ["test_ood_ext.pt","test_ood_ext_v2.pt","test_ext.pt"])
    if dx: data["xtm"]=dx; print(f"  + stress xtm←{fx}")
    if de: data["ext"]=de; print(f"  + stress ext←{fe}")
    BUCKETS = ["ID","mid","far"]+(["xtm"] if dx else [])+(["ext"] if de else [])
    DEV={"ID":"±10%","mid":"±20%","far":"±30%","xtm":"±40%","ext":"±50%"}

    Xr,Xd,Y = train["X_ref"],train["X_diag"],train["y"]
    n=Xr.size(0); B=args.batch; nb=(n+B-1)//B
    # 预解所有 split 的 LS Δ (X_ref → Δ), 避免训练中重复解
    print("预解积分 LS 的 Δ (从 X_ref)...")
    with torch.no_grad():
        dlt_tr = solve_delta_LS_batch(Xr)
        dlt = {b: solve_delta_LS_batch(data[b]["X_ref"]) for b in BUCKETS}
    def clr(ep,tot): return 1e-4+(args.lr-1e-4)*0.5*(1+math.cos(math.pi*ep/max(1,tot)))

    def train_one(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        m=DemagPINN().to(dev); opt=optim.Adam(m.parameters(),lr=args.lr); lf=nn.MSELoss()
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"]=clr(ep,args.epochs)
            lam = args.lam_phys*min(ep/20.0,1.0)   # warmup
            perm=torch.randperm(n)
            for b in range(nb):
                idx=perm[b*B:(b+1)*B]
                opt.zero_grad()
                out=m(Xr[idx],Xd[idx])
                Ldata=lf(out,Y[idx])
                rq,rd=phys_residual(Xd[idx], out, dlt_tr[idx])
                # 量级归一: 残差除以电压基准量级
                Lphys=((rq/Ub)**2+(rd/Ub)**2).mean()
                loss=Ldata+lam*Lphys
                loss.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step()
            if (ep+1)%30==0 or ep==0:
                m.eval()
                with torch.no_grad(): vmae=(m(val["X_ref"],val["X_diag"])-val["y"]).abs().mean().item()
                print(f"    seed{seed} ep{ep+1:3d}/{args.epochs} val_mae={vmae:.4f} Lphys={Lphys.item():.4f}")
        m.eval(); return m

    print("="*88); print(f"Demag-PINN 训练 (双通道扩展, 物理软约束 λ={args.lam_phys}); params≈{DemagPINN().num_params():,}")
    print("="*88)
    preds={b:[] for b in BUCKETS}; vpred=[]
    for s in args.seeds:
        m=train_one(s)
        if args.save_dir:
            os.makedirs(args.save_dir,exist_ok=True)
            torch.save({"state_dict":m.state_dict()}, os.path.join(args.save_dir,f"demagpinn_seed{s}.pt"))
        for b in BUCKETS:
            d=data[b]
            with torch.no_grad(): out=m(d["X_ref"],d["X_diag"])
            preds[b].append({"pred":out,"y":d["y"]})
        with torch.no_grad(): vpred.append((m(val["X_ref"],val["X_diag"]), val["y"]))

    def mae(b): return float(np.mean([(d["pred"]-d["y"]).abs().mean().item() for d in preds[b]]))
    def mae_ch(b,ch): return float(np.mean([(d["pred"][:,ch]-d["y"][:,ch]).abs().mean().item() for d in preds[b]]))
    vmae=float(np.mean([(p-y).abs().mean().item() for p,y in vpred]))

    print("\n"+"="*88)
    print(f"Demag-PINN 结果 (ε MAE, 3 seed 均值)   [val MAE={vmae:.4f}]")
    print("="*88)
    print(f"{'桶':<5s} | {'偏移':<6s} | {'总 MAE':<9s} | {'ε_R':<9s} | {'ε_ψ':<9s}")
    print("-"*88)
    for b in BUCKETS:
        print(f"{b:<5s} | {DEV[b]:<6s} | {mae(b):<9.4f} | {mae_ch(b,0):<9.4f} | {mae_ch(b,1):<9.4f}")
    print("-"*88)
    print("\n复制下面这行进对比表:")
    print(f"  Demag-PINN: ID={mae('ID'):.4f}  mid={mae('mid'):.4f}  far={mae('far'):.4f}"
          + (f"  xtm={mae('xtm'):.4f}" if 'xtm' in BUCKETS else "")
          + (f"  ext={mae('ext'):.4f}" if 'ext' in BUCKETS else ""))
    print("\n注: ε_ψ (退磁) 是该方法原生强项, 预期 ε_ψ 准、ε_R 弱 (原文 R_s 固定);")
    print("    若本项目融合在 ε_ψ 上接近它、在 ε_R 上和总 MAE 上超它, 即为公平胜出。")

if __name__ == "__main__":
    main()
