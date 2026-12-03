"""Figure 1 (revised): detailed architecture of the sequence models, with tensor shapes,
per-block parameter counts and training settings."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(ROOT, 'figs'), exist_ok=True)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({"font.family": "TeX Gyre Pagella", "mathtext.fontset": "stix", "font.size": 7.5})
fig = plt.figure(figsize=(7.2, 5.6))
ax = fig.add_axes([0, 0.36, 1, 0.64]); ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")

def box(x, y, w, h, title, body, fc, ec="#444", dashed=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.2", fc=fc, ec=ec, lw=0.9,
                                ls="--" if dashed else "-"))
    ax.text(x + w / 2, y + h - 2.2, title, ha="center", va="top", fontsize=7.6, weight="bold")
    ax.text(x + w / 2, y + h - 6.2, body, ha="center", va="top", fontsize=6.6, linespacing=1.35)

def arrow(x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=9, color="#333", lw=0.9))

ax.text(0.5, 58.5, "(a)", fontsize=9, weight="bold", va="top")
Y, H = 18, 34
box(1, Y, 16.5, H, "Input window",
    "$X\\in\\mathbb{R}^{T\\times F}$\n$T=10$ records\n\nSetting E: $F=7$\nair temp., speed,\ntorque, tool wear,\nType (one-hot, 3)\n\nSetting A: $F=8$\n+ lagged process\ntemperature", "#eeeeec")
box(21, Y, 17.5, H, "Causal Conv1D",
    "16 filters, kernel $K=3$\nleft zero-padding\nstride 1, ReLU\n\n$Z\\in\\mathbb{R}^{T\\times 16}$\n\nparameters:\n$3F\\cdot16+16$\n= 352 (E) / 400 (A)", "#cde2fb", dashed=True)
box(42, Y, 18, H, "Recurrent layer",
    "LSTM (gates $i,f,o$, cell $\\tilde c$)\nor GRU (gates $z,r$)\n32 hidden units, 1 layer\nforget-gate bias = 1\n\n$h_1,\\dots,h_T\\in\\mathbb{R}^{32}$\n\nLSTM: $4\\cdot32(d+33)$\nGRU: $3\\cdot32(d+33)$\n($d$ = input width)", "#cde2fb")
box(63.5, Y, 17.5, H, "Temporal pooling",
    "last state: $g=h_T$\n(0 parameters)\n\nor additive attention\n$e_t=v^\\top\\tanh(W_a h_t+b_a)$\n$\\alpha=\\mathrm{softmax}(e)$\n$g=\\Sigma_t\\,\\alpha_t h_t$\n\nattention dim 16\n544 parameters", "#fbe0d3", dashed=True)
box(84.5, Y, 14.5, H, "Output",
    "Dense 32 $\\to$ 1\n(33 parameters)\n\n$\\hat y_{t+h}$\nstandardised\nprocess temp.\n$\\to$ kelvin", "#eeeeec")
for x0, x1 in [(17.8, 20.7), (38.8, 41.7), (60.3, 63.2), (81.3, 84.2)]:
    arrow(x0, Y + H / 2, x1, Y + H / 2)
ax.text(29.7, 14.5, "dashed: optional stage", ha="center", fontsize=6.4, style="italic", color="#555")
ax.text(72.2, 14.5, "dashed: optional stage", ha="center", fontsize=6.4, style="italic", color="#555")
ax.text(50, 6.5, "Training: MSE on standardised target, Adam (lr $2\\times10^{-3}$, $\\beta_1=0.9$, $\\beta_2=0.999$), batch 64, "
        "gradient-norm clip 1.0, Glorot-uniform init.,\n"
        "max. 60 epochs, early stopping on validation MSE (patience 10, best weights restored), seeds 0–4; "
        "exact backpropagation through time in NumPy.",
        ha="center", va="center", fontsize=6.6, bbox=dict(boxstyle="round,pad=0.4", fc="#f7f7f5", ec="#999", lw=0.6))

# (b) variant table
ax2 = fig.add_axes([0.03, 0.0, 0.94, 0.35]); ax2.axis("off")
ax2.text(-0.02, 1.0, "(b)", fontsize=9, weight="bold", va="top", transform=ax2.transAxes)
rows = [("LSTM", "–", "LSTM", "last state", "5,153", "5,281", "main"),
        ("GRU", "–", "GRU", "last state", "3,873", "3,969", "main"),
        ("CNN-LSTM", "✓", "LSTM", "last state", "6,657", "6,705", "main"),
        ("CNN-LSTM-Att", "✓", "LSTM", "attention", "7,201", "7,249", "main"),
        ("LSTM-Att", "–", "LSTM", "attention", "5,697", "5,825", "ablation"),
        ("GRU-Att", "–", "GRU", "attention", "4,417", "4,513", "ablation"),
        ("CNN-GRU", "✓", "GRU", "last state", "5,089", "5,137", "ablation"),
        ("CNN-GRU-Att", "✓", "GRU", "attention", "5,633", "5,681", "ablation")]
cols = ["Model", "Conv1D", "Recurrent cell", "Pooling", "Parameters (E)", "Parameters (A)", "Role"]
tb = ax2.table(cellText=rows, colLabels=cols, loc="center", cellLoc="center", bbox=[0.02, 0.0, 0.96, 0.9])
tb.auto_set_font_size(False); tb.set_fontsize(6.8)
for (r, c), cell in tb.get_celld().items():
    cell.set_edgecolor("#bbb"); cell.set_linewidth(0.5)
    if r == 0:
        cell.set_facecolor("#e8e8e4"); cell.set_text_props(weight="bold")
    elif rows[r - 1][-1] == "ablation":
        cell.set_facecolor("#fbfaf6")
fig.savefig(os.path.join(ROOT, "figs", "fig1_arch.png"), dpi=300, bbox_inches="tight")
print("ok")
