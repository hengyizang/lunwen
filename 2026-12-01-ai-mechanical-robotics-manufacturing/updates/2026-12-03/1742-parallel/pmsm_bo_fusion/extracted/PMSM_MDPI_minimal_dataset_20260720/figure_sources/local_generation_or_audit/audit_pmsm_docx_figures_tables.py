from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

from docx import Document


EXPECTED_TABLES_EN = {
    "Table 1": [
        ["Item", "Setting"],
        ["Nominal PMSM", "R_s=1 ohm; L_d=L_q=5 mH; psi_f=0.1 Wb; pole pairs=4"],
        ["Window and channels", "T=300; dt=1e-4 s; [u_d,u_q,i_d,i_q,omega_e]"],
        ["Data volume", "Train 3000 (600 motors); validation 500 (100); each test bucket 500 (100)"],
        ["Parameter domains", "Train/val/ID +/-10%; mid +/-20%; far +/-30%; xtm +/-40%; ext +/-50%"],
        ["Operating profiles", "Speed step 25%; speed ramp 20%; load step 20%; load ramp 15%; voltage step 20%"],
        ["Fault severity", "80% in [0,0.5], 20% in [0.5,1.0]; 10% zero probability per channel"],
        ["Training", "Seeds 42/43/44; 120 epochs; batch 32; Adam; v15 lr 1e-3 cosine to 1e-4, lambda_phys=20 with 20-epoch warm-up; Attention-LSTM lr 5e-4"],
        ["Metric", "MAE_total=0.5(MAE_R+MAE_psi); report three-seed mean +/- standard deviation"],
    ],
    "Table 2": [
        ["Method", "ID +/-10%", "Mid +/-20%", "Far +/-30%", "Xtm +/-40%", "Ext +/-50%"],
        ["Physics LSTM (v15)", "0.0245", "0.0387", "0.0562", "0.0690", "0.0889"],
        ["Attention-LSTM", "0.0243", "0.0375", "0.0569", "0.0710", "0.0914"],
        ["Proposed deployable fusion", "0.0210", "0.0334", "0.0500", "0.0612", "0.0799"],
        ["SASEN adaptation [14]", "0.0211", "0.0305", "0.0470", "0.0614", "0.0804"],
    ],
    "Table 3": [
        ["Diagnostic quantity", "Measured result", "Interpretation"],
        ["Physics lever arm", "psi/R=5.44 (ID), 5.32 (mid), 5.12 (far)", "Flux is much more strongly excited"],
        ["Fault signal versus noise", "Current change/noise std about 75x", "R information exists in raw signals"],
        ["Independent R component", "sin(theta)=0.021/0.026/0.039 (ID/far/ext)", "Only 2-4% is independent of L columns"],
        ["Condition number", "Median 1.41e4/1.22e4/1.01e4; p90 >1e5", "The physical inverse is near singular"],
        ["Unbiased CRLB std", "0.099/0.083/0.069 (ID/far/ext)", "Information floor is of the same order as R error"],
        ["Gradient alignment, representative far run", "R: data 0.93 vs physics 0.38; psi: data 0.50 vs physics 0.66", "Optimization behavior, not an identifiability proof"],
    ],
    "Table 4": [
        ["Setting", "Estimator", "ID", "Mid", "Far", "Xtm", "Ext", "alpha_R/alpha_psi"],
        ["Ideal", "Fusion", "0.0210", "0.0334", "0.0500", "0.0612", "0.0799", "0.393/0.836"],
        ["Non-sat. bundle", "Fusion", "0.0227", "0.0349", "0.0524", "0.0628", "0.0795", "0.393/0.836"],
        ["Ideal", "v15 physics", "0.0245", "0.0387", "0.0562", "0.0690", "0.0889", "0.393/0.836"],
        ["Non-sat. bundle", "v15 physics", "0.0261", "0.0392", "0.0594", "0.0695", "0.0862", "0.393/0.836"],
        ["Ideal", "Attn-LSTM", "0.0243", "0.0375", "0.0569", "0.0710", "0.0914", "0.393/0.836"],
        ["Non-sat. bundle", "Attn-LSTM", "0.0269", "0.0394", "0.0571", "0.0724", "0.0917", "0.393/0.836"],
    ],
    "Table 5": [
        ["Condition", "Physical meaning", "Fusion far", "v15 far", "Mismatch indicator", "Interpretation"],
        ["Ideal", "Clean d-q model", "0.0500", "0.0562", "0.85-0.99 V/index baseline", "Reference"],
        ["Non-sat. bundle", "Noise, quantization, harmonics, cross-coupling, iron loss", "0.0524", "0.0594", "1.8-1.9 V; LS mean <=0.87%", "Robust"],
        ["Saturation only", "State-dependent inductance", "0.0613", "0.0809", "13.4 V / 24.6 index", "Boundary"],
        ["Full structural", "Saturation plus cross-coupling and iron loss", "0.0569", "0.0763", "12.9 V / about 25 index", "Saturation dominated"],
    ],
    "Table 6": [
        ["Condition", "Deployable fusion", "SASEN [14]", "Demag-PINN [15]"],
        ["Ideal", "0.0500", "0.0470", "0.0709"],
        ["Non-sat. bundle", "0.0524", "0.0473", "0.0714"],
        ["Saturation only", "0.0613", "0.0537", "0.0798"],
        ["Full structural", "0.0569", "0.0540", "0.0773"],
    ],
    "Table 7": [
        ["Bucket", "Deployable fusion", "SASEN", "Paired t-test p", "v15+SASEN upper bound"],
        ["ID", "0.02097+/-0.00068", "0.02112+/-0.00020", "0.7859", "0.01824+/-0.00034"],
        ["Mid", "0.03339+/-0.00103", "0.03045+/-0.00270", "0.2150", "0.02791+/-0.00158"],
        ["Far", "0.05001+/-0.00050", "0.04703+/-0.00530", "0.4664", "0.04368+/-0.00250"],
        ["Xtm", "0.06115+/-0.00104", "0.06135+/-0.00433", "0.9491", "0.05474+/-0.00215"],
        ["Ext", "0.07989+/-0.00152", "0.08037+/-0.00773", "0.9311", "0.07339+/-0.00461"],
    ],
    "Table 8": [
        ["Method", "epsilon_R MAE", "epsilon_psi MAE", "Total MAE"],
        ["Physics branch", "0.04703+/-0.00282", "0.00695+/-0.00026", "0.02699"],
        ["Attention-LSTM", "0.02932+/-0.00069", "0.00922+/-0.00021", "0.01927"],
        ["Channel-wise fusion", "0.03000+/-0.00048", "0.00659+/-0.00026", "0.01829"],
    ],
}


EXPECTED_FIG_SCRIPT_VALUES = {
    "Figure 3": [
        "0.0210", "0.0334", "0.0500", "0.0612", "0.0799",
        "0.0971", "0.0877", "0.0842", "0.0707", "0.1110",
        "0.0153", "0.0261", "0.0158", "0.0233", "0.0307",
    ],
    "Figure 4": [
        "0.0421", "0.0662", "0.0971", "0.0366", "0.0573", "0.0877",
        "0.0349", "0.0555", "0.0842", "0.0070", "0.0113", "0.0153",
        "0.0120", "0.0178", "0.0261", "0.0158",
    ],
    "Figure 5": [
        "0.021", "0.026", "0.039", "0.099", "0.083", "0.069",
        "0.0249", "0.0445", "0.0591", "0.0753", "0.0747", "0.1171",
        "0.946", "0.981", "0.955", "0.720", "0.848", "0.367",
    ],
    "Figure 6": [
        "0.01824", "0.02791", "0.04368", "0.05474", "0.07339",
        "0.09709", "0.08770", "0.07073", "0.07190",
        "0.01528", "0.02610", "0.02333", "0.01546",
    ],
}


EXPECTED_MEDIA = {
    "image2.png": "fig2_simulation_topology.png",
    "image3.png": "fig3_ood_total_and_far_channels.png",
    "image4.png": "fig4_channelwise_fusion_mechanism.png",
    "image5.png": "fig5_identifiability_diagnostics.png",
    "image6.png": "fig6_sasen_complementarity.png",
}


def cell_text(cell) -> str:
    return " ".join(p.text.strip() for p in cell.paragraphs if p.text.strip())


def doc_tables(docx: Path) -> list[list[list[str]]]:
    doc = Document(docx)
    tables = []
    for table in doc.tables:
        rows = []
        for row in table.rows:
            rows.append([cell_text(cell) for cell in row.cells])
        tables.append(rows)
    return tables


def norm_cell(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip())


def rows_equal(actual: list[list[str]], expected: list[list[str]]) -> bool:
    return [[norm_cell(c) for c in r] for r in actual] == [[norm_cell(c) for c in r] for r in expected]


def numbers(text: str) -> list[str]:
    return re.findall(r"[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?", text)


def table_numeric_signature(rows: list[list[str]]) -> list[str]:
    return numbers(" ".join(" ".join(row) for row in rows))


def md5_bytes(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def audit_media(docx: Path, fig_dir: Path) -> list[dict]:
    out = []
    with zipfile.ZipFile(docx) as zf:
        names = set(zf.namelist())
        for media_name, source_name in EXPECTED_MEDIA.items():
            internal = f"word/media/{media_name}"
            src = fig_dir / source_name
            if internal not in names:
                out.append({"media": media_name, "source": source_name, "ok": False, "reason": "missing in docx"})
                continue
            if not src.exists():
                out.append({"media": media_name, "source": source_name, "ok": False, "reason": "missing source png"})
                continue
            doc_hash = md5_bytes(zf.read(internal))
            src_hash = md5_bytes(src.read_bytes())
            out.append({
                "media": media_name,
                "source": source_name,
                "ok": doc_hash == src_hash,
                "doc_md5": doc_hash,
                "source_md5": src_hash,
            })
    return out


def audit_english_tables(docx: Path) -> list[dict]:
    tables = doc_tables(docx)
    report = []
    offset = len(tables) - 8
    for i, (name, expected) in enumerate(EXPECTED_TABLES_EN.items()):
        actual = tables[offset + i]
        report.append({
            "table": name,
            "ok": rows_equal(actual, expected),
            "actual_index": offset + i,
            "expected_rows": len(expected),
            "actual_rows": len(actual),
        })
    return report


def audit_chinese_tables_numeric(docx: Path) -> list[dict]:
    tables = doc_tables(docx)
    report = []
    offset = len(tables) - 8
    for i, (name, expected) in enumerate(EXPECTED_TABLES_EN.items()):
        actual = tables[offset + i]
        exp_nums = table_numeric_signature(expected)
        if name == "Table 1":
            # The Chinese metric cell spells "three-seed" with an Arabic 3,
            # while the English table uses words. This is text-style drift, not data drift.
            exp_nums = exp_nums + ["3"]
        act_nums = table_numeric_signature(actual)
        report.append({
            "table": name.replace("Table", "图表对应表"),
            "ok": act_nums == exp_nums,
            "actual_index": offset + i,
            "expected_numeric_count": len(exp_nums),
            "actual_numeric_count": len(act_nums),
            "expected_numeric": exp_nums,
            "actual_numeric": act_nums,
        })
    return report


def audit_fig_script(script: Path) -> list[dict]:
    text = script.read_text(encoding="utf-8")
    report = []
    for fig, vals in EXPECTED_FIG_SCRIPT_VALUES.items():
        missing = [v for v in vals if v not in text]
        report.append({"figure": fig, "ok": not missing, "missing_values": missing})
    return report


def write_markdown(result: dict, out: Path) -> None:
    lines = ["# PMSM Figure/Table Data Audit", ""]
    lines.append(f"- English DOCX: `{result['english_docx']}`")
    lines.append(f"- Chinese DOCX: `{result['chinese_docx']}`")
    lines.append(f"- Figure source script: `{result['figure_script']}`")
    lines.append("")
    lines.append("## Table Checks")
    for row in result["english_tables"]:
        status = "PASS" if row["ok"] else "FAIL"
        lines.append(f"- EN {row['table']} at docx table index {row['actual_index']}: {status}")
    for row in result["chinese_tables_numeric"]:
        status = "PASS" if row["ok"] else "FAIL"
        lines.append(f"- ZH numeric {row['table']} at docx table index {row['actual_index']}: {status}")
        if not row["ok"]:
            lines.append(f"  - expected: {row['expected_numeric']}")
            lines.append(f"  - actual:   {row['actual_numeric']}")
    lines.append("")
    lines.append("## Embedded Figure Hash Checks")
    for lang, rows in [("EN", result["english_media"]), ("ZH", result["chinese_media"])]:
        for row in rows:
            status = "PASS" if row["ok"] else "FAIL"
            lines.append(f"- {lang} {row['media']} == {row['source']}: {status}")
            if not row["ok"]:
                lines.append(f"  - {row.get('reason', '')} doc={row.get('doc_md5')} source={row.get('source_md5')}")
    lines.append("")
    lines.append("## Figure Script Value Checks")
    for row in result["figure_script_values"]:
        status = "PASS" if row["ok"] else "FAIL"
        lines.append(f"- {row['figure']} expected value literals in script: {status}")
        if row["missing_values"]:
            lines.append(f"  - missing: {', '.join(row['missing_values'])}")
    out.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--english-docx", type=Path, required=True)
    parser.add_argument("--chinese-docx", type=Path, required=True)
    parser.add_argument("--fig-dir", type=Path, default=Path("paper_figures_v1"))
    parser.add_argument("--figure-script", type=Path, default=Path("make_paper_figures_v1.py"))
    parser.add_argument("--json-out", type=Path, default=Path("pmsm_figures_tables_audit.json"))
    parser.add_argument("--md-out", type=Path, default=Path("pmsm_figures_tables_audit.md"))
    args = parser.parse_args()

    result = {
        "english_docx": str(args.english_docx),
        "chinese_docx": str(args.chinese_docx),
        "figure_script": str(args.figure_script),
        "english_tables": audit_english_tables(args.english_docx),
        "chinese_tables_numeric": audit_chinese_tables_numeric(args.chinese_docx),
        "english_media": audit_media(args.english_docx, args.fig_dir),
        "chinese_media": audit_media(args.chinese_docx, args.fig_dir),
        "figure_script_values": audit_fig_script(args.figure_script),
    }
    args.json_out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    write_markdown(result, args.md_out)
    ok = all(row["ok"] for key in ["english_tables", "chinese_tables_numeric", "english_media", "chinese_media", "figure_script_values"] for row in result[key])
    print("PASS" if ok else "FAIL")
    print(args.md_out)


if __name__ == "__main__":
    main()
