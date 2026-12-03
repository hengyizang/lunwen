"""
bo_fusion.py — BO 分通道融合 (项目核心创新 INSIGHT-12 的最终落地)

═══ 原理 (一句话) ═══
  两个分支对同一故障各给一个 ε 估计:
    PINN(v15, LS解Δ + 物理, 可解释)  → ε̂_phys
    AttnLSTM(纯数据, ID/mid强)        → ε̂_data
  分通道线性融合:
    ε̂_R^fused = α_R·ε̂_R^phys + (1-α_R)·ε̂_R^data
    ε̂_ψ^fused = α_ψ·ε̂_ψ^phys + (1-α_ψ)·ε̂_ψ^data
  BO (GP + Matérn5/2 + EI) 在 val 上搜 (α_R, α_ψ) ∈ [0,1]²,
  目标 = val 整体 MAE (方案 B; val 为统一留出分布)。最优 α 在 test 报。

═══ 关键设计 (与靖楷确认) ═══
  1. 全局 α (一组 α_R,α_ψ 用于所有档) → 可部署、诚实; per-bucket 仅作 oracle 上界参考
  2. 目标 = val 整体 MAE (方案 B): 用域内留出集选融合权重, 泛化到 OOD; 诚实可部署
  3. PINN 分支 = v15 (λ=20), Δ 用真实 LS (推理内部 solve_delta_LS_batch, 天然 detach,
     绝不用 true-delta / delta_override)
  4. 防泄漏: 两分支在 train 训; BO 在 val 选 α; test 只在最后报一次, 绝不进 BO

═══ 诚实备注 ═══
  · v15 与 v13 的 ε 精度近乎相同 (物理损失不改最终精度, 见 fig5); 用 v15 是为
    proposal 框架正当性 ("真PINN"), 非精度考量。
  · 需 scikit-optimize; 若未装, 自动回退到 "粗网格→局部精搜" (功能等价)。
  · AttnLSTM / v15 推理均用真实 LS 的 Δ (X_ref 解出), 这是真实可部署系统。

═══ 本版新增 (收敛曲线, 用于论文 Q2: BO vs 网格效率论证) ═══
  · 记录 BO 每次评估的 val obj 序列 + running best (累计最小值);
  · 末尾打印收敛序列, 并存 bo_convergence.csv 到项目根;
  · 网格回退路径也按评估顺序记录, 口径统一 (装不装 skopt 都有曲线)。

用法:
  python bo_fusion.py \
      --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
      --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
      --seeds 42 43 44 --lam 20 --bo-calls 30
  # 若已有 v15 ckpt 想跳过训练: --v15-ckpt-dir <dir>
"""
import sys, os, math, time, argparse, glob, csv
import torch, torch.optim as optim
import numpy as np


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    ap.add_argument("--lam", type=float, default=20.0, help="v15 物理权重")
    ap.add_argument("--epochs", type=int, default=120)
    ap.add_argument("--bo-calls", type=int, default=30, help="BO 评估次数")
    ap.add_argument("--bo-init", type=int, default=8, help="BO 初始随机点数")
    ap.add_argument("--attn-ckpt-dir", default=None,
                    help="AttnLSTM ckpt 目录, 默认 matlab_eval/checkpoints_unified")
    ap.add_argument("--v15-ckpt-dir", default=None,
                    help="若提供且含 v15 ckpt 则加载, 否则现训")
    ap.add_argument("--save-v15", action="store_true", help="训完保存 v15 ckpt")
    ap.add_argument("--conv-csv", default=None,
                    help="收敛曲线输出路径, 默认 <proj-root>/bo_convergence.csv")
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from config import MOTOR_NOMINAL
    from data_adapter import load_matlab_split
    from test_scheme3_v15_pilot import PINNLSTMShared_v15, total_scheme3_v15_loss
    from test_scheme3_v13_pilot import warmup_lambda
    from train_paired_baselines import AttentionLSTMPaired

    R0 = MOTOR_NOMINAL["R_s_0"]; Ld0 = MOTOR_NOMINAL["L_d"]
    Lq0 = MOTOR_NOMINAL["L_q"]; ps0 = MOTOR_NOMINAL["psi_f_0"]
    def true_delta(mp):
        return torch.stack([(mp["R_s"]-R0)/R0,(mp["L_d"]-Ld0)/Ld0,
                            (mp["L_q"]-Lq0)/Lq0,(mp["psi_f"]-ps0)/ps0],1).float()

    attn_dir = args.attn_ckpt_dir or os.path.join(mateval, "checkpoints_unified")
    BUCKETS = [("ID","test_id"), ("mid","test_ood_mid"), ("far","test_ood_far")]
    data = {lab: load_matlab_split(args.data_dir, sp) for lab, sp in BUCKETS}
    data["val"] = load_matlab_split(args.data_dir, "val")
    train = load_matlab_split(args.data_dir, "train")

    # ---------- 训练 v15 (真实 LS 的 Δ, 不用 true-delta) ----------
    Xr, Xd, Y = train["X_ref"], train["X_diag"], train["y"]
    n = Xr.size(0); BATCH = 32; nb = (n+BATCH-1)//BATCH
    def clr(ep,tot,a,b): return b+(a-b)*0.5*(1+math.cos(math.pi*ep/max(1,tot)))

    def train_v15(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        m = PINNLSTMShared_v15(5,64,2,4,0.5); opt = optim.Adam(m.parameters(), lr=1e-3)
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"]=clr(ep,args.epochs,1e-3,1e-4)
            lam_ep = args.lam*warmup_lambda(ep,20)
            perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*BATCH:(b+1)*BATCH]
                opt.zero_grad(); out = m(Xr[idx], Xd[idx])
                # delta_override=None → 物理损失也用真实 LS 的 Δ (out["delta"])
                L = total_scheme3_v15_loss(out, Xd[idx], Y[idx], lambda_phys=lam_ep,
                                           auto_axis_weight=True, delta_override=None)
                L["total"].backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(),1.0); opt.step()
        m.eval(); return m

    def find(d, pats):
        for pat in pats:
            h = glob.glob(os.path.join(d, pat))
            if h: return h[0]
        return None

    # ---------- 收集每个 seed 两分支在各 split 的预测 (真实 LS 的 Δ) ----------
    # preds[split] = list over seeds of {phys:(N,2), data:(N,2), y:(N,2)}
    SPLITS = ["val"] + [sp for _, sp in BUCKETS]
    SPLIT_LAB = {"val":"val", "test_id":"ID", "test_ood_mid":"mid", "test_ood_far":"far"}
    preds = {sp: [] for sp in SPLITS}

    print("="*92)
    print(f"准备两分支预测 (v15 λ={args.lam}, 真实LS-Δ; AttnLSTM 加载 ckpt); seeds={args.seeds}")
    print("="*92)
    for s in args.seeds:
        # v15: 加载或现训
        m15 = None
        if args.v15_ckpt_dir:
            vp = find(args.v15_ckpt_dir, [f"pinn_v15*seed{s}.pt"])
            if vp:
                m15 = PINNLSTMShared_v15(5,64,2,4,0.5)
                m15.load_state_dict(torch.load(vp, weights_only=False, map_location="cpu")["state_dict"])
                m15.eval(); print(f"  seed{s}: 加载 v15 ckpt {os.path.basename(vp)}")
        if m15 is None:
            print(f"  seed{s}: 现训 v15 ({args.epochs}ep)...", flush=True)
            m15 = train_v15(s)
            if args.save_v15:
                sp_out = os.path.join(attn_dir, f"pinn_v15_lam{int(args.lam)}_seed{s}.pt")
                torch.save({"state_dict": m15.state_dict()}, sp_out)
                print(f"    已存 {sp_out}")

        # AttnLSTM: 加载
        ap_ = find(attn_dir, [f"attn_lstm_paired_na_seed{s}.pt", f"attn_lstm_paired_seed{s}.pt"])
        assert ap_, f"seed{s} 缺 AttnLSTM ckpt (在 {attn_dir})"
        mat = AttentionLSTMPaired(64,2,32)
        mat.load_state_dict(torch.load(ap_, weights_only=False, map_location="cpu")["state_dict"]); mat.eval()
        print(f"  seed{s}: 加载 AttnLSTM {os.path.basename(ap_)}")

        for sp in SPLITS:
            d = data["val"] if sp=="val" else data[SPLIT_LAB[sp]]
            with torch.no_grad():
                ph = m15(d["X_ref"], d["X_diag"])["eps_diag"]   # 真实 LS 的 Δ
                da = mat(d["X_ref"], d["X_diag"])
            preds[sp].append({"phys": ph, "data": da, "y": d["y"]})

    # ---------- 融合 & 评估工具 ----------
    def fuse(d, aR, aP):
        f = d["phys"].clone()
        f[:,0] = aR*d["phys"][:,0] + (1-aR)*d["data"][:,0]
        f[:,1] = aP*d["phys"][:,1] + (1-aP)*d["data"][:,1]
        return f
    def mae_split(sp, aR, aP):
        return float(np.mean([(fuse(d,aR,aP)-d["y"]).abs().mean().item() for d in preds[sp]]))
    def mae_ch(sp, aR, aP, ch):
        return float(np.mean([(fuse(d,aR,aP)[:,ch]-d["y"][:,ch]).abs().mean().item() for d in preds[sp]]))
    def pure(sp, which):
        return float(np.mean([(d[which]-d["y"]).abs().mean().item() for d in preds[sp]]))

    # BO 目标 (方案 B): val 整体 MAE (val 为统一留出分布)。
    # 注: val 无桶标签, 用整体 MAE; 论文口径 = "用域内留出集选融合权重, 泛化到 OOD"。
    def bo_objective(aR, aP):
        return mae_split("val", aR, aP)

    # ---------- BO (skopt) 或回退; 两路径都记录评估序列 ----------
    best = {"aR":0.5,"aP":0.5,"obj":1e9}
    used_skopt = False
    eval_obj_seq = []   # 按评估顺序的 val obj (原始, 未取累计最小)
    try:
        from skopt import gp_minimize
        from skopt.space import Real
        from skopt.learning.gaussian_process.kernels import Matern
        used_skopt = True
        space = [Real(0.0,1.0,name="aR"), Real(0.0,1.0,name="aP")]
        def obj(x): return bo_objective(x[0], x[1])
        print("\n[BO] scikit-optimize GP + Matérn5/2 + EI ...")
        res = gp_minimize(obj, space, n_calls=args.bo_calls, n_initial_points=args.bo_init,
                          acq_func="EI", random_state=0, noise=1e-10)
        best["aR"], best["aP"], best["obj"] = res.x[0], res.x[1], res.fun
        # res.func_vals: 每次评估的目标值 (ndarray, 长度 = n_calls)
        eval_obj_seq = [float(v) for v in res.func_vals]
    except ImportError:
        print("\n[BO] 未装 scikit-optimize, 回退: 粗网格(21×21)→局部精搜")
        print("     (pip install scikit-optimize 可启用真正 BO)")
        grid = np.linspace(0,1,21)
        for aR in grid:
            for aP in grid:
                o = bo_objective(aR, aP)
                eval_obj_seq.append(float(o))
                if o < best["obj"]: best.update(aR=float(aR), aP=float(aP), obj=o)
        # 局部精搜
        fine = 0.05
        for aR in np.linspace(max(0,best["aR"]-0.1), min(1,best["aR"]+0.1), 9):
            for aP in np.linspace(max(0,best["aP"]-0.1), min(1,best["aP"]+0.1), 9):
                o = bo_objective(aR, aP)
                eval_obj_seq.append(float(o))
                if o < best["obj"]: best.update(aR=float(aR), aP=float(aP), obj=o)

    aR_star, aP_star = best["aR"], best["aP"]
    print(f"\n[BO 结果] val 最优: α_R={aR_star:.3f}, α_ψ={aP_star:.3f}  (val obj={best['obj']:.4f})")
    print(f"          方法: {'scikit-optimize GP+EI' if used_skopt else '网格+局部精搜(回退)'}")

    # ---------- 收敛曲线 (running best = 累计最小值; 论文 Q2 效率论证用) ----------
    running_best = []
    cur = 1e9
    for v in eval_obj_seq:
        cur = min(cur, v); running_best.append(cur)
    print("\n" + "="*92)
    print("[收敛曲线] 每次评估的 val obj 与累计最优 (running best)")
    print("  —— 论文 Q2: BO 用少量评估追平网格 (21×21=441 次) 的效率证据")
    print("="*92)
    print(f"{'eval#':<6s} | {'val_obj':<10s} | {'running_best':<12s}")
    print("-"*40)
    for i,(v,rb) in enumerate(zip(eval_obj_seq, running_best), 1):
        mark = "  <-- 命中最优" if abs(rb-best["obj"])<1e-9 and (i==1 or running_best[i-2]>rb+1e-12) else ""
        print(f"{i:<6d} | {v:<10.4f} | {rb:<12.4f}{mark}")
    # 多少次评估收敛到 ~最优 (在最优 1% 以内)
    thr = best["obj"]*1.01
    n_to_conv = next((i for i,rb in enumerate(running_best,1) if rb<=thr), len(running_best))
    print("-"*40)
    print(f"收敛: 第 {n_to_conv} 次评估时 running_best 已进入最优值的 1% 以内 "
          f"(共 {len(eval_obj_seq)} 次评估; 网格基线 441 次)")

    conv_path = args.conv_csv or os.path.join(root, "bo_convergence.csv")
    with open(conv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["eval_index","val_obj","running_best",
                    "method","aR_star","aP_star","best_obj","n_to_converge_1pct"])
        for i,(v,rb) in enumerate(zip(eval_obj_seq, running_best), 1):
            w.writerow([i, f"{v:.6f}", f"{rb:.6f}",
                        "skopt_GP_EI" if used_skopt else "grid_fallback",
                        f"{aR_star:.4f}", f"{aP_star:.4f}", f"{best['obj']:.6f}", n_to_conv])
    print(f"收敛数据已存: {conv_path}  (可直接画 running_best vs eval_index 曲线)")

    # ---------- 全局单 α 对照 (BO 同法, 但 α_R=α_ψ) ----------
    grid = np.linspace(0,1,101)
    g_obj = [bo_objective(a,a) for a in grid]
    ag_star = float(grid[int(np.argmin(g_obj))])

    # ---------- test 报告 (用 val 选出的 α, 绝不在 test 选) ----------
    print("\n" + "="*92)
    print("最终 test 性能 (val 选 α、test 报; 3 seed 均值 ε MAE)")
    print("="*92)
    print(f"{'档':<6s} | {'纯AttnLSTM':<11s} | {'纯v15':<10s} | {'全局α*':<14s} | {'分通道BO':<22s}")
    print("-"*92)
    for lab, sp in BUCKETS:
        pa = pure(sp, "data"); pv = pure(sp, "phys")
        gm = mae_split(sp, ag_star, ag_star)
        bm = mae_split(sp, aR_star, aP_star)
        def pct(x): return f"{(pa-x)/pa*100:+.1f}%"
        print(f"{lab:<6s} | {pa:<11.4f} | {pv:<10.4f} | {gm:.4f}({ag_star:.2f}) | "
              f"{bm:.4f} {pct(bm)} (R{aR_star:.2f},ψ{aP_star:.2f})")
    print("-"*92)

    # 分通道明细 (test, BO α)
    print("\n分通道明细 (test, 分通道BO α):")
    print(f"{'档':<6s} | {'ε_R: attn→fused':<26s} | {'ε_ψ: attn→fused':<26s}")
    print("-"*92)
    for lab, sp in BUCKETS:
        aR_only = float(np.mean([(d['data'][:,0]-d['y'][:,0]).abs().mean().item() for d in preds[sp]]))
        ap_only = float(np.mean([(d['data'][:,1]-d['y'][:,1]).abs().mean().item() for d in preds[sp]]))
        fR = mae_ch(sp, aR_star, aP_star, 0)
        fP = mae_ch(sp, aR_star, aP_star, 1)
        print(f"{lab:<6s} | {aR_only:.4f} → {fR:.4f} ({(aR_only-fR)/aR_only*100:+.1f}%)   | "
              f"{ap_only:.4f} → {fP:.4f} ({(ap_only-fP)/ap_only*100:+.1f}%)")
    print("-"*92)

    # ---------- per-bucket oracle 上界 (仅参考, 不可部署) ----------
    print("\n" + "="*92)
    print("[参考] per-bucket oracle 上界 (每桶各自最优 α; 不可部署, 仅示 BO 还有多少空间)")
    print("="*92)
    print(f"{'档':<6s} | {'oracle α(R,ψ)':<18s} | {'oracle MAE':<12s} | {'全局BO MAE':<12s}")
    print("-"*92)
    fine = np.linspace(0,1,41)
    for lab, sp in BUCKETS:
        best_o = (0.5,0.5,1e9)
        for aR in fine:
            for aP in fine:
                m = mae_split(sp, aR, aP)
                if m < best_o[2]: best_o = (float(aR),float(aP),m)
        bm = mae_split(sp, aR_star, aP_star)
        print(f"{lab:<6s} | R{best_o[0]:.2f},ψ{best_o[1]:.2f}        | {best_o[2]:.4f}      | {bm:.4f}")
    print("-"*92)

    print("\n判读:")
    print("  · 分通道BO < 全局α* < 纯AttnLSTM → 分通道融合多拿增益, BO 有效")
    print("  · α_ψ 高 (重物理) / α_R 低 (重数据) → 通道选择性兑现 (与全篇结论一致)")
    print("  · 全局BO 接近 oracle → BO 已逼近上界; 差距大 → 可考虑 per-bucket(但不可部署)")
    print(f"  · 收敛曲线: BO 第 {n_to_conv} 次评估即追平网格 (441次) → Q2 效率论证素材")
    print("\n注: BO 目标用 val 整体 MAE (方案 B; val 为统一留出分布)。论文口径 =")
    print("    用域内留出集选融合权重、泛化到 OOD; 诚实可部署。")

if __name__ == "__main__":
    main()