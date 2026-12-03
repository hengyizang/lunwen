"""Datasets, train/test split, reference hardness and Nix-Gao fit.
Units: H in GPa, h_c in nm, loads in mN."""

import re

import numpy as np
import pandas as pd
from scipy.stats import linregress
from sklearn.model_selection import train_test_split


def clean_name(name):
    """Column name safe for all models, e.g. 'hc / hmax' -> 'hc_hmax'."""
    return re.sub(r"_+", "_", re.sub(r"[ \/\\*^()\-+\[\]<>,]", "_", str(name))).strip("_")


def clean_columns(df):
    df = df.copy()
    df.columns = [clean_name(c) for c in df.columns]
    return df


def eligible(df):
    """Records with finite H and h_c; all other records are left out of every score."""
    h = pd.to_numeric(df["H_GPa"], errors="coerce")
    hc = pd.to_numeric(df["hc_nm"], errors="coerce")
    return df.loc[np.isfinite(h) & np.isfinite(hc)].reset_index(drop=True)


def split(df, features, target, test_size, split_seed):
    """
    Fixed 90/10 split, the same for every run seed. Returns
        train, test          feature table in split order (conventional models)
        raw_train, raw_test  the same records as full rows in file order (PCNNs)
    """
    df = clean_columns(df)
    valid = df.dropna(subset=features + [target])
    train, test = train_test_split(valid, test_size=test_size, random_state=split_seed)
    raw_train = df.loc[df["N"].isin(train["N"])].reset_index(drop=True)
    raw_test = df.loc[df["N"].isin(test["N"])].reset_index(drop=True)
    return train.copy(), test.copy(), raw_train, raw_test


def reference_hardness(df):
    """High-load reference: mean H of the eligible records at the highest load (350 or 375 mN)."""
    df = eligible(df)
    load = df["Target_Load"].max()
    return float(df.loc[df["Target_Load"] == load, "H_GPa"].mean()), float(load)


# Deep-only Nix-Gao fit: 1/h_c <= 4.65 um^-1 (h_c >= 215 nm)
NIX_GAO_X_MAX = 4.65


def nix_gao(hc_nm, H_GPa):
    """OLS of H^2 [GPa^2] on 1/h_c [um^-1]: H^2 = H0^2 + H0^2 h*/h_c. Returns (H0, R^2)."""
    x = 1000.0 / np.asarray(hc_nm, dtype=float)
    y = np.asarray(H_GPa, dtype=float) ** 2
    fit = linregress(x, y)
    return (float(np.sqrt(fit.intercept)) if fit.intercept > 0 else np.nan), float(fit.rvalue ** 2)


def deep(df):
    """Deep indents of the Nix-Gao baseline."""
    return df.loc[1000.0 / df["hc_nm"] <= NIX_GAO_X_MAX]
