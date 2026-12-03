"""
fair_retrain_eval.py — 公平重训评测 (测法A: train/test 同变体)

═══ 为什么需要这个脚本 ═══
  之前 eval_robustness_3variants.py 用 ideal 训练的 ckpt 测非理想数据 = 零样本迁移,
  对物理分支不公平、也不是论文主张。正确测法: 在每个变体数据上【重新训练】两分支 +
  重跑 BO, 再在该变体 test 上评测 —— 看"训练与部署都在非理想环境时"方法的可用性。
  这才是 H1 的核心、对两个分支都公平的对照。

═══ 流程 (对单个变体) ═══
  1. 在 <variant>/train 上重训 3 seed 的 v15 物理分支 (total_scheme3_v15_loss, λ=20)
  2. 在 <variant>/train 上重训 3 seed 的 AttnLSTM 数据分支 (MSE, lr 5e-4)
  3. 在 <variant>/val 上选 (α_R, α_ψ) (BO; 不可用则 21x21 网格, 已验证两者等价)
  4. 在 <variant>/test 各桶评测融合 + 两分支
  5. 输出该变体完整结果表

═══ 训练配置 (已对齐 run_v15_grid.py / train_paired_baselines.py 真实实现) ═══
  · V15:  120 epoch, lr 1e-3 余弦退火→1e-4, λ_phys=20, warmup 20, batch 32,
          clip 1.0, auto_axis_weight=True, total_scheme3_v15_loss; CPU(MPS autograd不稳)
  · ATTN: 120 epoch, lr 5e-4, MSE, batch 32, clip 2.0; 可上 MPS
  · 注: v15 默认 epoch 在 run_v15_grid 是 120; 若想快速试可用 --epochs 60

用法 (单变体, 例 noise; 数据需先用 mat_to_pt_v2 转好):
  python fair_retrain_eval.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/pt_v2_noise" \
    --suffix _v2 \
    --variant-name noise \
    --ckpt-out "/Users/jingkai/Downloads/v2prime_pilot 4/matlab_eval/ckpt_noise" \
    --seeds 42 43 44

  ideal 校准 (先验证脚本能复现已知基线 far≈0.0492):
  python fair_retrain_eval.py --proj-root "..." \
    --data-dir "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
    --suffix "" --variant-name ideal \
    --ckpt-out "/Users/jingkai/Downloads/v2prime_pilot 4/matlab_eval/ckpt_ideal_recheck" \
    --seeds 42 43 44
"""
import sys, os, math, time, argparse
import numpy as np, torch
import torch.nn as nn
import torch.optim as optim


def load_pt(d, split, suffix):
    for name in [f"{split}{suffix}.pt", f"{split}.pt", f"{split}_v2.pt"]:
        p = os.path.join(d, name)
        if os.path.exists(p):
            r = torch.load(p, weights_only=False)
            return {"X_ref": r["X_ref"], "X_diag": r["X_diag"], "y": r["y"]}
    raise FileNotFoundError(f"{split} not found in {d} (tried suffix '{suffix}')")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--suffix", default="_v2", help="ideal用'', 转出的noise/harmonic用'_v2'")
    ap.add_argument("--variant-name", required=True)
    ap.add_argument("--ckpt-out", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    ap.add_argument("--epochs", type=int, default=120)
    ap.add_argument("--lam", type=float, default=20.0)
    ap.add_argument("--warmup", type=int, default=20)
    ap.add_argument("--attn-lr", type=float, default=5e-4)
    ap.add_argument("--batch", type=int, default=32)
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)

    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from test_scheme3_v15_pilot import PINNLSTMShared_v15, total_scheme3_v15_loss
    from test_scheme3_v13_pilot import warmup_lambda
    from train_paired_baselines import AttentionLSTMPaired

    os.makedirs(args.ckpt_out, exist_ok=True)
    DEV_PINN = torch.device("cpu")  # PINN物理残差/autograd 强制 CPU
    DEV_ATTN = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
    BATCH = args.batch

    BUCKETS = [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far"),
               ("xtm","test_ood_xtm"),("ext","test_ood_ext")]

    # ── 载入该变体数据 ──
    tr = load_pt(args.data_dir, "train", args.suffix)
    va = load_pt(args.data_dir, "val", args.suffix)
    tests = {}
    for blab, bsplit in BUCKETS:
        try: tests[blab] = load_pt(args.data_dir, bsplit, args.suffix)
        except FileNotFoundError: print(f"⚠️ 缺 {bsplit}, 跳过")
    print(f"[{args.variant_name}] train={tr['y'].shape[0]} val={va['y'].shape[0]} buckets={list(tests)}")

    def cosine_lr(ep, tot, a=1e-3, b=1e-4):
        return b + (a - b) * 0.5 * (1 + math.cos(math.pi * ep / max(1, tot)))

    # ── 训练 v15 物理分支 (对齐 run_v15_grid.py) ──
    def train_v15(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        Xr, Xd, y = tr["X_ref"].to(DEV_PINN), tr["X_diag"].to(DEV_PINN), tr["y"].to(DEV_PINN)
        n = Xr.size(0); nb = (n + BATCH - 1) // BATCH
        m = PINNLSTMShared_v15(5, 64, 2, 4, 0.5).to(DEV_PINN)
        opt = optim.Adam(m.parameters(), lr=1e-3)
        for ep in range(args.epochs):
            m.train()
            for pg in opt.param_groups: pg["lr"] = cosine_lr(ep, args.epochs)
            lam_ep = args.lam * warmup_lambda(ep, args.warmup)
            perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*BATCH:(b+1)*BATCH]
                opt.zero_grad()
                out = m(Xr[idx], Xd[idx])
                L = total_scheme3_v15_loss(out, Xd[idx], y[idx],
                                           lambda_phys=lam_ep, auto_axis_weight=True)
                L["total"].backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)
                opt.step()
            if (ep+1) % 40 == 0:
                m.eval()
                with torch.no_grad():
                    vm = (m(va["X_ref"].to(DEV_PINN), va["X_diag"].to(DEV_PINN))["eps_diag"]
                          - va["y"].to(DEV_PINN)).abs().mean().item()
                print(f"    [v15 s{seed}] ep{ep+1} val_mae={vm:.4f}", flush=True)
        m.eval(); return m.cpu()

    # ── 训练 AttnLSTM 数据分支 (对齐 train_paired_baselines.py) ──
    def train_attn(seed):
        torch.manual_seed(seed); np.random.seed(seed)
        Xr, Xd, y = tr["X_ref"].to(DEV_ATTN), tr["X_diag"].to(DEV_ATTN), tr["y"].to(DEV_ATTN)
        n = Xr.size(0); nb = (n + BATCH - 1) // BATCH
        m = AttentionLSTMPaired(64, 2, 32).to(DEV_ATTN)
        opt = optim.Adam(m.parameters(), lr=args.attn_lr); lf = nn.MSELoss()
        for ep in range(args.epochs):
            m.train(); perm = torch.randperm(n)
            for b in range(nb):
                idx = perm[b*BATCH:(b+1)*BATCH]
                opt.zero_grad()
                out = m(Xr[idx], Xd[idx]); loss = lf(out, y[idx])
                loss.backward()
                torch.nn.utils.clip_grad_norm_(m.parameters(), 2.0)
                opt.step()
            if (ep+1) % 40 == 0:
                m.eval()
                with torch.no_grad():
                    vm = (m(va["X_ref"].to(DEV_ATTN), va["X_diag"].to(DEV_ATTN))
                          - va["y"].to(DEV_ATTN)).abs().mean().item()
                print(f"    [attn s{seed}] ep{ep+1} val_mae={vm:.4f}", flush=True)
        m.eval(); return m.cpu()

    # ── 训练所有 seed, 收集 val/test 预测 ──
    @torch.no_grad()
    def predict(m15, mat, d):
        ph = m15(d["X_ref"], d["X_diag"])["eps_diag"]
        da = mat(d["X_ref"], d["X_diag"])
        return ph, da

    val_pred = []; test_pred = {b: [] for b in tests}
    for s in args.seeds:
        print(f"\n=== [{args.variant_name}] seed {s}: 训练 v15 物理分支 ===", flush=True)
        t0 = time.time(); m15 = train_v15(s); print(f"    v15 用时 {time.time()-t0:.0f}s")
        torch.save({"state_dict": m15.state_dict()},
                   os.path.join(args.ckpt_out, f"v15_{args.variant_name}_seed{s}.pt"))
        print(f"=== [{args.variant_name}] seed {s}: 训练 AttnLSTM 数据分支 ===", flush=True)
        t0 = time.time(); mat = train_attn(s); print(f"    attn 用时 {time.time()-t0:.0f}s")
        torch.save({"state_dict": mat.state_dict()},
                   os.path.join(args.ckpt_out, f"attn_{args.variant_name}_seed{s}.pt"))
        val_pred.append(predict(m15, mat, va))
        for b in tests:
            test_pred[b].append(predict(m15, mat, tests[b]))

    # ── 选 (α_R, α_ψ) on val ──
    yv = va["y"]
    def fuse(ph, da, aR, aP):
        f = ph.clone(); f[:,0] = aR*ph[:,0]+(1-aR)*da[:,0]; f[:,1] = aP*ph[:,1]+(1-aP)*da[:,1]; return f
    def val_obj(aR, aP):
        return float(np.mean([(fuse(ph,da,aR,aP)-yv).abs().mean().item() for ph,da in val_pred]))

    def select_alpha():
        try:
            from skopt import gp_minimize
            from skopt.space import Real
            res = gp_minimize(lambda x: val_obj(x[0],x[1]),
                              [Real(0,1),Real(0,1)], n_calls=30, random_state=0, acq_func="EI")
            return res.x[0], res.x[1], res.fun, "BO(GP+EI,30)"
        except Exception:
            best = (0.5,0.5,1e9)
            for aR in np.linspace(0,1,21):
                for aP in np.linspace(0,1,21):
                    o = val_obj(aR,aP)
                    if o < best[2]: best = (aR,aP,o)
            return best[0], best[1], best[2], "grid21x21"
    aR, aP, vobj, how = select_alpha()
    print(f"\n[{args.variant_name}] 选 α: α_R={aR:.3f} α_ψ={aP:.3f} (val obj={vobj:.4f}, {how})")

    # ── 评测 ──
    def mae_bucket(b, which):
        vals = []
        for ph, da in test_pred[b]:
            pred = fuse(ph,da,aR,aP) if which=="fuse" else (ph if which=="phys" else da)
            vals.append((pred - tests[b]["y"]).abs().mean().item())
        return float(np.mean(vals)), float(np.std(vals))
    def mae_ch(b, ch):
        vals = []
        for ph, da in test_pred[b]:
            pred = fuse(ph,da,aR,aP)
            vals.append((pred[:,ch] - tests[b]["y"][:,ch]).abs().mean().item())
        return float(np.mean(vals))

    print("\n" + "="*92)
    print(f"变体 [{args.variant_name}] 公平重训结果 (ε MAE, {len(args.seeds)} seed mean±std; α_R={aR:.3f} α_ψ={aP:.3f})")
    print("="*92)
    print(f"{'桶':<5s} | {'融合(本方法)':<18s} | {'物理v15':<18s} | {'数据AttnLSTM':<18s} | {'far分通道'}")
    print("-"*92)
    for b, _ in BUCKETS:
        if b not in tests: continue
        f_m,f_s = mae_bucket(b,"fuse"); p_m,p_s = mae_bucket(b,"phys"); d_m,d_s = mae_bucket(b,"data")
        extra = f"R={mae_ch(b,0):.4f} ψ={mae_ch(b,1):.4f}" if b=="far" else ""
        print(f"{b:<5s} | {f_m:.4f}±{f_s:.4f}   | {p_m:.4f}±{p_s:.4f}   | {d_m:.4f}±{d_s:.4f}   | {extra}")
    print("-"*92)
    line = f"  [{args.variant_name}] " + "  ".join([f"{b}={mae_bucket(b,'fuse')[0]:.4f}" for b,_ in BUCKETS if b in tests])
    print("复制进对比表 (融合):\n" + line)
    print(f"\nckpt 存于 {args.ckpt_out}")
    print("判读:")
    print("  · ideal 校准: 融合 far 应≈0.0492(±seed噪声), 对得上=超参对齐, 可信非理想结果")
    print("  · 非理想变体: 看融合 MAE 比 ideal 升高多少 = 非理想真实代价(重训后, 公平)")
    print("  · 看 α_ψ 是否仍≫α_R = 通道选择性在非理想下是否依然成立(成立=H1强证据)")


if __name__ == "__main__":
    main()
