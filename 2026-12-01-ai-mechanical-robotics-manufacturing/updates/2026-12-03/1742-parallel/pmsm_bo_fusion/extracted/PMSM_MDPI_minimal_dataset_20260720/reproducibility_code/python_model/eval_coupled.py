#!/usr/bin/env python3
"""
eval_coupled.py — 耦合故障 (ε_R 与 ε_ψ 同时非零) 评测 (回应硬伤 H5)

加载某变体由 fair_retrain_eval.py 训出的 v15 + AttnLSTM ckpt, 在该变体 val 上选 (α_R,α_ψ),
然后在【耦合桶 test_coupled.pt】上评测融合 + 两分支的双通道精度。
回答: "R_s 退化与 ψ_f 衰减同时发生时, 分通道融合是否仍成立、通道间是否互相干扰?"

前置: 先跑过 1_convert_all.sh (生成 pt_kit/ideal/test_coupled.pt) 和
      2_run_fair_retrain_all.sh (生成 matlab_eval/ckpt_kit_ideal/{v15,attn}_ideal_seed*.pt)。

用法:
  python eval_coupled.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/pt_kit/ideal" \
    --ckpt-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/matlab_eval/ckpt_kit_ideal" \
    --variant-name ideal --seeds 42 43 44
"""
import sys, os, argparse, glob
import numpy as np, torch


def load_pt(d, split):
    for name in [f"{split}.pt", f"{split}_v2.pt"]:
        p = os.path.join(d, name)
        if os.path.exists(p):
            r = torch.load(p, weights_only=False)
            return {"X_ref": r["X_ref"], "X_diag": r["X_diag"], "y": r["y"]}
    raise FileNotFoundError(f"{split} not found in {d}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--ckpt-dir", required=True)
    ap.add_argument("--variant-name", default="ideal")
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from test_scheme3_v15_pilot import PINNLSTMShared_v15
    from train_paired_baselines import AttentionLSTMPaired

    va = load_pt(args.data_dir, "val")
    cp = load_pt(args.data_dir, "test_coupled")
    print(f"[{args.variant_name}] val N={va['y'].shape[0]}  coupled N={cp['y'].shape[0]}")

    def find(pats):
        for pat in pats:
            h = glob.glob(os.path.join(args.ckpt_dir, pat))
            if h: return sorted(h)[0]
        return None

    @torch.no_grad()
    def pred(m15, mat, d):
        return m15(d["X_ref"], d["X_diag"])["eps_diag"], mat(d["X_ref"], d["X_diag"])

    vpred, cpred = [], []
    for s in args.seeds:
        vp = find([f"v15_{args.variant_name}_seed{s}.pt", f"v15_*seed{s}.pt", f"pinn_v15*seed{s}.pt"])
        ap_ = find([f"attn_{args.variant_name}_seed{s}.pt", f"attn_*seed{s}.pt", f"attn_lstm_paired*seed{s}.pt"])
        assert vp and ap_, f"seed{s} 缺 ckpt (v15={vp}, attn={ap_}) in {args.ckpt_dir}"
        m15 = PINNLSTMShared_v15(5, 64, 2, 4, 0.5)
        m15.load_state_dict(torch.load(vp, weights_only=False, map_location="cpu")["state_dict"]); m15.eval()
        mat = AttentionLSTMPaired(64, 2, 32)
        mat.load_state_dict(torch.load(ap_, weights_only=False, map_location="cpu")["state_dict"]); mat.eval()
        vpred.append(pred(m15, mat, va)); cpred.append(pred(m15, mat, cp))
        print(f"  seed{s}: 加载 {os.path.basename(vp)} + {os.path.basename(ap_)}")

    yv = va["y"]
    def fuse(ph, da, aR, aP):
        f = ph.clone(); f[:, 0] = aR*ph[:, 0]+(1-aR)*da[:, 0]; f[:, 1] = aP*ph[:, 1]+(1-aP)*da[:, 1]; return f
    def vobj(aR, aP):
        return float(np.mean([(fuse(ph, da, aR, aP)-yv).abs().mean().item() for ph, da in vpred]))
    # 在 val 上选 α (grid, 与 fair_retrain 回退一致)
    best = (0.5, 0.5, 1e9)
    for aR in np.linspace(0, 1, 21):
        for aP in np.linspace(0, 1, 21):
            o = vobj(aR, aP)
            if o < best[2]: best = (float(aR), float(aP), o)
    aR, aP, _ = best
    print(f"\n在 val 选 α: α_R={aR:.3f} α_ψ={aP:.3f}")

    yc = cp["y"]
    def m_fuse(ch=None):
        v = []
        for ph, da in cpred:
            f = fuse(ph, da, aR, aP)
            v.append((f-yc).abs().mean().item() if ch is None else (f[:, ch]-yc[:, ch]).abs().mean().item())
        return float(np.mean(v)), float(np.std(v))
    def m_branch(which, ch=None):
        v = []
        for ph, da in cpred:
            p = ph if which == "phys" else da
            v.append((p-yc).abs().mean().item() if ch is None else (p[:, ch]-yc[:, ch]).abs().mean().item())
        return float(np.mean(v))

    print("\n" + "="*78)
    print(f"耦合故障 (ε_R 与 ε_ψ 同时非零) 评测 — 变体 [{args.variant_name}]")
    print("="*78)
    f_m, f_s = m_fuse()
    print(f"{'量':<14s} | {'融合(本方法)':<16s} | {'物理v15':<10s} | {'数据AttnLSTM'}")
    print("-"*78)
    print(f"{'总 MAE':<14s} | {f_m:.4f}±{f_s:.4f}   | {m_branch('phys'):.4f}     | {m_branch('data'):.4f}")
    print(f"{'ε_R':<14s} | {m_fuse(0)[0]:.4f}          | {m_branch('phys',0):.4f}     | {m_branch('data',0):.4f}")
    print(f"{'ε_ψ':<14s} | {m_fuse(1)[0]:.4f}          | {m_branch('phys',1):.4f}     | {m_branch('data',1):.4f}")
    print("-"*78)
    print("判读: 若耦合下融合双通道 MAE 与单故障档 (far) 量级相当、无明显恶化")
    print("      → 通道未互相干扰, 是抗耦合的鲁棒性加分 (H5 拆除);")
    print("      若 ε_R/ε_ψ 在耦合下显著变差 → 如实写成 limitation。")
    print(f"\n复制进 H5 表 (coupled, 融合):  R={m_fuse(0)[0]:.4f}  ψ={m_fuse(1)[0]:.4f}  总={f_m:.4f}")


if __name__ == "__main__":
    main()
