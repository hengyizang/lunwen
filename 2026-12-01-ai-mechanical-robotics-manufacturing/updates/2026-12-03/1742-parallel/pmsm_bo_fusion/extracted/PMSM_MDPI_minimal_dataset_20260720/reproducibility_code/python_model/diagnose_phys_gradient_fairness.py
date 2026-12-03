"""
diagnose_phys_gradient_fairness.py — 绝对公平的物理梯度有效性检查

═══ 这个脚本要回答的核心问题 ═══
  我们的 PINN proposal 想证明: 物理约束(d-q 方程)真的"懂"故障规律, 不是摆设。
  之前 §10.2 比的是 cos(g_phys, ideal) vs cos(g_data, ideal) —— 这个比较"不公平":
    g_data 用 ε 标签算, ideal 也用 ε 标签算, 两者同源 → cos 天生高(平凡), 对数据有利。

  本脚本改用【绝对公平】的判据 —— 只看 cos(g_phys, ideal) 的【绝对值】:
    g_phys = 物理 ODE 残差损失 对网络参数的梯度。它【完全不看 ε 标签】, 纯从 d-q
             方程残差算出。
    ideal  = 用【真值 ε 标签】的数据损失 对网络参数的梯度 = 指向真理的方向。
    若 cos(g_phys, ideal) 高 → 物理方程(不看答案)自己就能指出接近真值的方向
             = 物理真的【独立地懂规律】。这才是 PINN 物理有效性的硬证据。
    g_phys 没用到标签却能指向真值, 这个"接近"是真本事, 不是同源平凡性。

═══ 三个量 (分通道 ε_R/ε_ψ, 分偏移档, 扫 λ, 2 seed) ═══
  [主] cos(g_phys_v15, ideal) —— 物理梯度的绝对方向质量。核心论断。
  [参照] cos(g_data_v13, ideal) —— 纯数据梯度方向(注: 与ideal同源, 天生偏高, 仅作下界参照,
         不作"物理要打败的对象")。
  [趋势] 上述两者在 ψ vs R、域内 vs 域外 如何变 —— 呼应通道选择性。

═══ 为什么 cos 与 λ 无关、却仍扫 λ ═══
  cos 只看方向, λ 只缩放 g_phys 长度不改方向 → cos(g_phys,ideal) 理论上与 λ 无关。
  但【模型权重本身】随 λ 变(大 λ 训出的模型不同) → g_phys/ideal 都在不同权重点算。
  扫 λ∈{0.5,5,20,30,40} 确认: 物理梯度方向质量在不同训练强度下是否稳健。
  (回应 靖楷 关切: 小 λ 物理占比低, 要在大 λ 下也验证。)

═══ 严谨性控制 ═══
  · v13 与 v15 用【同一 Δ 来源】(默认 true-Δ, 与甜点区诊断一致) → 排除 Δ 质量混淆。
  · ideal/g_phys 都对【同一组网络参数】求导, 同一基准, cos 可比。
  · 分通道: ε_R 物理梯度走 d 轴残差, ε_ψ 走 q 轴残差 (与 v15 轴-通道对齐一致)。
  · 2 seed (靖楷指定, 省时)。

用法:
  python diagnose_phys_gradient_fairness.py \
      --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
      --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
      --seeds 42 43 --lambdas 0.5 5 20 30 40
"""
import sys, os, math, argparse
import torch, torch.optim as optim
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43])
    ap.add_argument("--lambdas", nargs="+", type=float, default=[0.5, 5.0, 20.0, 30.0, 40.0])
    ap.add_argument("--epochs", type=int, default=120)
    ap.add_argument("--no-plot", action="store_true")
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    import config as _cfg
    from config import MOTOR_NOMINAL, PU_BASE, DT
    from data_adapter import load_matlab_split
    from test_scheme3_v13_pilot import PINNLSTMShared_v13, warmup_lambda
    from test_scheme3_v15_pilot import (PINNLSTMShared_v15, total_scheme3_v15_loss,
                                        _build_cum, _residual_q, _residual_d)

    R0 = MOTOR_NOMINAL["R_s_0"]; Ld0 = MOTOR_NOMINAL["L_d"]
    Lq0 = MOTOR_NOMINAL["L_q"]; ps0 = MOTOR_NOMINAL["psi_f_0"]

    def true_delta(mp):
        return torch.stack([(mp["R_s"]-R0)/R0, (mp["L_d"]-Ld0)/Ld0,
                            (mp["L_q"]-Lq0)/Lq0, (mp["psi_f"]-ps0)/ps0], 1).float()

    # ---------- 数据 ----------
    train = load_matlab_split(args.data_dir, "train")
    regions = {lab: load_matlab_split(args.data_dir, sp) for lab, sp in
               [("ID", "test_id"), ("mid", "test_ood_mid"), ("far", "test_ood_far")]}
    Xr, Xd, Y = train["X_ref"], train["X_diag"], train["y"]
    dtr = true_delta(train["motor_params"])
    n = Xr.size(0); BATCH = 32; nb = (n + BATCH - 1)//BATCH
    def clr(ep, tot, a, b): return b + (a-b)*0.5*(1+math.cos(math.pi*ep/max(1, tot)))

    # ---------- 训练器 ----------
    def train_v13(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        m = PINNLSTMShared_v13(5, 64, 2, 4, 0.5); opt = optim.Adam(m.parameters(), lr=1e-3)
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"] = clr(ep, args.epochs, 1e-3, 1e-4)
            perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*BATCH:(b+1)*BATCH]
                opt.zero_grad(); out = m(Xr[idx], Xd[idx])
                loss = (out["eps_diag"] - Y[idx]).abs().mean(); loss.backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        m.eval(); return m

    def train_v15(seed, lam):
        torch.manual_seed(seed); np.random.seed(seed)
        m = PINNLSTMShared_v15(5, 64, 2, 4, 0.5); opt = optim.Adam(m.parameters(), lr=1e-3)
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"] = clr(ep, args.epochs, 1e-3, 1e-4)
            lam_ep = lam * warmup_lambda(ep, 20)
            perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*BATCH:(b+1)*BATCH]
                opt.zero_grad(); out = m(Xr[idx], Xd[idx])
                L = total_scheme3_v15_loss(out, Xd[idx], Y[idx], lambda_phys=lam_ep,
                                           auto_axis_weight=True, delta_override=dtr[idx])
                L["total"].backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
        m.eval(); return m

    # ---------- 梯度工具 ----------
    def gvec(m, loss):
        m.zero_grad()
        g = torch.autograd.grad(loss, [p for p in m.parameters() if p.requires_grad],
                                retain_graph=True, allow_unused=True)
        return torch.cat([gi.reshape(-1) for gi in g if gi is not None])

    def cos(a, b): return (torch.dot(a, b)/(a.norm()*b.norm()+1e-12)).item()

    # ideal 梯度: 用真值 ε 标签的【单通道】数据损失梯度 (指向真理)
    def g_ideal(m, d, ch):
        out = m(d["X_ref"], d["X_diag"]); eps = out["eps_diag"]
        return gvec(m, (eps[:, ch] - d["y"][:, ch]).abs().mean())

    # 物理梯度: 分通道. ε_R←d轴残差, ε_ψ←q轴残差 (与 v15 一致). 不含 ε 标签.
    def g_phys_channel(m, d, ch, dt):
        out = m(d["X_ref"], d["X_diag"]); eps = out["eps_diag"]
        c = _build_cum(d["X_diag"])
        dR = dt[:, 0:1]; dLd = dt[:, 1:2]; dLq = dt[:, 2:3]; dps = dt[:, 3:4]
        eR = eps[:, 0:1]; epsi = eps[:, 1:2]
        if ch == 0:  # ε_R ← d 轴
            r = _residual_d(c, dR, dLd, dLq, eR)
        else:        # ε_ψ ← q 轴 (ε_R 用 detach, 与 v15 同)
            r = _residual_q(c, dR, dLd, dLq, dps, eR.detach(), epsi)
        return gvec(m, (r**2).mean())

    # v13 数据梯度 (单通道, 当前预测) —— 参照, 与 ideal 同源故天生偏高
    def g_data_channel(m, d, ch):
        out = m(d["X_ref"], d["X_diag"]); eps = out["eps_diag"]
        return gvec(m, (eps[:, ch] - d["y"][:, ch]).abs().mean())

    CHN = [(0, "ε_R"), (1, "ε_ψ")]
    LABS = ["ID", "mid", "far"]

    # ============ 主循环: 每个 seed, 训 v13 + 各 λ 的 v15 ============
    # 收集: cos_phys[lam][region][ch] = list over seeds
    cos_phys = {lam: {lab: {ch: [] for ch, _ in CHN} for lab in LABS} for lam in args.lambdas}
    cos_data13 = {lab: {ch: [] for ch, _ in CHN} for lab in LABS}   # v13 参照(与λ无关)

    for s in args.seeds:
        print(f"\n[seed {s}] 训练 v13(纯数据)...", flush=True)
        m13 = train_v13(s)
        # v13 参照: cos(g_data_v13, ideal). 注意在 v13 上 g_data 与 ideal 完全相同
        # (都是单通道真值标签损失) → cos≈1 平凡. 故参照改测: v13 物理梯度 vs ideal,
        # 即"纯数据训练出的模型, 其物理残差梯度是否也指向真值"——更有意义的参照.
        for lab in LABS:
            d = regions[lab]; dt = true_delta(d["motor_params"])
            for ch, _ in CHN:
                gi = g_ideal(m13, d, ch)
                gp = g_phys_channel(m13, d, ch, dt)
                cos_data13[lab][ch].append(cos(gp, gi))

        for lam in args.lambdas:
            print(f"[seed {s}] 训练 v15 (λ={lam})...", flush=True)
            m15 = train_v15(s, lam)
            for lab in LABS:
                d = regions[lab]; dt = true_delta(d["motor_params"])
                for ch, _ in CHN:
                    gi = g_ideal(m15, d, ch)
                    gp = g_phys_channel(m15, d, ch, dt)
                    cos_phys[lam][lab][ch].append(cos(gp, gi))

    def ms(lst): return (float(np.mean(lst)), float(np.std(lst)))

    # ============ 输出 1: 核心表 —— cos(g_phys, ideal) 绝对值, v15 各 λ ============
    print("\n" + "="*100)
    print("【核心】cos(g_phys, ideal) 绝对值 —— 物理梯度(不看ε标签)能多接近真值方向")
    print("  高 = 物理方程独立地懂规律(真本事); 这是 PINN 物理有效性的公平证据")
    print(f"  ({len(args.seeds)} seed 均值±std; 物理梯度: ε_R←d轴, ε_ψ←q轴)")
    print("="*100)
    header = f"{'λ':<6s} | " + " | ".join(f"{lab}-{nm}" for lab in LABS for _, nm in CHN)
    print(header); print("-"*100)
    for lam in args.lambdas:
        cells = []
        for lab in LABS:
            for ch, _ in CHN:
                mu, sd = ms(cos_phys[lam][lab][ch])
                cells.append(f"{mu:+.3f}")
        print(f"{lam:<6.1f} | " + " | ".join(f"{c:>9s}" for c in cells))
    print("-"*100)
    print("读法: ε_ψ 列若全程高(>0.7) = 物理对ψ独立懂规律; ε_R 列若域内(ID)高、域外(far)塌")
    print("      = 物理对R仅域内有效, 外推区失效 (通道选择性 + R外推边界)")

    # ============ 输出 2: 参照 —— 纯数据v13模型上的 cos(g_phys, ideal) ============
    print("\n" + "="*100)
    print("【参照】纯数据 v13 模型上 cos(g_phys, ideal) —— 没有物理训练时, 物理梯度方向质量")
    print("  对比核心表: 若 v15(带物理训练) 的 cos 高于 v13 → 物理训练让模型权重更'物理一致'")
    print("="*100)
    print(f"{'模型':<10s} | " + " | ".join(f"{lab}-{nm}" for lab in LABS for _, nm in CHN))
    print("-"*100)
    cells = []
    for lab in LABS:
        for ch, _ in CHN:
            mu, sd = ms(cos_data13[lab][ch]); cells.append(f"{mu:+.3f}")
    print(f"{'v13纯数据':<10s} | " + " | ".join(f"{c:>9s}" for c in cells))
    # 取一个中等 λ 的 v15 对照
    mid_lam = args.lambdas[len(args.lambdas)//2]
    cells = []
    for lab in LABS:
        for ch, _ in CHN:
            mu, sd = ms(cos_phys[mid_lam][lab][ch]); cells.append(f"{mu:+.3f}")
    print(f"{'v15 λ=%-4.0f' % mid_lam:<10s} | " + " | ".join(f"{c:>9s}" for c in cells))
    print("-"*100)

    # ============ 输出 3: λ 稳健性 —— ε_ψ 与 ε_R 各区域随 λ 的方向质量 ============
    print("\n" + "="*100)
    print("【λ稳健性】cos(g_phys,ideal) 随 λ 变化 (确认大λ下物理方向质量稳健)")
    print("="*100)
    for ch, nm in CHN:
        print(f"\n  通道 {nm}:")
        print(f"    {'区域':<6s} | " + " | ".join(f"λ={lam:g}" for lam in args.lambdas))
        for lab in LABS:
            row = [f"{ms(cos_phys[lam][lab][ch])[0]:+.3f}" for lam in args.lambdas]
            print(f"    {lab:<6s} | " + " | ".join(f"{r:>7s}" for r in row))

    # ============ 判读 ============
    print("\n" + "="*100)
    print("判读 (供论文 / 组会):")
    print("="*100)
    # 自动给出 ψ vs R 的定性结论 (用中等 λ)
    psi_id = ms(cos_phys[mid_lam]["ID"][1])[0]; psi_far = ms(cos_phys[mid_lam]["far"][1])[0]
    R_id = ms(cos_phys[mid_lam]["ID"][0])[0]; R_far = ms(cos_phys[mid_lam]["far"][0])[0]
    print(f" 取 λ={mid_lam:g} 看 (其余 λ 见上表):")
    print(f"   ε_ψ: ID cos={psi_id:+.3f}, far cos={psi_far:+.3f}")
    print(f"   ε_R: ID cos={R_id:+.3f}, far cos={R_far:+.3f}")
    print(" 若 ε_ψ 两档都高(>0.7) → 物理对ψ独立懂规律(不看标签也指向真值), PINN物理有效性坐实")
    print(" 若 ε_R ID高 far塌 → 物理对R仅域内有效, 外推区失效, 与甜点区/通道选择性一致")
    print(" 这是【绝对公平】判据: g_phys 全程不用ε标签, 其 cos(ideal) 高=物理真本事, 非同源平凡")
    print("="*100)

    # ============ 可视化 ============
    if not args.no_plot:
        try:
            import matplotlib; matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            fig, axes = plt.subplots(1, 2, figsize=(14, 5.2))
            x = np.arange(len(LABS))
            for ci, (ch, nm) in enumerate(CHN):
                ax = axes[ci]
                for lam in args.lambdas:
                    ys = [ms(cos_phys[lam][lab][ch])[0] for lab in LABS]
                    ax.plot(x, ys, "o-", lw=1.8, label=f"v15 λ={lam:g}")
                # v13 参照
                ys13 = [ms(cos_data13[lab][ch])[0] for lab in LABS]
                ax.plot(x, ys13, "k--", lw=2, label="v13 data-only")
                ax.axhline(0, color="gray", lw=0.6)
                ax.set_xticks(x); ax.set_xticklabels(LABS)
                ax.set_ylim(-0.6, 1.05)
                ax.set_ylabel("cos(g_phys, ideal)")
                ax.set_title(f"{nm}: physics-gradient direction quality\nhigher = physics knows the truth, label-free")
                ax.legend(fontsize=8); ax.grid(alpha=0.3)
            plt.tight_layout()
            outp = os.path.join(root, "fig6_phys_gradient_fairness.png")
            plt.savefig(outp, dpi=140); plt.close()
            print(f"\n[fig6] {outp}")
        except Exception as e:
            print(f"\n(绘图跳过: {e})")


if __name__ == "__main__":
    main()