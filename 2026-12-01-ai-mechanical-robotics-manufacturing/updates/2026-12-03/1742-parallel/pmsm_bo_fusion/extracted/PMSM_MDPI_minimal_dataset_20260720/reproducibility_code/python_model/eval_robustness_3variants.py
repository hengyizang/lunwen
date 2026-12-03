"""
eval_robustness_3variants.py — 非理想鲁棒性：三变体(ideal/noise/harmonic)退化曲线

═══ 目的(回应 H1：纯理想仿真) ═══
  证明"训练于理想、测试于非理想"时, 本方法(物理观测器+融合)比纯数据基线退化更少。
  这是把"我们对非理想鲁棒"从声称变成数据的核心交付物。

═══ 正确的测法(关键) ═══
  · 所有模型都用【ideal 数据训练的现成 ckpt】, 不在非理想数据上重训。
  · 在 ideal / noise / harmonic 三套数据上分别评测同一组 ckpt。
  · 看谁的 MAE 随"信号变脏"上升得慢 → 谁更鲁棒。
  · 本方法的物理分支(v15)走积分-LS, 对噪声/谐波天然抑制(∫低通), 预期退化最小。
  · 纯数据 SASEN/AttnLSTM 没有物理先验, 预期退化更明显。

═══ 数据准备(先做, 见文件末尾命令) ═══
  用仿真端 mat_to_pt_v2.py 把 noise/harmonic 的 .mat 转成 .pt:
    python mat_to_pt_v2.py --data-dir matlab_data_v2_noise    --out-dir pt_v2_noise
    python mat_to_pt_v2.py --data-dir matlab_data_v2_harmonic --out-dir pt_v2_harmonic
  转出的文件名带 _v2 后缀(test_id_v2.pt); 本脚本用 --suffix 处理这个映射。

═══ KF 去噪 ═══
  本脚本先跑【无 KF】基线退化曲线(第一步)。KF 消融作为第二步(--with-kf 开关预留, 见 TODO)。

用法:
  python eval_robustness_3variants.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --ideal-dir "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2" \
    --noise-dir "/Users/jingkai/Downloads/v2prime_pilot 4/pt_v2_noise" \
    --harmonic-dir "/Users/jingkai/Downloads/v2prime_pilot 4/pt_v2_harmonic" \
    --v15-ckpt-dir "/Users/jingkai/Downloads/v2prime_pilot 4/matlab_eval/checkpoints_unified" \
    --seeds 42 43 44 --aR 0.393 --aP 0.836
"""
import sys, os, glob, argparse
import torch, numpy as np


def load_pt(d, split, suffix):
    """加载一个 split 的 pt; suffix='' 用 test_id.pt, '_v2' 用 test_id_v2.pt。"""
    for name in [f"{split}{suffix}.pt", f"{split}.pt", f"{split}_v2.pt"]:
        p = os.path.join(d, name)
        if os.path.exists(p):
            raw = torch.load(p, weights_only=False)
            return {"X_ref": raw["X_ref"], "X_diag": raw["X_diag"], "y": raw["y"]}
    raise FileNotFoundError(f"{split} not in {d} (tried suffix '{suffix}')")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--ideal-dir", required=True)
    ap.add_argument("--noise-dir", required=True)
    ap.add_argument("--harmonic-dir", required=True)
    ap.add_argument("--v15-ckpt-dir", required=True)
    ap.add_argument("--attn-ckpt-dir", default=None)
    ap.add_argument("--seeds", nargs="+", type=int, default=[42,43,44])
    ap.add_argument("--aR", type=float, default=0.393)
    ap.add_argument("--aP", type=float, default=0.836)
    ap.add_argument("--include-competitors", action="store_true",
                    help="是否也评测 SASEN/Demag-PINN(需其在ideal上训练的ckpt; 默认只评本方法两分支)")
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    from test_scheme3_v15_pilot import PINNLSTMShared_v15
    from train_paired_baselines import AttentionLSTMPaired
    attn_dir = args.attn_ckpt_dir or os.path.join(mateval, "checkpoints_unified")

    # 三变体目录 + 各自文件名后缀
    VARIANTS = [
        ("ideal",    args.ideal_dir,    ""),     # 模型端原pt, 不带后缀
        ("noise",    args.noise_dir,    "_v2"),  # 转出的带_v2
        ("harmonic", args.harmonic_dir, "_v2"),
    ]
    BUCKETS = [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far"),
               ("xtm","test_ood_xtm"),("ext","test_ood_ext")]

    def find(d,pats):
        for pat in pats:
            h=glob.glob(os.path.join(d,pat))
            if h: return h[0]
        return None

    # 预加载三套数据
    data = {}
    for vname, vdir, suf in VARIANTS:
        data[vname] = {}
        for blab, bsplit in BUCKETS:
            try:
                data[vname][blab] = load_pt(vdir, bsplit, suf)
            except FileNotFoundError as e:
                print(f"⚠️ {vname}/{blab}: {e} — 跳过该桶")
    print("数据加载完成:", {v:list(data[v].keys()) for v in data})

    # 加载 ideal 训练的 ckpt, 在三变体上前向
    def fuse(epsP, epsA, aR, aP):
        f=epsP.clone(); f[:,0]=aR*epsP[:,0]+(1-aR)*epsA[:,0]; f[:,1]=aP*epsP[:,1]+(1-aP)*epsA[:,1]; return f

    # 收集: results[variant][bucket] = list of per-seed dict(phys, data, y)
    results = {v:{b:[] for b,_ in BUCKETS} for v,_,_ in VARIANTS}
    for s in args.seeds:
        vp=find(args.v15_ckpt_dir,[f"pinn_v15*seed{s}.pt"]); assert vp, f"seed{s} 缺 v15"
        m15=PINNLSTMShared_v15(5,64,2,4,0.5)
        m15.load_state_dict(torch.load(vp,weights_only=False,map_location="cpu")["state_dict"]); m15.eval()
        ap_=find(attn_dir,[f"attn_lstm_paired_na_seed{s}.pt",f"attn_lstm_paired_seed{s}.pt"]); assert ap_, f"seed{s} 缺 attn"
        mat=AttentionLSTMPaired(64,2,32)
        mat.load_state_dict(torch.load(ap_,weights_only=False,map_location="cpu")["state_dict"]); mat.eval()
        print(f"seed{s}: v15←{os.path.basename(vp)} attn←{os.path.basename(ap_)}")
        for vname,_,_ in VARIANTS:
            for blab,_ in BUCKETS:
                if blab not in data[vname]: continue
                d=data[vname][blab]
                with torch.no_grad():
                    ph=m15(d["X_ref"],d["X_diag"])["eps_diag"]
                    da=mat(d["X_ref"],d["X_diag"])
                results[vname][blab].append({"phys":ph,"data":da,"y":d["y"]})

    def mae(vname,blab,which,aR,aP):
        rs=results[vname][blab]
        if not rs: return None
        vals=[]
        for r in rs:
            if which=="fuse": pred=fuse(r["phys"],r["data"],aR,aP)
            elif which=="phys": pred=r["phys"]
            elif which=="data": pred=r["data"]
            vals.append((pred-r["y"]).abs().mean().item())
        return float(np.mean(vals))

    aR,aP=args.aR,args.aP
    print("\n"+"="*100)
    print("三变体退化曲线 (ε MAE, 3 seed 均值; 所有模型均为 ideal 训练, 测于三变体)")
    print("="*100)
    for which,wname in [("fuse","本方法(分通道融合)"),("phys","物理分支v15"),("data","数据分支AttnLSTM")]:
        print(f"\n【{wname}】")
        print(f"{'桶':<5s} | {'ideal':<9s} | {'noise':<9s} | {'退化%':<8s} | {'harmonic':<9s} | {'退化%':<8s}")
        print("-"*70)
        for blab,_ in BUCKETS:
            mi=mae("ideal",blab,which,aR,aP)
            mn=mae("noise",blab,which,aR,aP)
            mh=mae("harmonic",blab,which,aR,aP)
            if mi is None: continue
            dn=f"{(mn-mi)/mi*100:+.1f}%" if mn else "—"
            dh=f"{(mh-mi)/mi*100:+.1f}%" if mh else "—"
            sn=f"{mn:.4f}" if mn else "—"; sh=f"{mh:.4f}" if mh else "—"
            print(f"{blab:<5s} | {mi:<9.4f} | {sn:<9s} | {dn:<8s} | {sh:<9s} | {dh:<8s}")
    print("-"*70)

    # 退化幅度汇总(far档, 最关心)
    print("\n"+"="*100)
    print("退化幅度对比 (far 档, ideal→harmonic 的 MAE 上升%; 越小越鲁棒)")
    print("="*100)
    for which,wname in [("fuse","本方法融合"),("phys","物理分支"),("data","数据分支")]:
        mi=mae("ideal","far",which,aR,aP); mh=mae("harmonic","far",which,aR,aP)
        if mi and mh:
            print(f"  {wname:<16s}: {mi:.4f} → {mh:.4f}  退化 {(mh-mi)/mi*100:+.1f}%")
    print("\n判读:")
    print("  · 若本方法/物理分支退化% < 数据分支 → 证明物理观测器对非理想更鲁棒(H1 补强成立)")
    print("  · 物理分支退化最小 = 积分-LS 对噪声/谐波天然抑制的直接证据")
    print("  · 若三者退化都很小 → 说明增强信号较温和, 可建议仿真端加'重噪声档'再测")

if __name__=="__main__":
    main()
