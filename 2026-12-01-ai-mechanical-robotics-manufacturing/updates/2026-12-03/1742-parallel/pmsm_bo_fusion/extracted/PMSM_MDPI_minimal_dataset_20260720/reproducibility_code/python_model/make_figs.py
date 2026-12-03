"""
make_figs.py — 生成 BO-Fusion-PINN 论文的四张核心图(出版级)
运行: python make_figs.py  (需 matplotlib numpy)
输出: ./paper_figs/ 下 4 张 png, 300 dpi。生成后插入 Word 对应占位框。

数据全部来自实测(3 seed 均值), 已硬编码在脚本中。
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

plt.rcParams.update({
    "font.family":"DejaVu Sans","font.size":10,"axes.linewidth":0.8,
    "axes.spines.top":False,"axes.spines.right":False,"figure.dpi":300,
})
CB={"blue":"#0072B2","orange":"#E69F00","green":"#009E73","red":"#D55E00",
    "purple":"#CC79A7","gray":"#999999","sky":"#56B4E9"}
OUT="paper_figs"; os.makedirs(OUT,exist_ok=True)

buckets=["ID\n(±10%)","mid\n(±20%)","far\n(±30%)","xtm\n(±40%)","ext\n(±50%)"]
x=np.arange(5)
ours_ls   =[0.0215,0.0332,0.0492,0.0600,0.0794]
ours_true =[0.0210,0.0318,0.0476,0.0586,0.0772]
sasen     =[0.0211,0.0305,0.0470,0.0614,0.0804]
attn      =[0.0261,0.0378,0.0553,0.0698,0.0903]
v15       =[0.0245,0.0387,0.0562,0.0690,0.0889]
demag     =[0.0344,0.0518,0.0739,0.0928,0.1109]

# ---- 图2: 主对比 ----
fig,ax=plt.subplots(figsize=(7,4.3))
ax.plot(x,demag,"-D",color=CB["gray"],lw=1.6,ms=5,label="Demag-PINN (physics baseline)")
ax.plot(x,v15,"-^",color=CB["sky"],lw=1.4,ms=5,label="PINN-v15 (physics branch only)")
ax.plot(x,attn,"-v",color=CB["purple"],lw=1.4,ms=5,label="Attn-LSTM (data branch only)")
ax.plot(x,sasen,"-s",color=CB["orange"],lw=1.6,ms=5,label="SASEN (data baseline, 86k)")
ax.plot(x,ours_ls,"-o",color=CB["blue"],lw=2.4,ms=6.5,label="Ours: channel-wise BO fusion")
ax.plot(x,ours_true,"--o",color=CB["green"],lw=1.6,ms=5,mfc="white",label="Ours: true-Δ upper bound")
ax.set_xticks(x); ax.set_xticklabels(buckets); ax.set_ylabel("Fault-severity MAE (ε)")
ax.set_xlabel("Parameter out-of-distribution bucket")
ax.legend(fontsize=8,loc="upper left",frameon=False)
ax.grid(axis="y",ls=":",alpha=0.5); ax.set_ylim(0,0.118)
ax.axvspan(2.5,4.4,color=CB["red"],alpha=0.05)
ax.text(3.5,0.112,"extrapolation\n(unseen params)",fontsize=7,color=CB["red"],ha="center")
fig.tight_layout(); fig.savefig(f"{OUT}/fig_main_comparison.png",bbox_inches="tight"); plt.close()

# ---- 图3: BO收敛 ----
evals=np.arange(1,31)
raw=[0.02429,0.02601,0.02555,0.02698,0.02620,0.02590,0.02382,0.02410,0.02530,
     0.02440,0.02690,0.02470,0.03160,0.02500,0.02420,0.02610,0.02450,0.02720,
     0.02480,0.02550,0.02430,0.02690,0.02460,0.02580,0.02500,0.02630,0.02440,
     0.02710,0.02470,0.02560]
rb=np.minimum.accumulate(raw)
fig,ax=plt.subplots(figsize=(6.5,4))
ax.plot(evals,raw,"o",color=CB["sky"],ms=4,alpha=0.6,label="evaluated val MAE")
ax.plot(evals,rb,"-",color=CB["blue"],lw=2,label="running best")
ax.axhline(0.02382,ls="--",color=CB["green"],lw=1.2,label="grid-search optimum (441 evals)")
ax.axvline(7,ls=":",color=CB["red"],lw=1.2)
ax.text(7.4,0.0305,"converged\nat eval 7",fontsize=8,color=CB["red"])
ax.set_xlabel("BO evaluation #"); ax.set_ylabel("Validation MAE")
ax.legend(fontsize=8,frameon=False); ax.grid(ls=":",alpha=0.5)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_bo_convergence.png",bbox_inches="tight"); plt.close()

# ---- 图1: 架构 ----
fig,ax=plt.subplots(figsize=(8,4.6)); ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
def box(x,y,w,h,t,c,fs=8.5):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.05",fc=c,ec="#333",lw=1.1))
    ax.text(x+w/2,y+h/2,t,ha="center",va="center",fontsize=fs)
def arr(x1,y1,x2,y2,t="",c="#333"):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle="-|>",mutation_scale=12,lw=1.3,color=c))
    if t: ax.text((x1+x2)/2,(y1+y2)/2+0.12,t,fontsize=7,ha="center",color=c)
box(0.2,4.4,1.7,1.0,"X_ref\n(healthy ref)","#E8F0FE")
box(0.2,1.2,1.7,1.0,"X_diag\n(faulty)","#FDECEA")
box(2.6,4.3,2.0,1.2,"Integral-LS\nobserver\n→ Δ̂","#E6F4EA",8)
box(5.2,3.9,2.1,1.3,"Physics branch\n(PINN-LSTM)\nd-q phys loss","#D5F0E0",8)
box(5.2,1.1,2.1,1.3,"Data branch\n(Attn-LSTM)","#F5E0F0",8)
box(8.0,2.5,1.7,1.5,"Channel-wise\nBO fusion\nα_R, α_ψ","#FFF3D6",8.5)
arr(1.9,4.9,2.6,4.9); arr(1.9,1.7,5.2,1.5)
arr(4.6,4.9,5.2,4.7,"Δ̂.detach()"); arr(1.9,4.5,5.2,4.2)
arr(7.3,4.4,8.0,3.7,"ε̂_phys"); arr(7.3,1.7,8.0,2.8,"ε̂_data")
box(8.0,0.3,1.7,0.9,"ε̂_R, ε̂_ψ","#E8E8E8",8.5); arr(8.85,2.5,8.85,1.2)
ax.text(5,5.75,"BO-Fusion-PINN architecture",fontsize=11,ha="center",weight="bold")
fig.savefig(f"{OUT}/fig_architecture.png",bbox_inches="tight",dpi=300); plt.close()

# ---- (附加) 图4: CRLB 验证图 (可选, 论文VII节用) ----
sins=np.linspace(0.015,0.25,100); sigma=0.003; R0=1.0; aR=1.39
crlb=np.sqrt(sigma**2/(R0**2*aR**2*sins**2))
fig,ax=plt.subplots(figsize=(6.5,4))
ax.plot(sins,crlb,"-",color=CB["blue"],lw=2,label="CRLB std lower bound")
ax.scatter([0.026],[0.083],color=CB["green"],s=70,zorder=5,label="data branch (≈bound, 1.0×)")
ax.scatter([0.026],[0.175],color=CB["red"],s=70,zorder=5,label="pure LS (2.1× bound)")
ax.scatter([0.026],[0.0707],color=CB["orange"],s=70,marker="^",zorder=5,label="SASEN (biased, 0.85×)")
ax.axvline(0.026,ls=":",color=CB["gray"],lw=1); ax.text(0.03,0.20,"far bucket\nsinθ≈0.026",fontsize=7,color=CB["gray"])
ax.set_xlabel("Independent-energy ratio  sinθ"); ax.set_ylabel("ε_R standard deviation")
ax.legend(fontsize=8,frameon=False); ax.grid(ls=":",alpha=0.5); ax.set_ylim(0,0.25)
fig.tight_layout(); fig.savefig(f"{OUT}/fig_crlb_validation.png",bbox_inches="tight"); plt.close()

print("生成完成:", os.listdir(OUT))
