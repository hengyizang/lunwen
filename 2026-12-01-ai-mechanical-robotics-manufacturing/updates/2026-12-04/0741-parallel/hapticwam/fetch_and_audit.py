#!/usr/bin/env python3
"""Fetch fixed-revision CC BY HapticWAM evidence and audit public manifests."""
import csv
import hashlib
import io
import json
import tarfile
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
TELEOP_ID = "armteam/hapticwam-teleop-dataset"
TELEOP_REV = "50ee4af29e437b6be5e9dbba37ecf23f468ec280"
EVIDENCE_ID = "armteam/hapticwam-evidence"
EVIDENCE_REV = "8effdb8764708cdc04581d5cabe9c50e5add39f1"

TELEOP_FILES = ["README.md", "MANIFEST_OF_RECORD.md", "index.jsonl", "manifests_v6.tar", "norm_stats.json"]
EVIDENCE_FILES = [
    "README.md", "MANIFEST.tsv", "rig_0916/figures/make_figures_0916.py",
    "rig_0916/figures/fig_rig_outcomes.pdf", "rig_0916/figures/fig_rig_outcomes.png",
    "rig_0916/figures/fig_rig_pinch.pdf", "rig_0916/figures/fig_rig_pinch.png",
    "rig_0916/moves_manifest.csv", "rig_0916/per_take_egg.csv",
    "rig_0916/per_take_final.csv", "rig_0916/probe/student_contact_gt.json",
    "rig_0916/probe/student_contact_zero.json", "rig_0916/probe/student_none.json",
    "rig_0916/probe/student_prev_cpk.json", "rig_0916/summary_by_arm.csv",
]


def fetch(repo, rev, name, dest):
    url = f"https://huggingface.co/datasets/{repo}/resolve/{rev}/{urllib.parse.quote(name)}?download=true"
    if dest.exists():
        data = dest.read_bytes()
    else:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read()
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    return {"repository": repo, "revision": rev, "path": name, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest(), "source_url": url}


def manifest_stats(tar_path):
    out = {}
    with tarfile.open(tar_path) as tf:
        for member in tf.getmembers():
            if not member.isfile() or not member.name.endswith(".jsonl"):
                continue
            raw = tf.extractfile(member).read().decode("utf-8")
            records = [json.loads(line) for line in raw.splitlines() if line.strip()]
            split_counts = Counter(r.get("split", "") for r in records)
            session_key = next((k for k in ("session_id", "session", "session_name") if records and k in records[0]), None)
            sessions = {r.get(session_key) for r in records} if session_key else set()
            train_sessions = {r.get(session_key) for r in records if r.get("split") == "train"} if session_key else set()
            val_sessions = {r.get(session_key) for r in records if r.get("split") in {"val", "validation"}} if session_key else set()
            task_key = next((k for k in ("task", "task_name", "object") if records and k in records[0]), None)
            out[member.name] = {
                "episodes": len(records), "split_counts": dict(sorted(split_counts.items())),
                "session_key": session_key, "sessions": len(sessions - {None}),
                "train_validation_session_overlap": len((train_sessions & val_sessions) - {None}),
                "task_counts": dict(sorted(Counter(str(r.get(task_key, "")) for r in records).items())) if task_key else {},
            }
    return out


def main():
    inventory = []
    for name in TELEOP_FILES:
        inventory.append(fetch(TELEOP_ID, TELEOP_REV, name, HERE / "official" / "teleop" / name))
    for name in EVIDENCE_FILES:
        inventory.append(fetch(EVIDENCE_ID, EVIDENCE_REV, name, HERE / "official" / "evidence" / name))
    tar_path = HERE / "official" / "teleop" / "manifests_v6.tar"
    assert hashlib.sha256(tar_path.read_bytes()).hexdigest() == "dd91ad468102cda68c88c27afd4658510e0054655b01cd5b8cc93231db2a9b5a"
    summary = {
        "paper_split": {"episodes": 855, "train": 761, "validation": 94, "tasks": 3, "source": "arXiv:2609.23888 §IV-B"},
        "public_manifest_revision": TELEOP_REV,
        "manifest_views": manifest_stats(tar_path),
        "warning": "Public repository manifests do not reproduce the paper's 855/761/94 subset one-to-one. Do not merge these split claims.",
    }
    (HERE / "manifest_audit.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with (HERE / "download_inventory.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(inventory[0]))
        writer.writeheader()
        writer.writerows(inventory)


if __name__ == "__main__":
    main()
