#!/usr/bin/env python3
"""Audit the EmbodiVerse-100 v1.0.0 release manifest and a task shard."""

from __future__ import annotations

import csv
import hashlib
import json
import tarfile
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
REV = RAW / "v1.0.0"
OUT = ROOT / "audit"
TASK_ARCHIVE = RAW / "E135-T101.tar.gz"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def parse_checksums(path: Path) -> dict[str, str]:
    result = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        digest, name = line.split(maxsplit=1)
        result[name.strip()] = digest
    return result


def tar_json(archive: tarfile.TarFile, name: str) -> dict:
    member = archive.extractfile(name)
    if member is None:
        raise KeyError(name)
    return json.load(member)


def tar_text(archive: tarfile.TarFile, name: str) -> str:
    member = archive.extractfile(name)
    if member is None:
        raise KeyError(name)
    return member.read().decode("utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((REV / "manifest.json").read_text(encoding="utf-8"))
    api = json.loads((RAW / "hf_api.json").read_text(encoding="utf-8"))
    refs = json.loads((RAW / "hf_refs.json").read_text(encoding="utf-8"))
    sums = parse_checksums(REV / "SHA256SUMS")
    tag = next(item for item in refs["tags"] if item["name"] == "v1.0.0")
    branch = next(item for item in refs["branches"] if item["name"] == "main")

    task_rows = []
    checksum_errors = []
    for task_id, task in sorted(manifest["tasks"].items()):
        expected_name = task["filename"]
        if sums.get(expected_name) != task["sha256"]:
            checksum_errors.append(expected_name)
        task_rows.append(
            {
                "task_id": task_id,
                "title": task["title"],
                "domain": task["domain"],
                "embodiment": task["embodiment"],
                "robot": task["robot"],
                "condition": task["condition"],
                "task_version": task["task_version"],
                "breaking_eval": task["breaking_eval"],
                "updated_at": task["updated_at"],
                "bytes": task["bytes"],
                "sha256": task["sha256"],
                "encrypted_asset_files": task["encrypted_asset_files"],
                "plaintext_asset_bytes": task["plaintext_asset_bytes"],
                "fixed_url": f"https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse/resolve/{tag['targetCommit']}/{expected_name}",
            }
        )
    with (OUT / "tasks.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(task_rows[0]))
        writer.writeheader()
        writer.writerows(task_rows)

    core_name = manifest["core"]["filename"]
    if sums.get(core_name) != manifest["core"]["sha256"]:
        checksum_errors.append(core_name)
    archive_bytes = manifest["core"]["bytes"] + sum(row["bytes"] for row in task_rows)
    domains = Counter(row["domain"] for row in task_rows)

    representative = {}
    if TASK_ARCHIVE.exists():
        with tarfile.open(TASK_ARCHIVE, "r:gz") as archive:
            names = archive.getnames()
            release = tar_json(archive, "task_releases/E135-T101.json")
            protected = tar_json(archive, "protected_assets/E135-T101/manifest.json")
            l1 = tar_text(archive, "tasks/E5420-T2000/configs/l1.yaml")
            readme = tar_text(archive, "tasks/E5420-T2000/README.md")
            task_definition = tar_json(archive, "tasks/E5420-T2000/bench/task_definition.json")
        archive_digest = sha256(TASK_ARCHIVE)
        representative = {
            "public_task_id": release["task_id"],
            "internal_task_id": release["internal_task_id"],
            "archive_bytes": TASK_ARCHIVE.stat().st_size,
            "archive_sha256": archive_digest,
            "manifest_sha256": manifest["tasks"]["E135-T101"]["sha256"],
            "archive_hash_matches_manifest": archive_digest
            == manifest["tasks"]["E135-T101"]["sha256"],
            "tar_members": len(names),
            "encrypted_asset_files": len(protected["files"]),
            "encrypted_plaintext_bytes": sum(item["bytes"] for item in protected["files"]),
            "condition_seed_0": "seed: 0" in l1,
            "initial_randomization": task_definition["task"]["initial_state"]["randomization"],
            "readme_states_no_agent_rollout": "本轮未运行 agent rollout" in readme,
            "readme_states_no_agent_success": "无真实agent成功" in readme,
        }

    summary = {
        "release_id": manifest["release_id"],
        "version": manifest["version"],
        "tag": manifest["tag"],
        "tag_commit": tag["targetCommit"],
        "main_commit_at_audit": branch["targetCommit"],
        "dataset_created_at": api["createdAt"],
        "dataset_last_modified_at": api["lastModified"],
        "dataset_card_license": api["cardData"]["license"],
        "task_count": len(task_rows),
        "unique_embodiments": len({row["embodiment"] for row in task_rows}),
        "domains": dict(sorted(domains.items())),
        "conditions": sorted({row["condition"] for row in task_rows}),
        "task_versions": sorted({row["task_version"] for row in task_rows}),
        "updated_dates": sorted({row["updated_at"] for row in task_rows}),
        "breaking_eval_values": sorted({row["breaking_eval"] for row in task_rows}),
        "task_archive_bytes": sum(row["bytes"] for row in task_rows),
        "core_archive_bytes": manifest["core"]["bytes"],
        "current_binary_archive_bytes": archive_bytes,
        "current_binary_archive_gib": round(archive_bytes / 2**30, 6),
        "hf_api_used_storage_bytes": api["usedStorage"],
        "encrypted_asset_files": sum(row["encrypted_asset_files"] for row in task_rows),
        "declared_plaintext_asset_bytes": sum(row["plaintext_asset_bytes"] for row in task_rows),
        "release_checksum_entries": len(sums),
        "manifest_checksum_errors": checksum_errors,
        "representative_task": representative,
    }
    (OUT / "audit_summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
