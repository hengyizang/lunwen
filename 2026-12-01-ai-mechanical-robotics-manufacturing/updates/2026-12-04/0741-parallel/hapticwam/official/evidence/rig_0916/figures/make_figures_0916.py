#!/usr/bin/env python3
"""Paper figures for the 2026-09-16 closed-loop rig results (PHANTOM / HapticWAM).

Inputs
------
* ``per_take_final.csv`` next to this script's parent directory -- one row per take,
  160 takes = 4 arms x 2 tasks (waffles, Carton) x cells 1-20.  The ``cell`` column
  holds the seed (100 + cell index).
* ``per_take_egg.csv``, same columns, 4 arms x cells 1-10.  Rows whose ``verdict`` is
  ``unlabeled`` are aborted takes and are skipped.  Every egg count below is computed
  from this file, not transcribed -- an earlier revision of this script carried
  hand-counted egg numbers and three of them were wrong.

Outputs (PNG at 400 dpi and PDF, single-column width 3.5 in)
------------------------------------------------------------
* ``fig_rig_outcomes.{png,pdf}``  -- placed / grasp / haptic success per arm, per task.
* ``fig_rig_pinch.{png,pdf}``     -- pad pinch peak on placements per arm, per task,
                                     with the 24.8 N crush line and the egg cracks.

Palette is Okabe-Ito (colourblind-safe); every series is also separated by hatch or
marker shape so the figures survive greyscale printing.
"""

from __future__ import annotations

import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = pathlib.Path(__file__).resolve().parent
CSV = HERE.parent / "per_take_final.csv"
EGG_CSV = HERE.parent / "per_take_egg.csv"
OUT = HERE

# ---------------------------------------------------------------- style
plt.rcParams.update({
    "font.size": 8,
    "axes.labelsize": 8,
    "axes.titlesize": 9,
    "xtick.labelsize": 8,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

OKABE = {
    "blue": "#0072B2",
    "orange": "#E69F00",
    "green": "#009E73",
    "vermillion": "#D55E00",
    "purple": "#CC79A7",
    "sky": "#56B4E9",
    "grey": "#666666",
}

ARMS = ["v6_simft2k", "stu_simft_001000", "pi05", "dp"]
ARM_LABEL = {
    "v6_simft2k": "Teacher",
    "stu_simft_001000": "Student\n(pad-free)",
    "pi05": r"$\pi_{0.5}$",
    "dp": "Diffusion\nPolicy",
}
ARM_COLOR = {
    "v6_simft2k": OKABE["blue"],
    "stu_simft_001000": OKABE["vermillion"],
    "pi05": OKABE["green"],
    "dp": OKABE["purple"],
}
# Pooled mean + 3 sd of the pinch peak over the 73 sensor placements of the waffles/Carton
# set: mean 13.65 N, sample sd 3.72 N -> 24.81 N.  Corrected 2026-09-16; documents before
# that date printed 21.3 N, the 09-15 waffles-only band, which the scorer never applied.
# The CSV's over_grasp flags match 24.8 N (4 takes); 21.3 N would flag 6.
CRUSH_N = 24.8

# ---------------------------------------------------------------- egg definitions
EGG_N = 10
# "Level A" -- the classes that count as a grasp success.  Grasp success means the
# gripper CLOSED WITH CONTACT ON THE OBJECT; it does not mean the object was held,
# which is why contact_no_hold is in this set.  Verified against per_take_final.csv:
# this set reproduces the grasp_success column exactly on all eight (task, arm) groups.
LEVEL_A = {
    "contact_no_hold", "held_dropped", "held_at_cut", "placed_clean", "placed_crushed",
}
UNDER = {"contact_no_hold", "held_dropped"}


# ---------------------------------------------------------------- data
def load() -> pd.DataFrame:
    d = pd.read_csv(CSV)
    d["task"] = d.episode.str.extract(r"ep_(?:student|teacher)_(waffles|Carton)_")
    d["cell_idx"] = d.cell - 100
    d["placement"] = d["class"].isin(["placed_clean", "placed_crushed"])
    return d


def load_egg() -> pd.DataFrame:
    e = pd.read_csv(EGG_CSV)
    e = e[e.verdict != "unlabeled"].copy()  # aborted takes
    e["cell_idx"] = e.cell - 100
    e["placement"] = e["class"].str.startswith("placed")
    e["cracked"] = e.verdict == "crushed"
    return e


def counts(d: pd.DataFrame, task: str, arm: str) -> tuple[int, int, int]:
    """(operator placed, sensor grasp success, haptic/proper success) out of 20."""
    s = d[(d.task == task) & (d.arm == arm)]
    return (
        int(s.operator_placed.sum()),
        int(s.grasp_success.sum()),
        int(s.haptic_success.sum()),
    )


def egg_counts(e: pd.DataFrame, arm: str) -> tuple[int, int, int]:
    """(operator placed, grasp success, proper success) out of 10, computed.

    On egg the CRACK is the crush truth -- the egg has no fixed cracking pinch -- so
    proper success is a sensor placement with an intact shell.  The file's own
    ``haptic_success`` column does not subtract the cracks (it reads 4 for Diffusion
    Policy), so it must not be used directly for the egg.
    """
    s = e[e.arm == arm]
    return (
        int(s.operator_placed.sum()),
        int(s["class"].isin(LEVEL_A).sum()),
        int((s.placement & ~s.cracked).sum()),
    )


# ---------------------------------------------------------------- figure 1
def fig_outcomes(d: pd.DataFrame, e: pd.DataFrame) -> None:
    metrics = [
        ("Placed (operator)", OKABE["blue"], ""),
        ("Grasp success", OKABE["orange"], "///"),
        ("Haptic success", OKABE["green"], "..."),
    ]
    panels = [
        ("waffles", 20, [counts(d, "waffles", a) for a in ARMS]),
        ("Carton", 20, [counts(d, "Carton", a) for a in ARMS]),
        ("egg", EGG_N, [egg_counts(e, a) for a in ARMS]),
    ]

    fig, axes = plt.subplots(3, 1, figsize=(3.5, 4.6), sharex=True)
    x = np.arange(len(ARMS))
    w = 0.26

    for ax, (task, n_cells, rows) in zip(axes, panels):
        vals = np.array(rows, dtype=float)
        for j, (label, color, hatch) in enumerate(metrics):
            pct = 100.0 * vals[:, j] / n_cells
            bars = ax.bar(
                x + (j - 1) * w, pct, w, color=color, edgecolor="white",
                linewidth=0.5, hatch=hatch, label=label, zorder=3,
            )
            for b, raw in zip(bars, vals[:, j]):
                ax.text(
                    b.get_x() + b.get_width() / 2, b.get_height() + 2.5,
                    f"{int(raw)}", ha="center", va="bottom", fontsize=6.2,
                    color="#222222", zorder=4,
                )
        ax.set_ylim(0, 108)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.set_ylabel("% of cells")
        ax.grid(axis="y", color="#DDDDDD", linewidth=0.5, zorder=0)
        ax.set_axisbelow(True)
        ax.set_title(
            f"{task}  ($n={n_cells}$ cells)", loc="left", fontsize=8,
            fontweight="bold", pad=3,
        )

    axes[-1].set_xticks(x)
    axes[-1].set_xticklabels([ARM_LABEL[a] for a in ARMS])
    handles = [
        Patch(facecolor=c, hatch=h, edgecolor="white", linewidth=0.5, label=lab)
        for lab, c, h in metrics
    ]
    fig.legend(
        handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.0),
        ncol=3, frameon=False, handlelength=1.4, columnspacing=1.0,
        handletextpad=0.45,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.945))
    save(fig, "fig_rig_outcomes")


# ---------------------------------------------------------------- figure 2
def fig_pinch(d: pd.DataFrame, e: pd.DataFrame) -> None:
    rng = np.random.default_rng(7)

    def rig_pinch(task: str, arm: str):
        """(placement pinches, over-grasp flag per placement, non-placement over-grasps).

        pi0.5's two Carton over-grasps (46.8 N and 29.0 N) are ``held_at_cut``
        takes, so they are outside the placement pinch column of Table III.  They
        are drawn here anyway -- hiding them would leave the panel's worst pinch
        reading off a figure whose subject is pinch -- but they are kept out of
        the box, which summarises placements only.
        """
        s = d[(d.task == task) & (d.arm == arm)]
        pl = s[s.placement]
        extra = s[(~s.placement) & (s.over_grasp > 0)]
        return (
            pl.pad_peak_pinch_n.to_numpy(dtype=float),
            pl.over_grasp.to_numpy(dtype=float) > 0,
            extra.pad_peak_pinch_n.to_numpy(dtype=float),
        )

    def egg_pinch(arm: str):
        """Egg placements, flagged by cracked shell rather than by a pinch threshold."""
        s = e[(e.arm == arm) & e.placement]
        return (
            s.pad_peak_pinch_n.to_numpy(dtype=float),
            s.cracked.to_numpy(dtype=bool),
            np.array([], dtype=float),
        )

    panels = [
        ("waffles", lambda a: rig_pinch("waffles", a)),
        ("Carton", lambda a: rig_pinch("Carton", a)),
        ("egg", egg_pinch),
    ]

    fig, axes = plt.subplots(3, 1, figsize=(3.5, 4.8), sharex=True)
    x = np.arange(len(ARMS))

    for ax, (task, getter) in zip(axes, panels):
        ax.axhline(
            CRUSH_N, color=OKABE["vermillion"], linewidth=0.9,
            linestyle=(0, (4, 2)), zorder=2,
        )
        for i, arm in enumerate(ARMS):
            v, flagged, extra = getter(arm)
            marker = "X" if task == "egg" else "s"
            if extra.size:
                ax.scatter(
                    np.full(extra.size, i) + rng.uniform(-0.1, 0.1, extra.size),
                    extra, s=24, marker=marker, color=OKABE["vermillion"],
                    zorder=5, linewidths=0.6,
                )
            if v.size == 0:
                if not extra.size:
                    ax.text(i, 17, "no\nplacement", ha="center", va="center",
                            fontsize=6.2, color=OKABE["grey"], style="italic")
                continue
            if v.size >= 4:
                bp = ax.boxplot(
                    [v], positions=[i], widths=0.46, showfliers=False,
                    patch_artist=True, zorder=2,
                )
                for box in bp["boxes"]:
                    box.set(facecolor=ARM_COLOR[arm], alpha=0.20, linewidth=0.6,
                            edgecolor=ARM_COLOR[arm])
                for key in ("whiskers", "caps", "medians"):
                    for line in bp[key]:
                        line.set(color=ARM_COLOR[arm], linewidth=0.8)
            jitter = rng.uniform(-0.13, 0.13, size=v.size)
            ok = ~flagged
            ax.scatter(
                i + jitter[ok], v[ok], s=11, facecolors="white",
                edgecolors=ARM_COLOR[arm], linewidths=0.8, zorder=4,
            )
            if flagged.any():
                ax.scatter(
                    i + jitter[flagged], v[flagged], s=24, marker=marker,
                    color=OKABE["vermillion"], zorder=5, linewidths=0.6,
                )
            ax.text(i, 1.5, f"n={v.size}", ha="center", va="bottom",
                    fontsize=6.2, color="#444444")

        ax.set_ylim(0, 50)
        ax.set_yticks([0, 10, 20, 30, 40, 50])
        ax.set_ylabel("pinch peak (N)")
        ax.grid(axis="y", color="#DDDDDD", linewidth=0.5, zorder=0)
        ax.set_axisbelow(True)
        title = task
        if task == "egg":
            title += "   (crack, not pinch, is the crush truth)"
        ax.set_title(title, loc="left", fontsize=8, fontweight="bold", pad=3)

    axes[-1].set_xlim(-0.6, len(ARMS) - 0.4)
    axes[-1].set_xticks(x)
    axes[-1].set_xticklabels([ARM_LABEL[a] for a in ARMS])

    handles = [
        Line2D([], [], marker="o", linestyle="none", markerfacecolor="white",
               markeredgecolor="#444444", markersize=3.6, label="placement"),
        Line2D([], [], marker="s", linestyle="none", color=OKABE["vermillion"],
               markersize=3.8, label="over-grasp"),
        Line2D([], [], marker="X", linestyle="none", color=OKABE["vermillion"],
               markersize=4.6, label="cracked egg"),
        Line2D([], [], linestyle=(0, (4, 2)), color=OKABE["vermillion"],
               linewidth=0.9, label=f"{CRUSH_N} N"),
    ]
    fig.legend(
        handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.0), ncol=4,
        frameon=False, handlelength=1.3, columnspacing=0.8, handletextpad=0.35,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    save(fig, "fig_rig_pinch")


# ---------------------------------------------------------------- io
def save(fig, stem: str) -> None:
    for ext in ("png", "pdf"):
        path = OUT / f"{stem}.{ext}"
        fig.savefig(path, dpi=400, bbox_inches="tight", pad_inches=0.02)
        print(f"wrote {path}")
    plt.close(fig)


def main() -> None:
    d = load()
    e = load_egg()
    for a in ARMS:
        pl, gr, pr = egg_counts(e, a)
        under = int(e[(e.arm == a)]["class"].isin(UNDER).sum())
        cracked = int(e[(e.arm == a)].cracked.sum())
        print(f"egg {a:18s} Pl {pl} Gr {gr} Pr {pr} Ov {cracked} Un {under}")
    fig_outcomes(d, e)
    fig_pinch(d, e)


if __name__ == "__main__":
    main()
