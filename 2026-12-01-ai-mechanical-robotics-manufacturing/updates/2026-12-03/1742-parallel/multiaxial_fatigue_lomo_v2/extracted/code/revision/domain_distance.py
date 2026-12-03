# -*- coding: utf-8 -*-
"""Property-space isolation of each of the 41 domains from the domains that are TRAINING data when it is held
out (fix 2026-11-04, found by the blind E4/E6 recomputation).

LOMO holds out by material NAME, so the strain- and stress-controlled 7075 domains leave together: neither is
ever the other's neighbour, nor part of its reference set. The v4 script 11_loso_ood.py and v5 post_conformal.py
compared each domain with all 40 other domains, which gave both 7075 domains d = 0.012 (each other). The paper
defines the distance as "to the nearest training alloy" (Fig. 6 caption), so the sibling is excluded here.

Columns (properties E, TS, SY, NU, z-scored across the 41 domains as in 11_loso_ood.py):
  nn_euclidean          Euclidean distance to the nearest domain of a DIFFERENT material       (primary)
  mahalanobis           Mahalanobis distance to the centroid of the different-material domains,
                        their own covariance (the paper's second measure, = 11_loso_ood.py otherwise)
  nn_mahalanobis        Mahalanobis (covariance of all 41 domains) to the nearest different-material domain
  nn_euclidean_v4, mahalanobis_v4   the old definitions (all 40 other domains), kept to show the change
"""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

PROPS = ["E", "TS", "SY", "NU"]


def domain_distances(tab):
    prop = tab.groupby("group")[PROPS].first().sort_index()
    mat = tab.groupby("group").material.first().str.strip().reindex(prop.index).values
    raw = prop.values.astype(float)
    P = StandardScaler().fit_transform(raw)
    Ci = np.linalg.pinv(np.cov(P, rowvar=False))
    rows = []
    for i, g in enumerate(prop.index):
        oth = np.arange(len(P)) != i
        trn = mat != mat[i]

        def maha_centroid(sel):
            ref = P[sel]
            d = P[i] - ref.mean(axis=0)
            return float(np.sqrt(max(d @ np.linalg.pinv(np.cov(ref, rowvar=False)) @ d, 0.0)))

        diff = P[trn] - P[i]
        rows.append(dict(group=g, material=mat[i],
                         nn_euclidean=float(np.min(np.linalg.norm(diff, axis=1))),
                         mahalanobis=maha_centroid(trn),
                         nn_mahalanobis=float(np.sqrt(np.min(np.einsum("ij,jk,ik->i", diff, Ci, diff)))),
                         nn_euclidean_v4=float(np.min(np.linalg.norm(P[oth] - P[i], axis=1))),
                         mahalanobis_v4=maha_centroid(oth)))
    out = pd.DataFrame(rows)
    assert len(out) == 41 and out.material.nunique() == 40
    return out
