"""
diagnose_R_conditioning.py — R 通道病因的最终区分诊断 (纯分析/纯LS, 不训练)

【要回答的唯一问题】
  模块1 测出"R 在 d 轴可辨识夹角只有 0.5-8°"。这个"难"到底来自:
    病因A = 纯力臂小: R 列 ∫i_d 的绝对能量本就不足 (物理极限, 救不了)
    病因B = 病态接近: R 列与电感列 (L_d,L_q) 数值接近、条件数差 (部分工况可能可救)
  两者处理方式完全不同, 必须区分。

【d 轴积分方程的设计矩阵】(与项目积分LS同口径)
  ∫u_d dt = R·∫i_d dt + L_d·Δi_d + L_q·(−∫ω_e i_q dt)
  设计矩阵 A = [ col_R, col_Ld, col_Lq ], 各列是 (T,) 时序向量:
    col_R  = ∫i_d dt        (cumsum*dt)
    col_Ld = i_d − i_d[0]    (Δi_d 的逐点形式; 积分后 L_d 项 = L_d·Δi_d)
    col_Lq = −∫ω_e i_q dt
  注意: col_R=∫i_d 与 col_Ld≈i_d 差一阶积分 → 对正弦是 sin vs cos, 正交不共线
        (修正之前的错误论断)。真正的难点要靠下面的量化区分。

【测 5 个量, 逐样本】
  1. 条件数 κ(A) = σ_max/σ_min  —— 大=病态(病因B); 看它是否随工况/OOD变化
  2. R 列剩余能量【绝对值】‖col_R − proj_{Ld,Lq}(col_R)‖  —— 小=力臂不足(病因A)
  3. R 列剩余能量【占比】= 上者/‖col_R‖ = sin(夹角)  —— 模块1那个量, 复算交叉验证
  4. εR 的 LS 解误差 与 (κ, 剩余能量) 的相关 —— 哪个量能预测样本可信度?
  5. 【关键新测】按"可辨识质量"加权的同电机多窗口联立 vs 等权中位(模块7失败的那个)
     —— 模块7用等权中位失败; 这里用 1/κ 或 剩余能量 加权, 看能否救回 far

【病因判定逻辑】
  · 若 κ 普遍大(>1e3) 且剩余能量占比小 → 病因B为主(病态), 加权联立有希望
  · 若 κ 不大 但 R列绝对能量就小 → 病因A为主(力臂), 物理极限, 写limitation
  · 若加权联立 far εR 明显优于单窗口 → 找到救援方向; 否则 R 这条线可严谨收尾

用法:
  python diagnose_R_conditioning.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2"
"""
import sys, os, argparse, math
from collections import defaultdict
import torch, numpy as np


def load_split_any(data_dir, candidates):
    for name in candidates:
        p = os.path.join(data_dir, name)
        if os.path.exists(p):
            raw = torch.load(p, weights_only=False)
            return {"X_ref": raw["X_ref"], "X_diag": raw["X_diag"], "y": raw["y"],
                    "motor_params": raw.get("motor_params"),
                    "disturbance_type": raw.get("disturbance_type")}, name
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--proj-root", required=True)
    ap.add_argument("--data-dir", required=True)
    args = ap.parse_args()

    root = os.path.abspath(args.proj_root); mateval = os.path.join(root, "matlab_eval")
    for p in (mateval, root):
        if p in sys.path: sys.path.remove(p)
        sys.path.insert(0, p)
    import config as _cfg
    assert hasattr(_cfg, "MOTOR_NOMINAL"), f"撞到第三方 config: {_cfg.__file__}"
    from config import MOTOR_NOMINAL, PU_BASE, DT
    from data_adapter import load_matlab_split
    from test_scheme3_v13_pilot import solve_delta_LS_batch

    R0=MOTOR_NOMINAL["R_s_0"]; LD0=MOTOR_NOMINAL["L_d"]; LQ0=MOTOR_NOMINAL["L_q"]; PSI0=MOTOR_NOMINAL["psi_f_0"]
    Ub=PU_BASE["U_base"]; Ib=PU_BASE["I_base"]; Wb=PU_BASE["omega_base"]; dt=DT

    data={}; BUCKETS=[]
    for lab,sp in [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far")]:
        data[lab]=load_matlab_split(args.data_dir, sp); BUCKETS.append(lab)
    for lab,cands in [("xtm",["test_ood_xtm.pt","test_ood_xtm_v2.pt"]),
                      ("ext",["test_ood_ext.pt","test_ood_ext_v2.pt"])]:
        d,fn=load_split_any(args.data_dir,cands)
        if d: data[lab]=d; BUCKETS.append(lab)
    DEV={"ID":"±10%","mid":"±20%","far":"±30%","xtm":"±40%","ext":"±50%"}
    print("="*98); print("R 通道病因区分诊断 | 档位:", BUCKETS); print("="*98)

    def design_matrix(X):
        """返回每样本的 d 轴设计矩阵三列 (B,T,3) = [col_R, col_Ld, col_Lq], 物理量纲。"""
        idc=X[...,2]*Ib; iqc=X[...,3]*Ib; w=X[...,4]*Wb
        cum=lambda v: torch.cumsum(v,1)*dt
        col_R = cum(idc)                       # ∫i_d
        col_Ld= idc - idc[:,0:1]               # Δi_d
        col_Lq= -cum(w*iqc)                    # −∫ω i_q
        return torch.stack([col_R,col_Ld,col_Lq], dim=2)   # (B,T,3)

    def per_sample_metrics(X):
        """逐样本: 条件数κ, R列剩余能量(绝对), 剩余能量占比(=sinθ)。"""
        A_all=design_matrix(X)   # (B,T,3)
        B=A_all.shape[0]
        kappa=np.zeros(B); res_abs=np.zeros(B); res_ratio=np.zeros(B); colR_norm=np.zeros(B)
        for b in range(B):
            A=A_all[b]                      # (T,3)
            # 列归一化前先记 R 列绝对能量
            aR=A[:,0]; M=A[:,1:3]           # R列, 电感子空间
            colR_norm[b]=float(aR.norm())
            # 条件数 (对原始未归一化矩阵, 反映真实数值病态)
            try:
                s=torch.linalg.svdvals(A)
                kappa[b]=float(s[0]/s[-1].clamp_min(1e-30))
            except Exception:
                kappa[b]=np.inf
            # R 列在电感子空间的投影残差
            try:
                sol=torch.linalg.lstsq(M, aR.unsqueeze(1)).solution
                proj=(M@sol).squeeze(1)
            except Exception:
                proj=torch.zeros_like(aR)
            r=aR-proj
            res_abs[b]=float(r.norm())
            res_ratio[b]=float((r.norm()/aR.norm().clamp_min(1e-12)))
        return kappa, res_abs, res_ratio, colR_norm

    # εR 的 LS 解 (同模块4口径)
    def epsR_ls(d):
        with torch.no_grad():
            dlt_ref=solve_delta_LS_batch(d["X_ref"]); dlt_diag=solve_delta_LS_batch(d["X_diag"])
        return ((1+dlt_diag[:,0])/(1+dlt_ref[:,0]).clamp_min(1e-6)-1).clamp(0,1)

    # ===== 测1+2+3: 条件数 / R列绝对能量 / 剩余占比, 分档 =====
    print("\n"+"#"*98)
    print("# 测1-3: 条件数κ(A) | R列绝对能量‖∫i_d‖ | R列剩余能量(绝对) | 剩余占比sinθ(=可辨识度)")
    print("#   病因A(力臂): R列绝对能量/剩余绝对 小 ; 病因B(病态): κ 大")
    print("#"*98)
    print(f"{'档':<5s}|{'偏移':<6s}| κ(med) | κ(p90) | ‖∫id‖(med)| 剩余能量abs(med)| 剩余占比(med)| 剩余占比(p90)")
    print("-"*98)
    metrics_cache={}
    for lab in BUCKETS:
        k,ra,rr,cn=per_sample_metrics(data[lab]["X_diag"])
        metrics_cache[lab]=(k,ra,rr,cn)
        print(f"{lab:<5s}|{DEV[lab]:<6s}| {np.median(k):6.0f} | {np.percentile(k,90):6.0f} | "
              f"{np.median(cn):8.3f} | {np.median(ra):13.4f} | {np.median(rr):11.4f} | {np.percentile(rr,90):.4f}")
    print("-"*98)
    print("解读: ")
    print("  · κ 看绝对大小: <100 良态; 100-1e3 中等; >1e3 病态(病因B嫌疑)")
    print("  · 剩余占比(sinθ)=模块1夹角的sin; 越大越可辨。看它在好样本(p90)能到多少 → 有无'可辨识子集'")
    print("  · R列绝对能量 vs 剩余能量abs: 若剩余abs≪R列norm 说明大部分R信号被电感吸收(力臂+病态共同)")

    # ===== 测4: 哪个量能预测 εR_LS 误差 =====
    print("\n"+"#"*98)
    print("# 测4: 条件数/剩余占比 哪个能预测 εR_LS 误差? (相关性 + 分位子集对比)")
    print("#"*98)
    print(f"{'档':<5s}| corr(−κ,−err)| corr(剩余占比,−err)| 低κ25%子集 MAE | 高剩余占比25%子集 MAE | 全体 MAE")
    print("-"*98)
    for lab in BUCKETS:
        k,ra,rr,cn=metrics_cache[lab]
        eR=epsR_ls(data[lab]).numpy(); yR=data[lab]["y"][:,0].numpy()
        err=np.abs(eR-yR)
        c_k = float(np.corrcoef(-k, -err)[0,1]) if np.std(k)>0 else float('nan')
        c_r = float(np.corrcoef(rr, -err)[0,1]) if np.std(rr)>0 else float('nan')
        # 低条件数 25% (最良态) 子集
        idx_lowk=np.argsort(k)[:len(k)//4]
        # 高剩余占比 25% (最可辨) 子集
        idx_hir=np.argsort(rr)[-len(rr)//4:]
        print(f"{lab:<5s}| {c_k:+11.3f} | {c_r:+16.3f} | {err[idx_lowk].mean():13.4f} | "
              f"{err[idx_hir].mean():19.4f} | {err.mean():.4f}")
    print("-"*98)
    print("解读: 若'最良态/最可辨'子集 MAE 明显<全体 → 存在可信子集, 加权救援有望(测5验证)")
    print("       若子集 MAE ≈ 全体 → 所有样本一样难, 是均匀的物理极限(写limitation)")

    # ===== 测5: 按可辨识质量加权的同电机多窗口联立 (模块7用等权失败, 这里用加权) =====
    print("\n"+"#"*98)
    print("# 测5: 同电机多窗口——等权中位(模块7,已知失败) vs 按质量加权 vs 仅取最佳窗口")
    print("#   质量权重 = 剩余占比/κ (可辨识度高、病态低的窗口权重大)")
    print("#"*98)
    for lab in ["far","ext"]:
        if lab not in data: continue
        d=data[lab]; mp=d.get("motor_params")
        if mp is None: print(f"  {lab}: 无 motor_params 跳过"); continue
        k,ra,rr,cn=metrics_cache[lab]
        eR=epsR_ls(d).numpy(); yR=d["y"][:,0].numpy()
        quality = rr/np.maximum(k,1e-6)     # 质量分: 可辨高、病态低 → 大
        key_r=np.round(torch.stack([mp["R_s"],mp["L_d"],mp["L_q"],mp["psi_f"]],1).numpy(),6)
        groups=defaultdict(list)
        for i,kk in enumerate(map(tuple,key_r)): groups[kk].append(i)
        single=np.abs(eR-yR)
        pred_med=np.zeros_like(eR); pred_wt=np.zeros_like(eR); pred_best=np.zeros_like(eR)
        for v in groups.values():
            v=np.array(v)
            if len(v)>=2:
                pred_med[v]=np.median(eR[v])
                w=quality[v]; w=w/ (w.sum()+1e-12)
                pred_wt[v]=float((w*eR[v]).sum())
                pred_best[v]=eR[v][np.argmax(quality[v])]   # 只取质量最高窗口
            else:
                pred_med[v]=eR[v]; pred_wt[v]=eR[v]; pred_best[v]=eR[v]
        mask=np.array([len(groups[tuple(kk)])>=2 for kk in key_r])
        if mask.sum()==0: print(f"  {lab}: 无多窗口电机"); continue
        print(f"\n  {lab} {DEV[lab]} (多窗口电机样本 {int(mask.sum())}):")
        print(f"    单窗口LS           MAE = {single[mask].mean():.4f}")
        print(f"    等权中位(模块7)     MAE = {np.abs(pred_med-yR)[mask].mean():.4f}")
        print(f"    按质量加权         MAE = {np.abs(pred_wt-yR)[mask].mean():.4f}")
        print(f"    仅取最佳质量窗口    MAE = {np.abs(pred_best-yR)[mask].mean():.4f}")
        # 对照: 网络融合 εR (far 0.0828, ext 0.1268)
        ref={"far":0.0828,"ext":0.1268}.get(lab)
        print(f"    [对照] 网络融合 εR  MAE = {ref:.4f}")
    print("-"*98)
    print("解读: 若'按质量加权'或'仅取最佳窗口' MAE 明显<单窗口、且接近/优于网络融合εR")
    print("       → 找到 R 救援方向(加权联立), 值得做完整加权LS, 可能10-20%提升")
    print("       若都不优于单窗口/网络 → R 确无物理救援空间, 严谨收尾写limitation")

    # ===== 测6: 工况级 κ 与可辨识度 (定位哪些工况天生良态) =====
    print("\n"+"#"*98)
    print("# 测6: 分工况的 κ 与剩余占比 (哪些工况天生利于辨R, 为'选工况'提供依据)")
    print("#"*98)
    for lab in ["ID","far","ext"]:
        if lab not in data: continue
        dts=data[lab].get("disturbance_type")
        if dts is None: print(f"  {lab}: 无工况标签"); continue
        k,ra,rr,cn=metrics_cache[lab]
        by=defaultdict(list)
        for i,t in enumerate(list(dts)): by[t].append(i)
        print(f"\n  【{lab} {DEV[lab]}】")
        print(f"    {'工况':<16s}| κ(med) | 剩余占比(med) | R列能量(med)")
        for t in sorted(by):
            idx=np.array(by[t])
            print(f"    {t:<16s}| {np.median(k[idx]):6.0f} | {np.median(rr[idx]):11.4f} | {np.median(cn[idx]):.3f}")
    print("\n"+"="*98)
    print("最终判读路径:")
    print("  测1-3定病因(力臂A还是病态B) → 测4看有无可信子集 → 测5看加权联立能否救 → 测6看可否选工况")
    print("  四者一致指向'有可辨识子集且加权能救' = R有救; 一致指向'均匀难' = 物理极限, 收尾")
    print("="*98)

if __name__=="__main__":
    main()
