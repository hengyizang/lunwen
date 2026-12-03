"""Write LaTeX table bodies from out/rev_summary.json into ../tex/tables/*.tex"""
import json, os, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "out", "rev_summary.json")))
TD = "/home/claude/tex/tables"; os.makedirs(TD, exist_ok=True)
NAMES = {"lstm": "LSTM", "gru": "GRU", "cnn_lstm": "CNN-LSTM", "cnn_lstm_att": "CNN-LSTM-Att"}
f3 = lambda x: f"{x:.3f}"; f4 = lambda x: f"{x:.4f}"


def num(x):
    return f"{x:.2f}" if x < 1 else f"{x:.1f}"


def pv(p):
    return "$<$0.001" if p < 0.001 else f"{p:.3f}"


def W(name, s):
    open(os.path.join(TD, name), "w").write(s); print("wrote", name)


# --- Table: Setting E chronological, CIs and DM variants (deep models: five-seed ensemble, as used in the DM test)
rows = []
for r in S["main"]["exo_chrono"]["rows"]:
    if r["model"] == "Air+offset": continue
    m = r.get("ens", r)
    ci_m = "[" + f3(r["MAE_ci"][0]) + ", " + f3(r["MAE_ci"][1]) + "]"
    ci_r = "[" + f3(r["RMSE_ci"][0]) + ", " + f3(r["RMSE_ci"][1]) + "]"
    if "dm_hac" in r:
        dm = f"{r['dm_iid'][0]:.2f} & {r['dm_hac'][0]:.2f} ({r['dm_hac'][2]}) & {pv(r['dm_hac'][1])} & {pv(r['dm_bm'][1])}"
    else:
        dm = "\\multicolumn{4}{c}{reference}"
    rows.append(f"{r['model']}{'$^{*}$' if 'ens' in r else ''} & {f3(m['MAE'])} {ci_m} & {f3(m['RMSE'])} {ci_r} & {dm} \\\\")
W("tab_E_stats.tex", "\n".join(rows))

# --- Table: Setting A chronological (replaces the original Table 3)
rows = []
for r in S["main"]["ar_chrono"]["rows"]:
    if r["model"] == "Air+offset": continue
    sd = lambda k: f" $\\pm$ {f4(r[k + '_sd'])}" if k + "_sd" in r else ""
    m = r.get("ens", r)
    ci_m = f4(m["MAE"]) + " [" + f4(r["MAE_ci"][0]) + ", " + f4(r["MAE_ci"][1]) + "]"
    dm = f"{r['dm_hac'][0]:.2f} & {pv(r['dm_hac'][1])}" if "dm_hac" in r else "ref. & --"
    rows.append(f"{r['model']} & {f4(r['MAE'])}{sd('MAE')} & {ci_m} & {f4(r['RMSE'])}{sd('RMSE')} & {f4(r['R2'])} & {dm} \\\\")
W("tab_A.tex", "\n".join(rows))

# --- Table: data-matched comparison
rows = []
for st, lab in [("exo", "E"), ("ar", "A")]:
    rows.append(f"\\multicolumn{{5}}{{@{{}}l}}{{\\textit{{Setting {lab}}}}} \\\\")
    for r in S["fair"][st]:
        fmt = f3 if st == "exo" else f4
        a = fmt(r["train_only"]["MAE"]) + (f" $\\pm$ {fmt(r['train_only_sd']['MAE'])}" if "train_only_sd" in r else "")
        b = fmt(r["train_val"]["MAE"]) + (f" $\\pm$ {fmt(r['train_val_sd']['MAE'])}" if "train_val_sd" in r else "")
        d1 = f"{r['dm_tr_vs_LRtr'][0]:.2f} ({pv(r['dm_tr_vs_LRtr'][1])})" if r.get("dm_tr_vs_LRtr") else ("ref." if r["model"].startswith("LR") else "--")
        d2 = f"{r['dm_tv_vs_LRtv'][0]:.2f} ({pv(r['dm_tv_vs_LRtv'][1])})" if r.get("dm_tv_vs_LRtv") else ("ref." if r["model"].startswith("LR") else "--")
        rows.append(f"{r['model']} & {a} & {b} & {d1} & {d2} \\\\")
W("tab_fair.tex", "\n".join(rows))

# --- Table: rolling-origin CV
rows = []
lab = {"Persistence": "Persistence", "Air+offset": "Air + offset", "LR (10-step window)": "LR (window, refit)",
       "LR (10-step window, train only)": "LR (window, train only)", "RF (10-step window)": "RF (window, refit)"}
lab.update(NAMES)
for st, L in [("exo", "E"), ("ar", "A")]:
    c = S["cv"][st]
    rows.append(f"\\multicolumn{{7}}{{@{{}}l}}{{\\textit{{Setting {L}}} (Friedman $\\chi^2_{{{len(c['mae']) - 1}}}$ = {c['friedman'][0]:.2f}, p {('$<$ 0.001' if c['friedman'][1] < 0.001 else '= ' + pv(c['friedman'][1]))})}} \\\\")
    order = (["Persistence"] if st == "ar" else []) + ["Air+offset", "LR (10-step window)", "LR (10-step window, train only)", "RF (10-step window)"] + list(NAMES)
    fmt = f3 if st == "exo" else f4
    for m in order:
        v = c["mae"][m]
        best = [min(c["mae"][k][i] for k in c["mae"]) for i in range(4)]
        cells = [("\\textbf{" + fmt(x) + "}") if abs(x - best[i]) < 1e-12 else fmt(x) for i, x in enumerate(v)]
        rows.append(f"{lab[m]} & " + " & ".join(cells) + f" & {fmt(float(np.mean(v)))} & {c['mean_rank'][m]:.2f} \\\\")
W("tab_cv.tex", "\n".join(rows))

# --- Table: ablation
spec = {"LSTM": ("--", "LSTM", "last"), "GRU": ("--", "GRU", "last"), "CNN-LSTM": ("\\checkmark", "LSTM", "last"),
        "CNN-GRU": ("\\checkmark", "GRU", "last"), "LSTM-Att": ("--", "LSTM", "attention"), "GRU-Att": ("--", "GRU", "attention"),
        "CNN-LSTM-Att": ("\\checkmark", "LSTM", "attention"), "CNN-GRU-Att": ("\\checkmark", "GRU", "attention")}
E_ = {r["model"]: r for r in S["ablation"]["exo"]["rows"]}; A_ = {r["model"]: r for r in S["ablation"]["ar"]["rows"]}
rows = []
for m in ["LSTM", "GRU", "CNN-LSTM", "CNN-GRU", "LSTM-Att", "GRU-Att", "CNN-LSTM-Att", "CNN-GRU-Att"]:
    cv_, cell, pool = spec[m]
    de = "ref." if E_[m]["dm_vs_lstm"] is None else f"{E_[m]['dm_vs_lstm'][0]:.2f}"
    da = "ref." if A_[m]["dm_vs_lstm"] is None else f"{A_[m]['dm_vs_lstm'][0]:.2f}"
    rows.append(f"{m} & {cv_} & {cell} & {pool} & {f3(E_[m]['MAE'])} $\\pm$ {f3(E_[m]['MAE_sd'])} & {de} & {f4(A_[m]['MAE'])} $\\pm$ {f4(A_[m]['MAE_sd'])} & {da} \\\\")
rows.append("\\midrule")
rows.append("\\multicolumn{4}{@{}l}{\\textit{Main effect on MAE [K] (95\\% CI; p)}} & \\multicolumn{2}{c}{Setting E} & \\multicolumn{2}{c}{Setting A} \\\\")
for k, nm in [("Conv1D", "Adding the Conv1D front-end"), ("Attention", "Attention instead of last state"), ("GRU instead of LSTM", "GRU instead of LSTM")]:
    e, a = S["ablation"]["exo"]["effects"][k], S["ablation"]["ar"]["effects"][k]
    rows.append(f"\\multicolumn{{4}}{{@{{}}l}}{{{nm}}} & \\multicolumn{{2}}{{c}}{{{e['mean']:+.3f} $\\pm$ {e['ci']:.3f}; {pv(e['p'])}}} & \\multicolumn{{2}}{{c}}{{{a['mean']:+.4f} $\\pm$ {a['ci']:.4f}; {pv(a['p'])}}} \\\\")
W("tab_ablation.tex", "\n".join(rows))

# --- Table: purge gap
if "gap" in S and "ar" in S["gap"]:
    rows = []
    for st, L in [("exo", "E"), ("ar", "A")]:
        g = S["gap"][st]; fmt = f3 if st == "exo" else f4
        rows.append(f"\\multicolumn{{{len(g['gaps']) + 1}}}{{@{{}}l}}{{\\textit{{Setting {L}}}}} \\\\")
        rows.append("Training windows & " + " & ".join(f"{n[0]:,}" for n in g["n"]) + " \\\\")
        for m in (["Persistence"] if st == "ar" else []) + ["LR (10-step window)", "RF (10-step window)", "lstm", "cnn_lstm", "cnn_lstm_att"]:
            sd = g["sd"].get(m)
            cells = [fmt(x) + (f" $\\pm$ {fmt(sd[i])}" if sd else "") for i, x in enumerate(g["mae"][m])]
            rows.append(f"{lab.get(m, m)} & " + " & ".join(cells) + " \\\\")
    W("tab_gap.tex", "\n".join(rows))

# --- Table: cost
if "cost" in S and "cnn_gru_att" in S["cost"]:
    C = S["cost"]; rows = []
    AR = {r["model"]: r for r in S["ablation"]["ar"]["rows"]}
    mainA = {r["model"]: r for r in S["main"]["ar_chrono"]["rows"]}
    for k in ["lstm", "gru", "cnn_lstm", "cnn_lstm_att", "lstm_att", "gru_att", "cnn_gru", "cnn_gru_att",
              "LR (10-step window)", "RF (10-step window)", "MLP (last reading)"]:
        c = C[k]
        nm = {"lstm_att": "LSTM-Att", "gru_att": "GRU-Att", "cnn_gru": "CNN-GRU", "cnn_gru_att": "CNN-GRU-Att"}.get(k, NAMES.get(k, k))
        mae = AR[nm]["MAE"] if nm in AR else mainA[k]["MAE"]
        par = f"{c['params']:,}" + ("$^{\\dagger}$" if k.startswith("RF") else "")
        rows.append(f"{nm} & {par} & {c['weights_kb']:.1f} & {c['mem_train']:.1f} & {c['mem_inf1']:.3f} / {num(c['mem_infB'])} & "
                    f"{num(c['train_s'])} & {num(c['batch'][0] * 1e3)} & {c['lat1'][0]:.3f} ({c['lat1'][1]:.3f}) & {f4(mae)} \\\\")
        if k == "cnn_gru_att": rows.append("\\midrule")
    W("tab_cost.tex", "\n".join(rows))
