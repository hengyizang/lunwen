"""
Physics-constrained neural network (PCNN).

    s = tanh(g(inputs)),  q = s q_max (s >= 0) or s |q_min| (s < 0)
    H_ref = H_app / sqrt(1 + q)

PCNN-DI: 8 dimensionless descriptors as inputs. PCNN-FI: the 21 features.
Loss: SmoothL1(H_ref) + lambda_q SmoothL1(q, q_target) + lambda_load * mean
variance of H_ref within each material (original rows), q_target = (H_app/H_ref)^2 - 1.
AdamW, full batch, fixed number of epochs, last epoch kept.
"""

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F

from .augmentation import augment_rows
from .data import clean_columns

# Measured columns (cleaned names) used for the descriptors
MEASURED = sorted(["H_GPa", "Er_GPa", "hc_nm", "h_max", "Fit_hf_nm", "Fit_m", "Fit_n_load",
                   "Plasticity_Index", "hc_hmax", "Fit_hf_hmax", "Pmax_mN_Stiffness_mN_nm_2"])

# H_app_GPa (column 0) is used only for the reconstruction; t must be column 1
DESCRIPTORS = ["H_app_GPa", "t", "z_Wp_over_Wtot", "z_hc_over_hmax", "z_hf_over_hmax",
               "log_z_JO", "log_Er_ref", "z_m_unload", "z_n_load"]
DI_INPUTS = DESCRIPTORS[1:]

# Ablation: each variant changes one item of PCNN-DI
ABLATION = {
    "Direct NN": {"direct": True, "lambda_q": 0.0, "lambda_load": 0.0},
    "No q-target loss": {"lambda_q": 0.0},
    "No load-independence loss": {"lambda_load": 0.0},
    "No m, n": {"drop": ["z_m_unload", "z_n_load"]},
    "No area-free descriptors": {"drop": ["log_z_JO", "z_hc_over_hmax", "z_hf_over_hmax", "z_Wp_over_Wtot"]},
    "No log(Er/Er,ref)": {"drop": ["log_Er_ref"]},
    "No depth coordinate t": {"drop": ["t"]},
}


def descriptors(df, h_s, er_ref, raw_columns=()):
    """
    Descriptor frame of the valid rows (index kept):
        t = h_s / (h_c + h_s); W_p/W_tot; h_c/h_max; h_f/h_max;
        log z_JO = log(E_r,ref P/S^2 1e-6)  (1 GPa nm^2 = 1e-6 mN);
        log(E_r/E_r,ref); m; n
    h_s and E_r,ref are the medians of the training h_c and E_r.
    raw_columns (PCNN-FI) are appended as raw__<column>.
    """
    d = clean_columns(df)
    c = {k: d[k].astype(float).to_numpy() for k in MEASURED}
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.clip(h_s / (c["hc_nm"] + h_s), 0.0, 1.0)
        log_er = np.log(np.clip(c["Er_GPa"] / er_ref, 1e-12, None))
    X = pd.DataFrame({
        "H_app_GPa": c["H_GPa"], "t": t, "z_Wp_over_Wtot": c["Plasticity_Index"],
        "z_hc_over_hmax": c["hc_hmax"], "z_hf_over_hmax": c["Fit_hf_hmax"],
        "log_z_JO": np.log(np.clip(er_ref * c["Pmax_mN_Stiffness_mN_nm_2"] * 1e-6, 1e-12, None)),
        "log_Er_ref": log_er, "z_m_unload": c["Fit_m"], "z_n_load": c["Fit_n_load"],
    }, index=d.index).replace([np.inf, -np.inf], np.nan)
    for col in raw_columns:
        X[f"raw__{col}"] = pd.to_numeric(d[col], errors="coerce")
    return X.loc[X.notna().all(axis=1) & (X["H_app_GPa"] > 0)]


def _mlp(n_in):
    return nn.Sequential(nn.Linear(n_in, 16), nn.SiLU(), nn.Linear(16, 8), nn.SiLU(),
                         nn.Linear(8, 4), nn.SiLU(), nn.Linear(4, 1))


class Net(nn.Module):
    """Bounded correction (direct=False) or direct hardness regressor (direct=True)."""

    def __init__(self, inputs, columns, q_min, q_max, direct):
        super().__init__()
        self.direct = direct
        self.idx = [columns.index(c) for c in inputs]
        self.t_pos = inputs.index("t") if "t" in inputs else None
        self.g_net = _mlp(len(inputs))
        self.register_buffer("input_mean", torch.zeros(len(inputs)))
        self.register_buffer("input_std", torch.ones(len(inputs)))
        if not direct:
            self.register_buffer("q_min", torch.tensor(float(q_min)))
            self.register_buffer("q_max", torch.tensor(float(q_max)))

    def forward(self, x):
        g = x[:, self.idx]
        if self.direct:
            return self.g_net((g - self.input_mean) / self.input_std), None
        if self.t_pos is not None:
            g = g.clone()
            g[:, self.t_pos] = torch.clamp(g[:, self.t_pos], 0.0, 1.0)
        s = torch.tanh(self.g_net((g - self.input_mean) / self.input_std))
        q = s * torch.where(s >= 0.0, self.q_max, torch.abs(self.q_min))
        return torch.clamp(x[:, 0:1], min=1e-8) * torch.rsqrt(1.0 + q + 1e-12), q


def _q(X, y):
    return ((np.asarray(X, dtype=float)[:, 0:1] / np.maximum(np.asarray(y, dtype=float).reshape(-1, 1), 1e-9)) ** 2
            - 1.0).astype(np.float32)


def _load_loss(pred, labels):
    loss, count = pred.new_tensor(0.0), 0
    for lab in torch.unique(labels):
        mask = labels == lab
        if int(lab.item()) >= 0 and int(mask.sum()) > 1:
            loss, count = loss + pred[mask].var(unbiased=False), count + 1
    return loss / count if count else pred.new_tensor(0.0)


class PCNN:
    def __init__(self, raw_train, target, recipe, seed, epochs, lr, weight_decay, huber_delta,
                 lambda_q, lambda_load, q_bound_percentile, raw_columns=(), drop=(), direct=False, device="cpu"):
        torch.manual_seed(seed)
        np.random.seed(seed)
        if device.startswith("cuda"):
            torch.cuda.manual_seed_all(seed)
        d = clean_columns(raw_train)
        self.h_s = float(np.median(d["hc_nm"][d["hc_nm"] > 0]))
        self.er_ref = float(np.median(d["Er_GPa"][d["Er_GPa"] > 0]))
        self.raw_columns = list(raw_columns)
        self.required = sorted(set(MEASURED) | set(self.raw_columns))

        X0 = descriptors(d, self.h_s, self.er_ref, self.raw_columns)
        X0 = X0.loc[d.loc[X0.index, target].notna()]
        y0 = d.loc[X0.index, target].astype(float)
        fit = d.loc[X0.index]
        self.columns = list(X0.columns)
        self.train_frame = X0  # original training rows (SHAP background)
        if direct:
            self.inputs = list(DESCRIPTORS)
        elif self.raw_columns:
            self.inputs = [f"raw__{c}" for c in self.raw_columns]
        else:
            self.inputs = [c for c in DI_INPUTS if c not in drop]

        # Augment the measured columns, then rebuild the descriptors of every row
        X_tab, y, types, parent, _ = augment_rows(
            fit[self.required].to_numpy(dtype=float), y0.to_numpy(), self.required, seed,
            fit["Class"].astype(str), fit["Target_Load"], **recipe)
        table = pd.DataFrame(X_tab, columns=self.required)
        X = descriptors(table, self.h_s, self.er_ref, self.raw_columns).reindex(range(len(table)))
        X, y = X[self.columns].to_numpy(dtype=np.float32), y.astype(np.float32)
        _, lab0 = np.unique(fit["Class"].astype(str).to_numpy(), return_inverse=True)
        labels = np.where(types == "original", lab0[parent], -1)  # load loss on original rows only

        # q bounds from percentiles of the original training q
        q0 = _q(X0.to_numpy(dtype=np.float32), y0.to_numpy(dtype=np.float32))
        q0 = q0[np.isfinite(q0)]
        self.q_max = float(max(5.0 * np.percentile(q0, q_bound_percentile), 20.0))
        q_lo = float(np.percentile(q0, 100.0 - q_bound_percentile))
        self.q_min = float(np.clip(min(5.0 * q_lo, -0.5) if q_lo < 0 else -0.5, -0.95, -0.05))

        # Synthetic rows with invalid values or q outside the bounds are dropped;
        # original rows are kept with q clipped to the bounds
        q = _q(X, y).ravel()
        ok = (np.isfinite(X).all(axis=1) & np.isfinite(y.ravel()) & (X[:, 0] > 0) & (y.ravel() > 0)
              & (q >= self.q_min) & (q <= self.q_max))
        keep = (types == "original") | ok
        X, y, labels, types = X[keep], y[keep], labels[keep], types[keep]
        q_target = np.zeros_like(y) if direct else np.clip(q[keep], self.q_min, self.q_max).reshape(-1, 1)

        # Input scaler from the original rows
        X_in = X[:, [self.columns.index(c) for c in self.inputs]]
        if "t" in self.inputs and not direct:
            X_in[:, self.inputs.index("t")] = np.clip(X_in[:, self.inputs.index("t")], 0.0, 1.0)
        mean, std = X_in[types == "original"].mean(axis=0), X_in[types == "original"].std(axis=0)
        std = np.where(std > 1e-12, std, 1.0)

        net = Net(self.inputs, self.columns, self.q_min, self.q_max, direct)
        net.input_mean, net.input_std = torch.tensor(mean, dtype=torch.float32), torch.tensor(std, dtype=torch.float32)
        net = net.to(device)
        opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=weight_decay)
        to_t = lambda a, dt=torch.float32: torch.tensor(a, dtype=dt, device=device)
        X_t, y_t, q_t, lab_t = to_t(X), to_t(y), to_t(q_target), to_t(labels, torch.long)

        for _ in range(epochs):
            net.train()
            opt.zero_grad(set_to_none=True)
            pred, q_pred = net(X_t)
            loss = F.smooth_l1_loss(pred, y_t, beta=huber_delta)
            if not direct and lambda_q != 0.0:
                loss = loss + lambda_q * F.smooth_l1_loss(q_pred, q_t, beta=huber_delta)
            if not direct and lambda_load != 0.0:
                loss = loss + lambda_load * _load_loss(pred, lab_t)
            loss.backward()
            opt.step()

        # Predictions on the CPU, from the final weights
        self.net = Net(self.inputs, self.columns, self.q_min, self.q_max, direct)
        self.net.load_state_dict({k: v.detach().cpu() for k, v in net.state_dict().items()})
        self.net.eval()

    def frame(self, df):
        """Descriptor frame (all columns) of the valid rows of df."""
        return descriptors(df.reset_index(drop=True), self.h_s, self.er_ref, self.raw_columns)[self.columns]

    def outputs(self, X):
        """(H_ref, q) for a descriptor array with self.columns."""
        with torch.no_grad():
            h, q = self.net(torch.tensor(np.asarray(X, dtype=np.float32)))
        return h.numpy().ravel(), (None if q is None else q.numpy().ravel())

    def predict(self, df):
        X = self.frame(df)
        out = np.full(len(df), np.nan)
        out[X.index.to_numpy()] = self.outputs(X.to_numpy(dtype=np.float32))[0]
        return out
