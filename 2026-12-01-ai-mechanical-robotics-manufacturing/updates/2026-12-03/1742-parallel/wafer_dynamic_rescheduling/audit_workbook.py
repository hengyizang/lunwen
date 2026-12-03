#!/usr/bin/env python3
"""Audit the redistributed Mendeley workbook without changing it."""

from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parent
BOOK = ROOT / "raw" / "Dynamic_rescheduling_for_wafer_manufacturing.xlsx"
DATACITE = ROOT / "official_metadata" / "datacite.json"
OUT = ROOT / "derived"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def is_true(value: object) -> bool:
    return str(value).strip().lower() == "true"


def main() -> None:
    OUT.mkdir(exist_ok=True)
    wb = load_workbook(BOOK, read_only=True, data_only=False)
    inventory = []
    for ws in wb.worksheets:
        inventory.append(
            {
                "sheet": ws.title,
                "max_rows": ws.max_row,
                "max_columns": ws.max_column,
                "state": ws.sheet_state,
            }
        )

    result_counts = {}
    for sheet, expected_model in (("Results_CO5", "claude-opus-5"), ("Results_GPT", "gpt-5.6")):
        ws = wb[sheet]
        rows = list(ws.iter_rows(min_row=2, values_only=True))
        active = [r for r in rows if r[0] and r[3] == expected_model and r[2] in {"P01", "P02", "P03", "P04", "P05"}]
        result_counts[expected_model] = {
            "active_rows": len(active),
            "unique_run_ids": len({r[0] for r in active}),
            "by_prompt": dict(sorted(Counter(r[2] for r in active).items())),
            "status": dict(sorted(Counter(str(r[11]) for r in active).items())),
        }

    ws = wb["FCFS, LWR, SPT, SA"]
    baselines = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
    baseline_summary = {
        "rows": len(baselines),
        "scenario_count": len({r[0] for r in baselines}),
        "methods": dict(sorted(Counter(str(r[1]) for r in baselines).items())),
        "feasibility_status": dict(sorted(Counter(str(r[3]) for r in baselines).items())),
    }

    ws = wb["LLM result validation"]
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0]]
    grouped: dict[tuple[str, str], list[tuple]] = defaultdict(list)
    for row in rows:
        grouped[(str(row[0]), str(row[2]))].append(row)

    validation_rows = []
    for (model, prompt), group in sorted(grouped.items()):
        makespans = [float(r[7]) for r in group if isinstance(r[7], (int, float))]
        validation_rows.append(
            {
                "model": model,
                "prompt_id": prompt,
                "runs": len(group),
                "valid": sum(is_true(r[4]) for r in group),
                "invalid": sum(not is_true(r[4]) for r in group),
                "mean_makespan_minutes": round(sum(makespans) / len(makespans), 6) if makespans else None,
                "min_makespan_minutes": min(makespans) if makespans else None,
                "max_makespan_minutes": max(makespans) if makespans else None,
            }
        )

    with (OUT / "validation_summary.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(validation_rows[0]))
        writer.writeheader()
        writer.writerows(validation_rows)

    with (OUT / "sheet_inventory.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(inventory[0]))
        writer.writeheader()
        writer.writerows(inventory)

    metadata = json.loads(DATACITE.read_text(encoding="utf-8"))
    attrs = metadata["data"]["attributes"]
    report = {
        "dataset": {
            "title": attrs["titles"][0]["title"],
            "doi": attrs["doi"],
            "issued_utc": attrs["dates"][0]["date"],
            "version": attrs.get("version"),
            "rights": attrs.get("rightsList"),
            "file_bytes": BOOK.stat().st_size,
            "file_sha256": sha256(BOOK),
        },
        "experiment": {
            "llm_result_rows": sum(v["active_rows"] for v in result_counts.values()),
            "llm_result_counts": result_counts,
            "validation_rows": len(rows),
            "valid": sum(is_true(r[4]) for r in rows),
            "invalid": sum(not is_true(r[4]) for r in rows),
            "classical_or_metaheuristic_baselines": baseline_summary,
        },
        "workbook": {
            "sheets": len(inventory),
            "hidden_sheets": [x["sheet"] for x in inventory if x["state"] != "visible"],
            "external_links": len(getattr(wb, "_external_links", [])),
        },
        "known_integrity_risk": {
            "prompt": "P01",
            "contradiction": "A3 O2-M1 is declared eligible only on M1-1..M1-7, while A3-10 O2-M1 is simultaneously required to resume on M1-10.",
            "evaluator_symptom": "Validation marks outputs invalid for assigning the mandated interrupted operation to M1-10, so reported feasibility is not a clean ground-truth metric.",
        },
    }
    (OUT / "audit_summary.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
