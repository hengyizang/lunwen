# -*- coding: utf-8 -*-
"""Build the authoritative material-group -> source mapping for the LOMO benchmark.

Reconciles: 40 nominal materials (authors' index) -> 41 property-defined
material-condition domains (7075 splits by control mode/source) -> 41 LOMO folds.

Outputs into analysis/:
  group_material_map.csv   one row per LOMO group (41): id, name, category,
                           control mode(s), temp, E/TS/SY/nu, n tests, lgNf range,
                           source publication (first-author + year), notes
  group_material_map.tex   booktabs LaTeX longtable for the manuscript appendix
"""
import os, re, unicodedata
import pandas as pd

HERE = r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2\analysis"
DS   = r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2\A Deep Learning Dataset for Metal Multiaxial Fatigue Life Prediction"

tab = pd.read_csv(open(os.path.join(HERE, "dataset_tab.csv"), encoding="utf-8"))
idx = pd.read_excel(os.path.join(DS, "Specific information of the materials.xlsx"))
idx["Category"] = idx["Category"].ffill()
idx = idx[idx["Material"].notna()].reset_index(drop=True)   # drop the totals row

def norm(s):
    s = str(s).lower()
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s)

# short citation from the messy Ref string: "First A. (YEAR)"
def short_ref(ref, which=None):
    r = str(ref)
    # a 7075-style "1. Ref1 2. Ref2" — pick the mode-matching part when asked
    parts = re.split(r"\s*\d\.\s+", r)
    parts = [p for p in parts if p.strip() and p.strip().lower() != "nan"]
    if which is not None and len(parts) >= 2:
        r = parts[0] if which == "stress" else parts[1]
    elif parts:
        r = parts[0]
    m = re.match(r"\s*([A-Za-z\u00C0-\u024F'.-]{2,}?)(?:,|\s+[A-Z]\b|\s*\()", r)
    first = m.group(1) if m else r.split(",")[0].strip()
    # strip a trailing lone initial captured as the surname (e.g. "Shang D")
    first = re.sub(r"\s+[A-Z]\.?$", "", first).strip()
    y = re.search(r"\((\d{4})", r)
    if y:
        year = y.group(1)
    else:
        y2 = re.search(r"\b(?:19|20)\d{2}\b", r)
        year = y2.group(0) if y2 else "n.d."
    first = unicodedata.normalize("NFKD", first).encode("ascii", "ignore").decode()
    return f"{first} et al. ({year})"

# index lookup by normalized material name (handle the known name variants)
ALIAS = {
    "1cr18ni9t":"1cr18ni9t", "s347":"s347", "x5crni":"x5crni1810",
    "aisi316l":"aisi316l", "304ss":"304stainlesssteel", "410":"stainlesssteel410alloy",
    "7075":"7075t651al", "2024":"2024t3al", "2198":"2198t8alli", "6061":"6061t6",
    "6082":"6082t6", "ly12cz":"ly12cz", "al5083":"al5083", "pa38":"pa38t6",
    "cp":"cpti", "tc4":"tc4", "pureti":"pureti", "bt9":"bt9",
    "az61a":"az61a", "az31b":"extrudedaz31b", "zk60":"extrudedzk60",
    "5chromeworkrollsteel":"5chromeworkrollsteel", "s45c":"s45c",
    "30crmnsia":"30crmnsia", "q235b":"q235b", "hrb335":"hrb335", "e235":"e235",
    "e355":"e355", "ca37s112p90":"sa333gr6", "sa333":"sa333gr6", "45mild":"45", "s460n":"s460n",
    "16mnr":"16mnr", "1045hr":"1045hr", "mild":"mildsteel", "sm45c":"sm45c",
    "sncm630":"sncm630", "cuzn37":"cuzn37", "gh4169":"gh4169at650c",
    "haynes188":"hayes188at760c", "inconel718":"inconel718",
}
idx["key"] = idx["Material"].map(norm)
idx_by = {k: r for k, r in zip(idx["key"], idx.to_dict("records"))}

# per-group aggregation
rows = []
for g in sorted(tab.group.unique()):
    sub = tab[tab.group == g]
    name = sub.material.iloc[0]
    modes = "+".join(sorted(sub.ctrl.unique()))
    k = ALIAS.get(norm(name), norm(name))
    rec = idx_by.get(k, {})
    # British spelling + consistent title case for the manuscript (the source
    # index uses US "Aluminum" and a lower-case "Magnesium alloy")
    cat = rec.get("Category", "?")
    cat = cat.replace("Aluminum", "Aluminium").replace("Magnesium alloy",
                                                       "Magnesium Alloy")
    ctrl_word = "stress" if modes == "stress" else ("strain" if modes == "strain" else modes)
    ref = short_ref(rec.get("Ref", ""), which=ctrl_word if name == "7075" else None)
    temp = int(sub.temp_C.iloc[0])
    rows.append(dict(
        group=g, material=name, category=cat, control=modes,
        temp_C=temp, n=len(sub),
        E=sub.E.iloc[0], TS=sub.TS.iloc[0], SY=sub.SY.iloc[0], nu=sub.NU.iloc[0],
        lgNf_min=round(sub.logNf.min(), 2), lgNf_max=round(sub.logNf.max(), 2),
        source=ref, idx_material=rec.get("Material", "NOT MATCHED"),
        idx_samples=rec.get("Samples", ""),
    ))
m = pd.DataFrame(rows).sort_values(["category", "material", "group"]).reset_index(drop=True)

# readable grade names for the manuscript table (pipeline keys stay as-is)
DISPLAY = {
    "1Cr18Ni9T": "1Cr18Ni9T", "S347": "S347", "X5CrNi": "X5CrNi18-10", "AISI 316L": "AISI 316L",
    "304SS": "304", "410": "410", "7075": "7075-T651", "2024": "2024-T3", "2198": "2198-T8",
    "6061": "6061-T6", "6082": "6082-T6", "LY12CZ": "LY12CZ", "Al5083": "Al 5083", "PA38": "PA38-T6",
    "CP": "CP-Ti", "TC4": "TC4", "pureTi": "Pure Ti", "BT9": "BT9", "AZ61A": "AZ61A", "AZ31B": "AZ31B",
    "ZK60": "ZK60", "5% chrome work roll steel": "5\\%Cr work-roll steel", "S45C": "S45C",
    "30CrMnSiA": "30CrMnSiA", "q235b": "Q235B", "HRB335": "HRB335", "E235": "E235", "E355": "E355",
    "SA333": "SA 333 Gr.6", "CA37S112p90": "SA 333 Gr.6", "45mild": "45\\# steel", "S460N": "S460N",
    "16MnR": "16MnR", "1045HR": "1045 HR", "mild": "Mild steel", "SM45C": "SM45C", "SNCM630": "SNCM630",
    "CuZn37": "CuZn37", "GH4169": "GH4169", "Haynes188": "Haynes 188", "inconel718": "Inconel 718",
}
m["display"] = m.material.map(lambda s: DISPLAY.get(s, s))

# note the 7075 split
m["note"] = ""
m.loc[m.material == "7075", "note"] = "7075 T651-Al split by control mode/source (one grade, two domains)"
m.loc[m.material.isin(["GH4169", "Haynes188"]), "note"] = "elevated-temperature test (single-domain shift confound)"

with open(os.path.join(HERE, "group_material_map.csv"), "w", encoding="utf-8", newline="") as fh:
    m.to_csv(fh, index=False)

# unmatched check
unm = m[m.idx_material == "NOT MATCHED"]
print("groups:", len(m), "| distinct material names:", m.material.nunique(),
      "| tests:", m.n.sum())
print("UNMATCHED to index:", unm.material.tolist() if len(unm) else "none")
print("\n7075 domains:")
print(m[m.material == "7075"][["group","material","control","n","E","TS","SY","source"]].to_string(index=False))

# ---- LaTeX longtable ----
def esc(s):
    s = str(s)
    for a, b in [("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#")]:
        s = s.replace(a, b)
    return s

lines = [
r"% Auto-generated by build_group_map.py — 41 LOMO material-condition domains.",
r"\begin{longtable}{@{}r>{\raggedright\arraybackslash}p{0.20\linewidth}"
r">{\raggedright\arraybackslash}p{0.19\linewidth}crr"
r">{\raggedright\arraybackslash}p{0.20\linewidth}@{}}",
r"\caption{The 41 LOMO material-condition domains.}"
r"\label{tab:groupmap}\\",
r"\toprule",
r"ID & Material (grade) & Category & Ctrl & $n$ & $T$\,[$^\circ$C] & Source \\",
r"\midrule",
r"\endfirsthead",
r"\multicolumn{7}{@{}l}{\emph{Table~\ref{tab:groupmap} continued}}\\",
r"\toprule",
r"ID & Material (grade) & Category & Ctrl & $n$ & $T$\,[$^\circ$C] & Source \\",
r"\midrule",
r"\endhead",
r"\midrule \multicolumn{7}{r@{}}{\emph{continued on next page}}\\ \endfoot",
r"\bottomrule",
r"\endlastfoot",
]
cmap = {"strain": r"$\varepsilon$", "stress": r"$\sigma$",
        "strain+stress": r"$\varepsilon\!+\!\sigma$"}
for _, r in m.iterrows():
    lines.append(
        f"{r.group} & {r.display} & {esc(r.category)} & {cmap.get(r.control, r.control)} "
        f"& {r.n} & {r.temp_C} & {esc(r.source)} \\\\")
lines.append(r"\end{longtable}")
with open(os.path.join(HERE, "group_material_map.tex"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines) + "\n")
print("\nwrote group_material_map.csv + group_material_map.tex")
cats = m.groupby("category").apply(lambda d: pd.Series({"domains": len(d), "tests": int(d.n.sum())}))
print("category totals:\n", cats.to_string())
print("check: sum domains =", int(cats.domains.sum()), "| sum tests =", int(cats.tests.sum()))
