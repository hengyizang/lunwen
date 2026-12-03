"""
eval_perchannel_branches.py — 逐分支 × 逐通道 far MAE（验证 "v15 在 ψ 通道是否远胜 AttnLSTM"）

背景：fair_retrain_eval.py 的 "far 分通道 R/ψ" 只算了【融合】，没有 v15-单分支 / attn-单分支
各自的逐通道。本脚本直接 load 已保存的 checkpoint，补出每个变体上：
    v15:  ε_R(far)  ε_ψ(far)        attn: ε_R(far)  ε_ψ(far)
并附 v15/attn 各自的总 far（应与 logs/fair_*.log 对得上 = 脚本正确）+ 融合逐通道交叉校验。

不重训、不改模型，纯前向，几秒钟跑完。CPU 即可。

用法（在项目根目录，或用 --proj-root 指定）：
    python3 eval_perchannel_branches.py \
        --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4"

可选：--variants ideal noise harmonic ...（默认全部 9 档）
      --bucket far（默认 far，也可 test_id 等）
"""
import sys, os, argparse
import numpy as np, torch

# 各变体 BO 选出的 (α_R, α_ψ)，来自 logs/fair_*.log，用于融合逐通道交叉校验
ALPHA = {
    "ideal": (0.393, 0.836), "noise": (0.761, 0.812), "harmonic": (0.499, 0.983),
    "full_mild": (0.393, 0.836), "full_mild_harmonic": (0.393, 0.836),
    "full_iron": (0.368, 0.957), "full_cross": (0.761, 0.812),
    "full_sat": (0.140, 0.870), "full": (0.273, 0.478),
}
DEFAULT_VARIANTS = ["ideal", "noise", "harmonic", "full_mild", "full_mild_harmonic",
                    "full_iron", "full_cross", "full_sat", "full"]


def load_far(data_dir, bucket):
    for name in [f"{bucket}.pt", f"{bucket}_v2.pt"]:
        p = os.path.join(data_dir, name)
        if os.path.exists(p):
            r = torch.load(p, weights_only=False)
            return r["X_ref"], r["X_diag"], r["y"]
    raise FileNotFoundError(f"{bucket} not in {data_dir}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--pt-root", default=None, help="默认 <proj>/pt_kit")
    ap.add_argument("--ckpt-root", default=None, help="默认 <proj>/matlab_eval (内含 ckpt_kit_<v>)")
    ap.add_argument("--variants", nargs="+", default=DEFAULT_VARIANTS)
    ap.add_argument("--bucket", default="far",
                    help="far→test_ood_far; 也可 ID/mid/xtm/ext 或直接给 split 名")
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 43, 44])
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root)
    pt_root = args.pt_root or os.path.join(root, "pt_kit")
    ckpt_root = args.ckpt_root or os.path.join(root, "matlab_eval")
    mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)

    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from test_scheme3_v15_pilot import PINNLSTMShared_v15
    from train_paired_baselines import AttentionLSTMPaired

    bucket_split = {"ID": "test_id", "mid": "test_ood_mid", "far": "test_ood_far",
                    "xtm": "test_ood_xtm", "ext": "test_ood_ext"}.get(args.bucket, args.bucket)

    @torch.no_grad()
    def per_branch(variant):
        dd = os.path.join(pt_root, variant)
        ck = os.path.join(ckpt_root, f"ckpt_kit_{variant}")
        Xr, Xd, y = load_far(dd, bucket_split)
        # 逐 seed 收集两分支预测
        v15_pred, attn_pred = [], []
        for s in args.seeds:
            m15 = PINNLSTMShared_v15(5, 64, 2, 4, 0.5)
            m15.load_state_dict(torch.load(os.path.join(ck, f"v15_{variant}_seed{s}.pt"),
                                           weights_only=False)["state_dict"])
            m15.eval()
            mat = AttentionLSTMPaired(64, 2, 32)
            mat.load_state_dict(torch.load(os.path.join(ck, f"attn_{variant}_seed{s}.pt"),
                                           weights_only=False)["state_dict"])
            mat.eval()
            v15_pred.append(m15(Xr, Xd)["eps_diag"])
            attn_pred.append(mat(Xr, Xd))

        def ch_mae(preds, ch):
            return float(np.mean([(p[:, ch] - y[:, ch]).abs().mean().item() for p in preds]))
        def tot_mae(preds):
            return float(np.mean([(p - y).abs().mean().item() for p in preds]))

        aR, aP = ALPHA.get(variant, (0.5, 0.5))
        fuse = []
        for ph, da in zip(v15_pred, attn_pred):
            f = ph.clone(); f[:, 0] = aR*ph[:, 0]+(1-aR)*da[:, 0]; f[:, 1] = aP*ph[:, 1]+(1-aP)*da[:, 1]
            fuse.append(f)
        return dict(
            v15_R=ch_mae(v15_pred, 0), v15_psi=ch_mae(v15_pred, 1), v15_tot=tot_mae(v15_pred),
            attn_R=ch_mae(attn_pred, 0), attn_psi=ch_mae(attn_pred, 1), attn_tot=tot_mae(attn_pred),
            fuse_R=ch_mae(fuse, 0), fuse_psi=ch_mae(fuse, 1), fuse_tot=tot_mae(fuse),
            aR=aR, aP=aP,
        )

    print(f"\n逐分支 × 逐通道 {args.bucket} MAE (3 seed mean) — 验证 'v15 ψ 是否远胜 attn'\n")
    hdr = (f"{'变体':<20s}| {'v15_R':>7s} {'v15_ψ':>7s} {'v15_tot':>8s} | "
           f"{'attn_R':>7s} {'attn_ψ':>7s} {'attn_tot':>8s} | "
           f"{'ψ优势%':>7s} | {'fuse_R':>7s} {'fuse_ψ':>7s} (αR/αψ)")
    print(hdr); print("-"*len(hdr))
    for v in args.variants:
        try:
            r = per_branch(v)
        except FileNotFoundError as e:
            print(f"{v:<20s}| [skip] {e}"); continue
        psi_gain = 100.0 * (r["attn_psi"] - r["v15_psi"]) / r["attn_psi"]  # v15 比 attn 在 ψ 上好多少
        print(f"{v:<20s}| {r['v15_R']:7.4f} {r['v15_psi']:7.4f} {r['v15_tot']:8.4f} | "
              f"{r['attn_R']:7.4f} {r['attn_psi']:7.4f} {r['attn_tot']:8.4f} | "
              f"{psi_gain:6.1f}% | {r['fuse_R']:7.4f} {r['fuse_psi']:7.4f} "
              f"({r['aR']:.2f}/{r['aP']:.2f})")
    print("\n判读:")
    print("  · v15_ψ ≪ attn_ψ (ψ优势% 为正且大) → 证实 v15 在磁链通道远胜纯数据 = 融合的引擎")
    print("  · v15_R ≥ attn_R (R 通道 v15 不占优, CRLB 限制) → 总分被 R 拖平")
    print("  · fuse_R/fuse_ψ 应与 logs/fair_*.log 的 'far 分通道' 完全一致 = 本脚本正确")
    print("  · full 档若 ψ优势% 大幅缩小 → 全因素叠加把物理 ψ 也带坏 (对应 α_ψ 从~0.85 掉到 0.478)")


if __name__ == "__main__":
    main()
