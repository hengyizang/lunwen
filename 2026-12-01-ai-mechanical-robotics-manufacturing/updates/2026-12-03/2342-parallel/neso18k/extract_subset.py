#!/usr/bin/env python3
"""Extract and audit a redistributable Neso-18K representative subset."""

from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "train-00000-of-00191.parquet"
RAW_SUBSET = ROOT / "neso18k_first_trajectory_raw.parquet"
INDEX = ROOT / "neso18k_shard00000_index.csv"
AUDIT = ROOT / "audit_summary.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def task_instruction(messages: list[dict]) -> str:
    for message in messages:
        if message.get("role") != "user" or not isinstance(message.get("content"), str):
            continue
        match = re.search(r"You are assigned this robot task:\s*(.*?)\n\nUse the tools", message["content"], re.S)
        if match:
            return " ".join(match.group(1).split())
    return ""


def terminal_success(messages: list[dict]) -> bool | None:
    success = None
    for message in messages:
        if message.get("role") != "tool":
            continue
        for block in message.get("content", []):
            if not isinstance(block, dict) or block.get("type") != "text":
                continue
            match = re.search(r'"task_success"\s*:\s*(true|false)', block.get("text", ""))
            if match:
                success = match.group(1) == "true"
    return success


table = pq.read_table(SOURCE)
pq.write_table(table.slice(0, 1), RAW_SUBSET, compression="zstd")
raw_subset_roundtrip_equal = table.slice(0, 1).equals(pq.read_table(RAW_SUBSET))

rows = []
for row in table.to_pylist():
    messages = json.loads(row["messages"])
    image_payloads = [item.get("bytes") or b"" for item in row["images"]]
    rows.append(
        {
            "id": row["id"],
            "task_instruction": task_instruction(messages),
            "message_turns": len(messages),
            "image_references": len(image_payloads),
            "embedded_image_bytes": sum(map(len, image_payloads)),
            "message_json_chars": len(row["messages"]),
            "terminal_success": terminal_success(messages),
        }
    )

with INDEX.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

audit = {
    "source": {
        "dataset": "molinx-ai/Neso-18K",
        "revision": "68c367810eb45a50b61722440dd9f293f9b1e8f2",
        "file": "data/train-00000-of-00191.parquet",
        "download_url": "https://huggingface.co/datasets/molinx-ai/Neso-18K/resolve/68c367810eb45a50b61722440dd9f293f9b1e8f2/data/train-00000-of-00191.parquet",
        "license": "MIT (dataset card)",
        "bytes": SOURCE.stat().st_size,
        "sha256": sha256(SOURCE),
        "rows": table.num_rows,
    },
    "representative_raw_subset": {
        "selection": "first logical trajectory in shard 00000; no resampling or field removal",
        "id": rows[0]["id"],
        "rows": 1,
        "bytes": RAW_SUBSET.stat().st_size,
        "sha256": sha256(RAW_SUBSET),
        "image_references": rows[0]["image_references"],
        "embedded_image_bytes": rows[0]["embedded_image_bytes"],
        "message_turns": rows[0]["message_turns"],
        "terminal_success": rows[0]["terminal_success"],
        "roundtrip_equal_to_source_row": raw_subset_roundtrip_equal,
    },
    "derived_index": {
        "coverage": "all rows in official shard 00000 only",
        "rows": len(rows),
        "bytes": INDEX.stat().st_size,
        "sha256": sha256(INDEX),
        "all_terminal_success": all(item["terminal_success"] is True for item in rows),
        "total_image_references": sum(item["image_references"] for item in rows),
        "total_embedded_image_bytes": sum(item["embedded_image_bytes"] for item in rows),
    },
}

AUDIT.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(audit, ensure_ascii=False, indent=2))
