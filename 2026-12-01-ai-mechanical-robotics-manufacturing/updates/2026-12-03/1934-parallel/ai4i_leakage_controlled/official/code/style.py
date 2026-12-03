"""Common figure style: Palatino-type font (TeX Gyre Pagella) to match the MDPI article body,
no in-figure titles, bold panel labels (a), (b), ... in the upper-left corner."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

C = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#7a5cc4", "#5b5b57"]
GRAY = "#8a8a85"
plt.rcParams.update({
    "font.family": "TeX Gyre Pagella", "mathtext.fontset": "stix", "font.size": 9,
    "axes.titlesize": 9, "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 7.5,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": "#e6e6e3",
    "grid.linewidth": 0.6, "axes.edgecolor": "#6b6b66", "savefig.dpi": 300, "savefig.bbox": "tight"})


def panel(ax, letter, x=-0.12, y=1.04):
    ax.text(x, y, f"({letter})", transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom", ha="left")
