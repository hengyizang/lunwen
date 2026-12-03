#!/usr/bin/env python3
"""Recompute the principal counts and accuracy claims from the official tables."""

import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TABLE = ROOT / "results_subset" / "all_cases.csv"


def as_bool(value: str) -> bool:
    return value.strip().lower() == "true"


with TABLE.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

main = {
    "B0": [r for r in rows if r["system"] == "B0"],
    "B1": [r for r in rows if r["system"] == "B1"],
    "B2": [r for r in rows if r["system"] == "B2" and r["model"] == "qwen3-8b"],
    "B3": [r for r in rows if r["system"] == "B3" and r["model"] == "qwen3-8b"],
    "MAS": [r for r in rows if r["system"] == "MAS" and r["model"] == "qwen3-8b"],
}

summary = {}
for system, system_rows in main.items():
    correct = sum(as_bool(r["location_ok"]) for r in system_rows)
    summary[system] = {
        "cases": len(system_rows),
        "correct": correct,
        "accuracy": correct / len(system_rows),
    }

mas = main["MAS"]
by_group = {}
for group in ("seen", "unseen", "real", "xjtu"):
    group_rows = [r for r in mas if r["group"] == group]
    correct = sum(as_bool(r["location_ok"]) for r in group_rows)
    by_group[group] = {
        "cases": len(group_rows),
        "correct": correct,
        "accuracy": correct / len(group_rows),
    }

e1 = [r for r in mas if r["group"] in {"seen", "real"}]
e1_correct = sum(as_bool(r["location_ok"]) for r in e1)

with (ROOT / "results_subset" / "claim_check_summary.csv").open(
    newline="", encoding="utf-8"
) as handle:
    claim_rows = list(csv.DictReader(handle))

claims = {
    "checked": sum(int(r["checked"]) for r in claim_rows),
    "contradicted": sum(int(r["contradicted"]) for r in claim_rows),
}

result = {
    "official_all_cases_rows": len(rows),
    "unique_case_ids": len({r["case_id"] for r in rows}),
    "main_qwen3_8b_or_classical": summary,
    "mas_by_group": by_group,
    "mas_e1_seen_plus_real": {
        "cases": len(e1),
        "correct": e1_correct,
        "accuracy": e1_correct / len(e1),
    },
    "statement_audit": claims,
    "interpretation": (
        "The paper's 0.673 principal accuracy is the 148/220 E1 result "
        "(seen + real damage), not the full 360-case suite. The official "
        "all_cases.csv gives 205/360 = 0.5694 for MAS across all groups."
    ),
}

assert len(rows) == 3120
assert len({r["case_id"] for r in rows}) == 360
assert len(e1) == 220 and e1_correct == 148
assert len(mas) == 360 and sum(as_bool(r["location_ok"]) for r in mas) == 205
assert claims == {"checked": 271, "contradicted": 151}

rendered = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
(ROOT / "audit_results.json").write_text(rendered, encoding="utf-8")
print(rendered, end="")
