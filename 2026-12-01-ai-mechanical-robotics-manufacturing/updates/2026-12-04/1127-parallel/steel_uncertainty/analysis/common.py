"""Shared helpers for the analysis scripts (NumPy/pandas only; no GPU, no Ultralytics).

The AP routine below is a line-by-line re-implementation of
``ultralytics.utils.metrics.compute_ap`` / ``ap_per_class`` (version 8.4.86) restricted to
IoU 0.5, extended with per-image weights so that a test-set bootstrap replicate can be
evaluated without re-running the detector.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"
RESULTS = DATA / "results"
PERIMAGE = DATA / "perimage"
RUNS = DATA / "runs"
OUT = REPO / "outputs"
DERIVED = OUT / "derived"
TABLES = OUT / "tables"
FIGURES = OUT / "figures"
for _d in (DERIVED, TABLES, FIGURES):
    _d.mkdir(parents=True, exist_ok=True)

SEEDS = (42, 43, 44)                 # seeds of the remedy runs, the batch-8 control and the first submission
SEEDS5 = (42, 43, 44, 45, 46)        # seeds of the benchmark after the revision
MODELS = ("YOLOv8s", "YOLO11s", "YOLO12s", "RT-DETR-L")
DATASETS = {"NEU": "NEU-DET", "GC10": "GC10-DET"}
REMEDIES = {
    "R1_rfs": "Repeat-factor sampling",
    "R2_paste": "Minority copy-paste",
    "R3_rfs_paste": "Sampling + copy-paste",
    "R4_clspw": "Class-weighted loss",
}
B = 1000          # bootstrap replicates per block
BOOT_SEED = 0     # seed of the replicate weights (identical to the server-side run)
B_BLOCKS = 10     # the revision uses 10 blocks of B replicates (seeds BOOT_SEED .. BOOT_SEED + 9); block 0 is the original set
CLASS_NAMES = json.loads((PERIMAGE / "class_names.json").read_text(encoding="utf-8"))


def pretty(cls: str) -> str:
    return cls.replace("_", " ")


# --------------------------------------------------------------------------- AP
def compute_ap(recall: np.ndarray, precision: np.ndarray) -> float:
    """101-point interpolated AP, identical to ultralytics.utils.metrics.compute_ap (v8.4.86).

    Note the sentinels of this framework version: the precision-recall curve is cut to zero at
    the last recall that was actually reached instead of being extended linearly to recall 1.
    """
    mrec = np.concatenate(([0.0], recall, [recall[-1] if len(recall) else 1.0], [1.0]))
    mpre = np.concatenate(([1.0], precision, [0.0], [0.0]))
    mpre = np.flip(np.maximum.accumulate(np.flip(mpre)))
    x = np.linspace(0, 1, 101)
    return float(np.trapezoid(np.interp(x, mrec, mpre), x))


def load_run(tag: str) -> dict:
    """Load the per-image evaluation record of one run.

    Returns arrays sorted by descending confidence, with image indices that refer to the
    alphabetically sorted list of test images (the order used for the bootstrap weights).
    """
    pred = pd.read_csv(PERIMAGE / f"{tag}__pred.csv")
    gt = pd.read_csv(PERIMAGE / f"{tag}__gt.csv")
    order = sorted(set(gt.image) | set(pred.image))
    idx = {n: i for i, n in enumerate(order)}
    pi = pred.image.map(idx).to_numpy()
    o = np.argsort(pi, kind="stable")            # image order, original within-image order
    conf, cls, tp, img = pred.conf.to_numpy()[o], pred.pred_cls.to_numpy()[o], pred.tp_iou50.to_numpy(float)[o], pi[o]
    gi = gt.image.map(idx).to_numpy()
    g = np.argsort(gi, kind="stable")
    o = np.argsort(-conf)                        # same call as the framework / server code
    return dict(tag=tag, order=order, conf=conf[o], cls=cls[o], tp=tp[o], img=img[o],
                gt_cls=gt.cls.to_numpy()[g], gt_img=gi[g])


def ap_per_class(run: dict, w: np.ndarray, nc: int) -> np.ndarray:
    """Per-class AP@0.5 with image weights ``w`` (all ones = the reported point estimate)."""
    wp = w[run["img"]]
    keep = wp > 0
    cls, tp, wp = run["cls"][keep], run["tp"][keep], wp[keep]
    n_l = np.bincount(run["gt_cls"], weights=w[run["gt_img"]], minlength=nc)
    ap = np.full(nc, np.nan)
    for c in range(nc):
        if n_l[c] == 0:
            continue
        m = cls == c
        if not m.any():
            ap[c] = 0.0
            continue
        tpc = np.cumsum(tp[m] * wp[m])
        fpc = np.cumsum((1 - tp[m]) * wp[m])
        ap[c] = compute_ap(tpc / (n_l[c] + 1e-16), tpc / (tpc + fpc))
    return ap


def boot_weights(n_img: int) -> np.ndarray:
    """B multinomial resamples of the test images (rows: replicates, columns: images)."""
    return np.random.default_rng(BOOT_SEED).multinomial(n_img, np.full(n_img, 1 / n_img), size=B).astype(float)


def bootstrap(run: dict, nc: int, W: np.ndarray) -> np.ndarray:
    return np.stack([ap_per_class(run, W[b], nc) for b in range(len(W))])


def boot_weights_blocks(n_img: int, blocks: int = B_BLOCKS) -> np.ndarray:
    """``blocks`` independent blocks of B multinomial resamples; the first block equals boot_weights(n_img)."""
    return np.concatenate([np.random.default_rng(BOOT_SEED + k).multinomial(n_img, np.full(n_img, 1 / n_img), size=B)
                           for k in range(blocks)]).astype(float)


def ap_weighted(run: dict, nc: int, W: np.ndarray, max_cells: int = 4_000_000) -> np.ndarray:
    """Per-class AP@0.5 for every row of the weight matrix ``W`` (rows: replicates, columns: test images).

    Gives the same numbers as calling ap_per_class() row by row (checked in 06_replicates.py) but accumulates the
    weighted true and false positives for many rows at once.  A prediction with weight zero repeats the preceding
    point of the precision-recall curve, which leaves the interpolated curve unchanged.
    """
    W = np.asarray(W, float)
    out = np.full((len(W), nc), np.nan)
    x = np.linspace(0, 1, 101)
    gt_cnt = np.zeros((nc, W.shape[1]))
    np.add.at(gt_cnt, (run["gt_cls"], run["gt_img"]), 1.0)
    for c in range(nc):
        n_l = W @ gt_cnt[c]
        m = run["cls"] == c
        if not m.any():
            out[n_l > 0, c] = 0.0
            continue
        tp, img = run["tp"][m], run["img"][m]
        step = max(1, max_cells // len(tp))
        for s in range(0, len(W), step):
            wp = W[s:s + step][:, img]
            tpc = np.cumsum(wp * tp, axis=1)
            tot = tpc + np.cumsum(wp * (1 - tp), axis=1)
            nl = n_l[s:s + step]
            with np.errstate(divide="ignore", invalid="ignore"):
                rec = tpc / (nl[:, None] + 1e-16)
                pre = np.where(tot > 0, tpc / tot, 1.0)
            r = len(wp)
            mrec = np.concatenate([np.zeros((r, 1)), rec, rec[:, -1:], np.ones((r, 1))], axis=1)
            mpre = np.concatenate([np.ones((r, 1)), pre, np.zeros((r, 2))], axis=1)
            mpre = np.maximum.accumulate(mpre[:, ::-1], axis=1)[:, ::-1]
            for i in range(r):
                if nl[i] == 0:
                    continue                                   # class absent from this resample: AP undefined
                out[s + i, c] = 0.0 if tot[i, -1] == 0 else np.trapezoid(np.interp(x, mrec[i], mpre[i]), x)
    return out


def ci(x: np.ndarray, axis: int = 0):
    return np.nanpercentile(x, [2.5, 97.5], axis=axis)


# ------------------------------------------------------------------- run lists
def bench_tag(ds: str, model: str, seed: int) -> str:
    return f"{ds}__{model}__s{seed}"


def remedy_tag(recipe: str, seed: int) -> str:
    return f"GC10__{recipe}_s{seed}"


def sweep_tags() -> list[str]:
    """Sensitivity-sweep runs for which a per-image record is available."""
    return sorted(p.name[: -len("__pred.csv")] for p in PERIMAGE.glob("GC10__S*__pred.csv"))
