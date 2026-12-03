"""
diagnose_phys_vs_data_gradient.py — PINN 物理损失为何无效的"优化几何"深度论证

回答负责人/导师级别的两个问题:
  [问题1] L_data 与 λ·L_phys 的量级比 + 梯度范数比 (分区域 ID/mid/far)
          —— loss 值比例 不等于 影响力比例, 决定优化的是梯度, 故两者都给。
  [问题2] 物理梯度 相对 数据梯度 的方向关系 = cos(g_data, g_phys)
          cos≈+1 同向: 物理在重复数据已做的事(数据已够好)→ 无用
          cos≈ 0 正交: 物理沿"等高线平行"推, 不改善不恶化, 仅轻微扰动
          cos< 0 反向: 物理对抗数据拟合, 把 ε 往误差变大方向拉
          分通道(ε_R/ε_ψ)、分区域、可选分训练阶段。

方法: 取(可指定 早期/收敛后)模型权重, 在各区域 batch 上,
      分别对 L_data 和 L_phys 反传得梯度向量, 算范数与余弦。
      用 true-Δ (排除 Δ 误差干扰, 给物理损失最有利条件)。

用法:
  python diagnose_phys_vs_data_gradient.py \
      --proj-root "..." --data-dir "..." --lambda-phys 0.5 --seed 42
"""
import sys, os, math, argparse
import torch, torch.optim as optim
import numpy as np

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--proj-root",required=True)
    ap.add_argument("--data-dir",required=True)
    ap.add_argument("--lambda-phys",type=float,default=0.5)
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--epochs-warm",type=int,default=60,
                    help="先训这么多 epoch 到收敛态, 再在该权重上测梯度几何")
    args=ap.parse_args()

    root=os.path.abspath(args.proj_root); mateval=os.path.join(root,"matlab_eval")
    for p in (mateval,root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0,p)
    import config as _cfg
    from config import MOTOR_NOMINAL
    from data_adapter import load_matlab_split
    from test_scheme3_v14_pilot import PINNLSTMShared_v14, total_scheme3_v14_loss, _physics_residual

    R0=MOTOR_NOMINAL["R_s_0"]; Ld0=MOTOR_NOMINAL["L_d"]; Lq0=MOTOR_NOMINAL["L_q"]; ps0=MOTOR_NOMINAL["psi_f_0"]
    def true_delta(mp):
        return torch.stack([(mp["R_s"]-R0)/R0,(mp["L_d"]-Ld0)/Ld0,
                            (mp["L_q"]-Lq0)/Lq0,(mp["psi_f"]-ps0)/ps0],1).float()

    train=load_matlab_split(args.data_dir,"train")
    regions={lab:load_matlab_split(args.data_dir,sp) for lab,sp in
             [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far")]}
    BATCH=64
    Xr,Xd,y=train["X_ref"],train["X_diag"],train["y"]
    dtr=true_delta(train["motor_params"])
    n=Xr.size(0); nb=(n+BATCH-1)//BATCH

    def cosine_lr(ep,tot,a,b): return b+(a-b)*0.5*(1+math.cos(math.pi*ep/max(1,tot)))

    # --- 先训到收敛态 (用 true-Δ, 给物理最有利条件) ---
    torch.manual_seed(args.seed); np.random.seed(args.seed)
    m=PINNLSTMShared_v14(5,64,2,4,0.5)
    opt=optim.Adam(m.parameters(),lr=1e-3)
    from test_scheme3_v13_pilot import warmup_lambda
    for ep in range(args.epochs_warm):
        m.train()
        for pg in opt.param_groups: pg["lr"]=cosine_lr(ep,args.epochs_warm,1e-3,1e-4)
        lam_ep=args.lambda_phys*warmup_lambda(ep,20)
        perm=torch.randperm(n)
        for b in range(nb):
            idx=perm[b*BATCH:(b+1)*BATCH]
            opt.zero_grad()
            out=m(Xr[idx],Xd[idx])
            L=total_scheme3_v14_loss(out,Xd[idx],y[idx],lambda_phys=lam_ep,
                                     auto_ode_weight=True, delta_override=dtr[idx])
            L["total"].backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),1.0)
            opt.step()
    m.eval()
    print(f"(已训 {args.epochs_warm} epoch 到收敛态, λ_phys={args.lambda_phys}, true-Δ)\n")

    def grad_vec(loss):
        m.zero_grad()
        g=torch.autograd.grad(loss, [p for p in m.parameters() if p.requires_grad],
                              retain_graph=True, allow_unused=True)
        return torch.cat([gi.reshape(-1) for gi in g if gi is not None])

    print("="*100)
    print("[问题1+2] 物理损失 vs 数据损失: 量级比 & 梯度方向 (收敛态, 各区域整批)")
    print("="*100)
    print(f"{'区域':<6s} | {'L_data':<9s} | {'λ·L_phys':<10s} | {'loss比':<8s} | "
          f"{'|g_data|':<9s} | {'|g_phys|':<9s} | {'grad比':<8s} | {'cos(全)':<8s}")
    print("-"*100)
    rows={}
    for lab,d in regions.items():
        xr,xd,yy=d["X_ref"],d["X_diag"],d["y"]
        dt=true_delta(d["motor_params"])
        out=m(xr,xd)
        eps=out["eps_diag"]
        # L_data (等权两通道)
        Ld_ = (eps-yy).abs().mean()
        # L_phys (物理导出权重, 复用损失函数内部逻辑: 直接调用拿 loss_phys)
        Lp_full=total_scheme3_v14_loss(out,xd,yy,lambda_phys=1.0,
                                       auto_ode_weight=True,delta_override=dt)
        Lp_ = Lp_full["loss_phys"]
        lamLp = args.lambda_phys*Lp_
        g_data=grad_vec(Ld_)
        g_phys=grad_vec(Lp_)
        cos=torch.dot(g_data,g_phys)/(g_data.norm()*g_phys.norm()+1e-12)
        rows[lab]=(Ld_.item(),lamLp.item(),g_data.norm().item(),g_phys.norm().item(),cos.item())
        print(f"{lab:<6s} | {Ld_.item():<9.4f} | {lamLp.item():<10.4f} | "
              f"{lamLp.item()/Ld_.item():<8.2f} | {g_data.norm().item():<9.4f} | "
              f"{g_phys.norm().item():<9.4f} | {g_phys.norm().item()/g_data.norm().item():<8.2f} | {cos.item():+.3f}")
    print("-"*100)

    # --- 分通道余弦: 只对 ε_R 数据损失 vs 物理, 只对 ε_ψ 数据损失 vs 物理 ---
    print("\n分通道梯度方向 cos(g_data_通道, g_phys):")
    print(f"{'区域':<6s} | {'cos(ε_R数据, 物理)':<20s} | {'cos(ε_ψ数据, 物理)':<20s}")
    print("-"*60)
    for lab,d in regions.items():
        xr,xd,yy=d["X_ref"],d["X_diag"],d["y"]
        dt=true_delta(d["motor_params"])
        out=m(xr,xd); eps=out["eps_diag"]
        gR=grad_vec((eps[:,0]-yy[:,0]).abs().mean())
        gP=grad_vec((eps[:,1]-yy[:,1]).abs().mean())
        Lp_=total_scheme3_v14_loss(out,xd,yy,lambda_phys=1.0,
                                   auto_ode_weight=True,delta_override=dt)["loss_phys"]
        gphys=grad_vec(Lp_)
        cR=torch.dot(gR,gphys)/(gR.norm()*gphys.norm()+1e-12)
        cP=torch.dot(gP,gphys)/(gP.norm()*gphys.norm()+1e-12)
        print(f"{lab:<6s} | {cR.item():+.3f}{'':<15s} | {cP.item():+.3f}")
    print("-"*60)

    print("\n判读 (回答负责人):")
    print(" 问题1 量级比: 'loss比'和'grad比' = λ·L_phys / L_data。")
    print("   若 grad比 << 1: 物理梯度被数据梯度淹没, 几乎不影响优化 → 物理'声音太小'。")
    print("   若 grad比 ~1 但结果没变好: 看方向(问题2)。")
    print(" 问题2 cos(全) 是核心:")
    print("   cos≈+1 → 物理与数据同向: 数据已够好, 物理重复, 无增量信息。")
    print("   cos≈ 0 → 物理与数据正交: 沿等高线平行推, 不好不坏, 仅扰动(最可能)。")
    print("   cos< 0 → 物理对抗数据: 把 ε 往误差变大方向拉, 有害。")
    print(" 分通道 cos: 看物理梯度对 ε_R / ε_ψ 哪个通道更同向/更对抗。")

if __name__=="__main__":
    main()
