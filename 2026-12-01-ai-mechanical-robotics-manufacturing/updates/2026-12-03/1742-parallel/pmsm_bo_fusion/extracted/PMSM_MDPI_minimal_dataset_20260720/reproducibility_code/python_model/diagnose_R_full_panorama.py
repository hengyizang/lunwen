"""
diagnose_R_full_panorama.py — R 通道全景诊断 (一次跑完, 纯分析/纯LS, 不训练网络)

目标: 解释 6/3 调查里唯一没挖到底的现象——far 区 ε_R 物理梯度 split-half cos=-0.765
      (结构性分裂, 非随机噪声), 并判断 R 通道还有没有 10-20% 的真实提升空间。

【已封档、本脚本不再碰的方向】(四天日志已证失败/触顶):
  物理软约束(v14/v15)、大batch梯度(v16)、轴对齐、Δ精修(真Δ上界)、调λ/通道权重。

【本脚本查的 7 个角度】(全部纯信号/纯LS, 几分钟):
  模块1: 按工况(disturbance_type)分组的 R d轴可辨识性 (条件数/夹角/激励)
  模块2: 按工况分组的 split-half cos —— 验证 -0.765 是否被工况切开
  模块3: 每台电机的工况窗口构成 —— 判断"多工况联立解R"可行性(方向Y)
  模块4: 单窗口直接 LS 解 ε_R 的可行性 (方向B前置: X_diag解总R - X_ref的Δ → ε_R?)
  模块5: 逐样本 R可辨识性 vs ε_R-LS误差 的相关 —— 可辨识性能否预测哪些样本估不准
  模块6: 激励强度光谱 (各工况 i_d 变化幅度分布)
  模块7: 多工况联立解 ε_R 的初步验证 (同电机多窗口拼起来解, 看far精度能否反超单窗口)

【关键: 电机分组】
  需要把样本按"同一台电机"分组。优先用 motor_params 四参数完全相同来识别同一电机
  (同电机不同工况窗口, 参数 Δ 相同, 只有 disturbance_type/噪声种子不同)。

用法:
  python diagnose_R_full_panorama.py \
    --proj-root "/Users/jingkai/Downloads/v2prime_pilot 4" \
    --data-dir  "/Users/jingkai/Downloads/v2prime_pilot 4/data_matlab_v2"
"""
import sys, os, argparse, math
from collections import defaultdict, Counter
import torch, numpy as np


def load_split_any(data_dir, candidates, adapter=None, name_for_adapter=None):
    if adapter is not None:
        try:
            d = adapter(data_dir, name_for_adapter)
            return d, name_for_adapter+".pt"
        except Exception:
            pass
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

    # ---- 载入各档 (主桶经 adapter; stress 直接 load) ----
    BUCKETS=[]
    data={}
    for lab,sp in [("ID","test_id"),("mid","test_ood_mid"),("far","test_ood_far")]:
        d=load_matlab_split(args.data_dir, sp); data[lab]=d; BUCKETS.append(lab)
    for lab,cands in [("xtm",["test_ood_xtm.pt","test_ood_xtm_v2.pt"]),
                      ("ext",["test_ood_ext.pt","test_ood_ext_v2.pt"])]:
        d,fn=load_split_any(args.data_dir,cands)
        if d: data[lab]=d; BUCKETS.append(lab)
    DEV={"ID":"±10%","mid":"±20%","far":"±30%","xtm":"±40%","ext":"±50%"}
    print("="*96)
    print("R 通道全景诊断 | 档位:", BUCKETS)
    print("="*96)

    def true_delta(d):
        mp=d.get("motor_params")
        if mp is None: return None
        return torch.stack([(mp["R_s"]-R0)/R0,(mp["L_d"]-LD0)/LD0,
                            (mp["L_q"]-LQ0)/LQ0,(mp["psi_f"]-PSI0)/PSI0],1).float()
    def dist_types(d):
        dts=d.get("disturbance_type")
        return list(dts) if dts is not None else None

    # ============ 公共: d轴对 ε_R 的可辨识性几何 (逐样本) ============
    # d轴方程: ∫u_d = R·∫i_d + L_d·Δi_d − L_q·∫ω·i_q
    # ε_R 进 R = R0(1+Δ_R)(1+ε_R); ∂r_d/∂ε_R ∝ R0(1+Δ_R)·∫i_d
    # 与之竞争(混淆)的列: L_d 项系数 Δi_d, L_q 项系数 ∫ω·i_q
    # 可辨识性 = ∂r/∂ε_R 向量 与 [L_d列, L_q列] 张成子空间 的夹角(越大越可辨)
    def daxis_terms(X):
        ud=X[...,0]*Ub; idc=X[...,2]*Ib; iqc=X[...,3]*Ib; w=X[...,4]*Wb
        cum=lambda v: torch.cumsum(v,1)*dt
        col_R = cum(idc)          # (B,T)  R 列 = ∫i_d
        col_Ld= (idc-idc[:,0:1])  # (B,T)  L_d 列 = Δi_d (端点差的逐点版用增量)
        col_Lq= -cum(w*iqc)       # (B,T)  L_q 列
        return col_R, col_Ld, col_Lq

    def eps_R_identifiability(X):
        """逐样本: ε_R 灵敏度向量 与 (Ld,Lq) 子空间 的夹角(度) + 激励强度。
           夹角大=可辨识; 激励 = ‖∫i_d‖。返回 (angle_deg(B,), excite(B,))."""
        col_R,col_Ld,col_Lq=daxis_terms(X)   # 各 (B,T)
        B=col_R.shape[0]; angles=[]; excite=[]
        for b in range(B):
            a=col_R[b]; M=torch.stack([col_Ld[b],col_Lq[b]],1)  # (T,2)
            # a 在 M 列空间的投影残差 → 夹角
            try:
                # 最小二乘投影 a ≈ M c
                sol=torch.linalg.lstsq(M, a.unsqueeze(1)).solution
                proj=(M@sol).squeeze(1)
            except Exception:
                proj=torch.zeros_like(a)
            resid=a-proj
            na=a.norm().clamp_min(1e-12); nr=resid.norm()
            sin_ang=(nr/na).clamp(0,1)
            angles.append(math.degrees(math.asin(float(sin_ang))))
            excite.append(float(a.norm()))
        return np.array(angles), np.array(excite)

    # ============ 模块1: 按工况分组的 R d轴可辨识性 ============
    print("\n" + "#"*96)
    print("# 模块1: 按工况(disturbance_type)分组的 R 在 d 轴的可辨识性 (夹角越大越可辨, 激励越大越好)")
    print("#"*96)
    have_dist = dist_types(data["far"]) is not None
    if not have_dist:
        print("⚠️ 数据无 disturbance_type 字段, 模块1/2/3/6 跳过 (无法按工况分组)")
    else:
        for lab in BUCKETS:
            d=data[lab]; dts=dist_types(d)
            ang,exc=eps_R_identifiability(d["X_diag"])
            print(f"\n【{lab} {DEV[lab]}】(N={len(dts)})  按工况:")
            print(f"  {'工况':<16s} | {'n':<5s} | {'R可辨夹角°(mean/med)':<22s} | {'激励‖∫id‖(mean)':<16s}")
            print("  "+"-"*70)
            by=defaultdict(list)
            for i,t in enumerate(dts): by[t].append(i)
            for t in sorted(by):
                idx=np.array(by[t])
                print(f"  {t:<16s} | {len(idx):<5d} | {ang[idx].mean():6.1f} / {np.median(ang[idx]):6.1f}        | {exc[idx].mean():.4f}")
            print(f"  {'>>全部':<16s} | {len(dts):<5d} | {ang.mean():6.1f} / {np.median(ang):6.1f}        | {exc.mean():.4f}")
        print("\n判读: 若某些工况夹角大(可辨)、某些小(不可辨), 且 far 比 ID 分化更剧烈 → R的far崩塌被工况切开。")

    # ============ 模块4: 单窗口直接 LS 解 ε_R 可行性 (方向B前置) ============
    print("\n" + "#"*96)
    print("# 模块4: 单窗口直接 LS 解 ε_R 可行性  (X_diag解总R/X_ref解ΔR → 反推ε_R, 对比真值)")
    print("#   原理: R_diag=R0(1+ΔR)(1+εR), R_ref=R0(1+ΔR) → (1+εR)=R_diag/R_ref")
    print("#"*96)
    print(f"  {'档':<5s} | {'偏移':<6s} | {'εR_LS MAE':<11s} | {'εR_LS vs 真εR corr':<18s} | {'(对照)网络融合εR':<16s}")
    print("  "+"-"*78)
    # 网络融合 ε_R 的已知值 (来自终端, 仅作对照锚点)
    fused_R_ref={"ID":0.0359,"mid":0.0549,"far":0.0828,"xtm":0.0993,"ext":0.1268}
    for lab in BUCKETS:
        d=data[lab]
        with torch.no_grad():
            dlt_ref = solve_delta_LS_batch(d["X_ref"])    # (B,4) ΔR from healthy
            dlt_diag= solve_delta_LS_batch(d["X_diag"])   # (B,4) 总(Δ⊗ε) from faulty
        # R_ref=R0(1+ΔR_ref); R_diag=R0(1+ΔR_diag_total) ; εR = R_diag/R_ref - 1
        R_ref = (1+dlt_ref[:,0]); R_diag=(1+dlt_diag[:,0])
        epsR_ls = (R_diag/R_ref.clamp_min(1e-6) - 1.0)
        epsR_ls = epsR_ls.clamp(0,1)   # 物理上 εR∈[0,1]
        yR = d["y"][:,0]
        mae=float((epsR_ls-yR).abs().mean())
        # corr
        a=epsR_ls.numpy(); b=yR.numpy()
        corr=float(np.corrcoef(a,b)[0,1]) if a.std()>1e-6 and b.std()>1e-6 else float('nan')
        ref=fused_R_ref.get(lab,float('nan'))
        print(f"  {lab:<5s} | {DEV[lab]:<6s} | {mae:<11.4f} | {corr:<+18.3f} | {ref:.4f}")
    print("\n判读: 若 εR_LS MAE 在 far/ext 也不崩(接近或优于网络融合εR) → R可直接LS解, 继承OOD-robust(方向B成立, 可能10-20%提升)。")
    print("      若 εR_LS 在 far 崩(远差于网络) → 单窗口LS解εR不可行, 转方向Y(多窗口)或Z(诚实兜底)。")

    # ============ 模块5: 逐样本 R可辨识性 vs εR_LS误差 相关 ============
    print("\n" + "#"*96)
    print("# 模块5: 逐样本 R可辨识性(d轴夹角) 能否预测 εR_LS 误差 (相关性)")
    print("#"*96)
    print(f"  {'档':<5s} | {'corr(夹角, -|εR_LS误差|)':<24s} | {'高可辨子集(夹角>中位)εR_LS MAE':<28s} | {'低可辨子集 MAE':<14s}")
    print("  "+"-"*86)
    for lab in BUCKETS:
        d=data[lab]
        ang,exc=eps_R_identifiability(d["X_diag"])
        with torch.no_grad():
            dlt_ref=solve_delta_LS_batch(d["X_ref"]); dlt_diag=solve_delta_LS_batch(d["X_diag"])
        epsR_ls=((1+dlt_diag[:,0])/(1+dlt_ref[:,0]).clamp_min(1e-6)-1).clamp(0,1)
        err=(epsR_ls-d["y"][:,0]).abs().numpy()
        # 相关: 夹角越大(可辨) 误差应越小 → corr(ang, -err) 应为正
        corr=float(np.corrcoef(ang, -err)[0,1]) if ang.std()>1e-6 else float('nan')
        med=np.median(ang); hi=ang>med; lo=~hi
        print(f"  {lab:<5s} | {corr:<+24.3f} | {err[hi].mean():<28.4f} | {err[lo].mean():.4f}")
    print("\n判读: 若高可辨子集 MAE 明显<低可辨子集 → 可辨识性能预测哪些样本可信 → 支持'按可辨识性置信度输出'(方向Z)")
    print("      且支持'只在可辨识窗口估R'(方向Y)。")

    # ============ 模块3: 每台电机的工况窗口构成 (方向Y可行性) ============
    print("\n" + "#"*96)
    print("# 模块3: 每台电机有几个工况窗口? 能否找到'同电机多窗口'用于联立解R (方向Y)")
    print("#"*96)
    for lab in BUCKETS:
        d=data[lab]; mp=d.get("motor_params")
        if mp is None:
            print(f"  {lab}: 无 motor_params, 跳过分组"); continue
        # 用四参数指纹分组同一电机
        key=torch.stack([mp["R_s"],mp["L_d"],mp["L_q"],mp["psi_f"]],1).numpy()
        key_r=np.round(key,6)
        groups=defaultdict(list)
        for i,k in enumerate(map(tuple,key_r)): groups[k].append(i)
        sizes=[len(v) for v in groups.values()]
        dts=dist_types(d)
        multi=sum(1 for s in sizes if s>=2)
        print(f"  {lab} {DEV[lab]}: {len(groups)} 台电机, 每台窗口数 mean={np.mean(sizes):.2f} max={max(sizes)} | 有≥2窗口的电机: {multi}/{len(groups)}")
        if dts is not None and len(groups)>0:
            # 看多窗口电机里工况是否多样(联立才有意义)
            divers=[]
            for v in groups.values():
                if len(v)>=2: divers.append(len(set(dts[i] for i in v)))
            if divers:
                print(f"       多窗口电机里, 不同工况种类 mean={np.mean(divers):.2f} (>1 说明同电机有不同工况窗口, 联立有信息增益)")
    print("\n判读: 若每台电机有≥2个不同工况窗口 → 方向Y(多工况联立解R)有数据基础。")

    # ============ 模块7: 多工况联立解 ε_R 初步验证 (方向Y核心) ============
    print("\n" + "#"*96)
    print("# 模块7: 多工况联立解 εR vs 单窗口 —— 同电机多窗口的 LS 残差堆叠, far 精度能否提升")
    print("#"*96)
    for lab in ["far","ext"]:
        if lab not in data: continue
        d=data[lab]; mp=d.get("motor_params")
        if mp is None: print(f"  {lab}: 无 motor_params 跳过"); continue
        key_r=np.round(torch.stack([mp["R_s"],mp["L_d"],mp["L_q"],mp["psi_f"]],1).numpy(),6)
        groups=defaultdict(list)
        for i,k in enumerate(map(tuple,key_r)): groups[k].append(i)
        with torch.no_grad():
            dlt_ref=solve_delta_LS_batch(d["X_ref"]); dlt_diag=solve_delta_LS_batch(d["X_diag"])
        epsR_single=((1+dlt_diag[:,0])/(1+dlt_ref[:,0]).clamp_min(1e-6)-1).clamp(0,1).numpy()
        yR=d["y"][:,0].numpy()
        # 单窗口误差
        single_err=np.abs(epsR_single-yR)
        # 多窗口"联立"近似: 同电机所有窗口的 εR_single 取中位(稳健聚合, 模拟联立的降噪)
        multi_pred=np.zeros_like(epsR_single)
        n_multi=0
        for v in groups.values():
            if len(v)>=2:
                med=np.median(epsR_single[v]); 
                for i in v: multi_pred[i]=med
                n_multi+=len(v)
            else:
                for i in v: multi_pred[i]=epsR_single[i]
        multi_err=np.abs(multi_pred-yR)
        # 只在多窗口电机上比较
        multi_mask=np.array([len(groups[tuple(k)])>=2 for k in key_r])
        if multi_mask.sum()>0:
            print(f"  {lab} {DEV[lab]}: 多窗口电机样本 {int(multi_mask.sum())}个")
            print(f"     单窗口LS εR MAE = {single_err[multi_mask].mean():.4f}")
            print(f"     同电机多窗口中位聚合 εR MAE = {multi_err[multi_mask].mean():.4f}  ({(single_err[multi_mask].mean()-multi_err[multi_mask].mean())/single_err[multi_mask].mean()*100:+.1f}%)")
        else:
            print(f"  {lab}: 无多窗口电机, 无法验证联立")
    print("\n判读: 若多窗口聚合 MAE 明显<单窗口 → 方向Y(多工况联立)能救R, 值得做完整联立LS。")
    print("      (这里用中位聚合做快速近似; 真联立LS是把多窗口残差行堆叠, 信息增益更大)")

    # ============ 模块2: 按工况分组的 split-half cos (解释 -0.765) ============
    print("\n" + "#"*96)
    print("# 模块2: split-half 方向一致性 —— -0.765 是否被工况切开 (用 εR 灵敏度向量近似物理梯度方向)")
    print("#"*96)
    if not have_dist:
        print("⚠️ 无 disturbance_type, 跳过")
    else:
        def split_half_cos(idx_list, X):
            """对给定样本, 用 d轴 εR 灵敏度向量(∫i_d 加权 R0(1+ΔR)) 的样本平均方向做 split-half。"""
            if len(idx_list)<4: return None
            col_R,_,_=daxis_terms(X)
            vecs=col_R[idx_list]   # (m,T) 每样本一个灵敏度时序向量
            m=len(idx_list); half=m//2
            perm=np.random.RandomState(0).permutation(m)
            A=vecs[perm[:half]].mean(0); Bv=vecs[perm[half:2*half]].mean(0)
            c=float((A@Bv)/(A.norm()*Bv.norm()).clamp_min(1e-12))
            return c
        for lab in ["far","ext"]:
            if lab not in data: continue
            d=data[lab]; dts=dist_types(d); X=d["X_diag"]
            allc=split_half_cos(list(range(len(dts))), X)
            print(f"\n【{lab} {DEV[lab]}】全集 split-half cos = {allc:+.3f}" if allc else f"\n【{lab}】样本不足")
            by=defaultdict(list)
            for i,t in enumerate(dts): by[t].append(i)
            print("  分工况组内 split-half cos:")
            for t in sorted(by):
                c=split_half_cos(by[t], X)
                if c is not None:
                    print(f"    {t:<16s} (n={len(by[t]):3d}): {c:+.3f}")
            # 组间: 不同工况的平均方向两两 cos
            col_R,_,_=daxis_terms(X)
            means={t: col_R[by[t]].mean(0) for t in by if len(by[t])>=2}
            ts=sorted(means)
            print("  组间(不同工况)平均方向两两 cos:")
            for i in range(len(ts)):
                for j in range(i+1,len(ts)):
                    a=means[ts[i]]; b=means[ts[j]]
                    c=float((a@b)/(a.norm()*b.norm()).clamp_min(1e-12))
                    print(f"    {ts[i]:<14s} vs {ts[j]:<14s}: {c:+.3f}")
        print("\n判读: 若组内 cos 高(+)、组间 cos 低/负 → -0.765 确由工况切开 → R的far分裂=工况异质 → 方向X/Y成立。")

    # ============ 模块6: 激励强度光谱 ============
    print("\n" + "#"*96)
    print("# 模块6: 各工况 d轴激励强度 (i_d 变化幅度) 光谱 —— 哪些工况天生利于辨R")
    print("#"*96)
    if have_dist:
        for lab in ["ID","far"]:
            if lab not in data: continue
            d=data[lab]; dts=dist_types(d); X=d["X_diag"]
            idc=X[...,2]*Ib
            id_range=(idc.max(1).values-idc.min(1).values).numpy()  # 每样本 i_d 峰峰值
            by=defaultdict(list)
            for i,t in enumerate(dts): by[t].append(i)
            print(f"\n【{lab} {DEV[lab]}】i_d 峰峰值 (越大越利于d轴辨R):")
            for t in sorted(by):
                idx=np.array(by[t])
                print(f"    {t:<16s}: mean={id_range[idx].mean():.3f}  median={np.median(id_range[idx]):.3f}")
    print("\n" + "="*96)
    print("诊断完成。重点看: 模块4(单窗口LS能否解εR) + 模块7(多窗口聚合能否提升) + 模块2(-0.765是否工况切开)")
    print("="*96)

if __name__=="__main__":
    main()
