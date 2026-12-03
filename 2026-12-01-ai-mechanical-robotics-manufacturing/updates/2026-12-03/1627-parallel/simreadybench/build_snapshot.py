#!/usr/bin/env python3
"""Build a compact, asset-free audit snapshot from pinned SimReadyBench evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import urllib.request
from pathlib import Path

import pyarrow.parquet as pq


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw"
REPO = "hcltech-robotics/simreadybench"
PINNED_REVISION = "5ecafa8612a5d16d83869587a1018bf5e3d75d00"


def get_json(url: str, accept: str | None = None):
    headers = {"User-Agent": "simreadybench-evidence-audit/1.0"}
    if accept:
        headers["Accept"] = accept
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


repo_api = get_json(
    f"https://huggingface.co/api/datasets/{REPO}?blobs=true&files_metadata=true"
)
siblings = repo_api["siblings"]

initial_page = get_json(
    f"https://huggingface.co/api/datasets/{REPO}/commits/main?limit=100&p=15"
)
latest_page = get_json(
    f"https://huggingface.co/api/datasets/{REPO}/commits/main?limit=100&p=0"
)
initial_commit = initial_page[-1]
latest_commit = latest_page[0]

datacite = get_json(
    "https://api.datacite.org/dois/10.57967/hf/11156",
    "application/vnd.api+json",
)["data"]["attributes"]

size_api = get_json(
    f"https://datasets-server.huggingface.co/size?dataset={REPO}"
)["size"]
size_configs = {item["config"]: item for item in size_api["configs"]}
size_splits = {
    (item["config"], item["split"]): item for item in size_api["splits"]
}

first_task_rows = get_json(
    f"https://datasets-server.huggingface.co/first-rows?dataset={REPO}"
    "&config=tasks&split=nv100"
)["rows"]
task_example = first_task_rows[0]["row"]

snapshot = {
    "accessed_at_utc": "2026-12-03T08:37:51Z",
    "repository": REPO,
    "current_revision": repo_api["sha"],
    "expected_pinned_revision": PINNED_REVISION,
    "current_revision_matches_pin": repo_api["sha"] == PINNED_REVISION,
    "created_at": repo_api["createdAt"],
    "last_modified": repo_api["lastModified"],
    "initial_commit": initial_commit,
    "latest_commit": latest_commit,
    "file_count": len(siblings),
    "logical_bytes": sum(item.get("size") or 0 for item in siblings),
    "used_storage_bytes": repo_api.get("usedStorage"),
    "lfs_file_count": sum(bool(item.get("lfs")) for item in siblings),
    "lfs_logical_bytes": sum(
        (item.get("lfs") or {}).get("size") or 0 for item in siblings
    ),
    "dataset_card_version": repo_api["cardData"].get("version"),
    "dataset_server": {
        "aggregate_row_count_across_configs": size_api["dataset"]["num_rows"],
        "aggregate_config_count": len(size_api["configs"]),
        "aggregate_split_count": len(size_api["splits"]),
        "aggregate_parquet_bytes": size_api["dataset"]["num_bytes_parquet_files"],
        "note": (
            "The aggregate row count sums overlapping viewer/config projections; "
            "it is not a count of independent benchmark objects."
        ),
        "nv100_task_rows": size_splits[("tasks", "nv100")]["num_rows"],
        "reference_rows_total": size_configs["references"]["num_rows"],
        "reference_rows_nv100": size_splits[("references", "nv100")]["num_rows"],
        "reference_rows_nv25": size_splits[("references", "nv25")]["num_rows"],
        "results_config_rows": size_configs["results"]["num_rows"],
        "result_attempts_config_rows": size_configs["result_attempts"]["num_rows"],
    },
    "version_layers": {
        "repository_revision": repo_api["sha"],
        "nv100_payload_revision": task_example["payload_revision"],
        "nvidia_source_repository": task_example["source_repository"],
        "nvidia_source_revision": task_example["source_revision"],
        "evaluator_version": "2.2.0",
        "benchmark_reference_set": "nv100-v1",
    },
    "license_layers": {
        "dataset_card_license_tag": repo_api["cardData"].get("license"),
        "dataset_card_license_link": repo_api["cardData"].get("license_link"),
        "benchmark_code": "MIT (explicit in README and CODE-LICENSE.txt)",
        "nvidia_source_assets": "CC BY 4.0 (explicit in README and NVIDIA-ASSET-LICENSE.txt)",
        "datacite_rights_list": datacite.get("rightsList"),
        "caution": (
            "Do not collapse the MIT code layer and CC BY 4.0 NVIDIA asset layer. "
            "The audit subset removes embedded reference/candidate images."
        ),
    },
    "doi": {
        "value": datacite["doi"],
        "type": datacite["types"]["resourceTypeGeneral"],
        "publisher": datacite["publisher"],
        "publication_year": datacite["publicationYear"],
        "registered": datacite["registered"],
        "updated": datacite["updated"],
        "version": datacite.get("version"),
        "rights_list": datacite.get("rightsList"),
        "url": datacite["url"],
    },
    "official_sources": {
        "hub": f"https://huggingface.co/datasets/{REPO}",
        "hub_api": f"https://huggingface.co/api/datasets/{REPO}",
        "commit_api": f"https://huggingface.co/api/datasets/{REPO}/commits/main",
        "datacite": "https://api.datacite.org/dois/10.57967/hf/11156",
        "dataset_server_size": (
            f"https://datasets-server.huggingface.co/size?dataset={REPO}"
        ),
        "dataset_server_first_rows": (
            f"https://datasets-server.huggingface.co/first-rows?dataset={REPO}"
            "&config=tasks&split=nv100"
        ),
        "project_page": "https://hcltech-robotics.github.io/simreadybench/",
    },
}
(ROOT / "metadata_snapshot.json").write_text(
    json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

leaderboard = json.loads((RAW / "leaderboard.json").read_text(encoding="utf-8"))
fields = [
    "label",
    "reference_count",
    "final_slots",
    "execution_count",
    "formal_value",
    "formal_measured",
    "formal_eligible",
    "visual_value",
    "visual_measured",
    "visual_eligible",
    "kinematic_value",
    "kinematic_measured",
    "kinematic_eligible",
]
with (ROOT / "leaderboard_summary.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    for entry in leaderboard["entries"]:
        scores = entry["scores"]
        writer.writerow(
            {
                "label": entry["label"],
                "reference_count": entry["reference_count"],
                "final_slots": entry["final_slots"],
                "execution_count": entry["execution_count"],
                "formal_value": scores["formal"]["value"],
                "formal_measured": scores["formal"]["measured_attempts"],
                "formal_eligible": scores["formal"]["eligible_attempts"],
                "visual_value": scores["visual"]["value"],
                "visual_measured": scores["visual"]["measured_attempts"],
                "visual_eligible": scores["visual"]["eligible_attempts"],
                "kinematic_value": scores["kinematic"]["value"],
                "kinematic_measured": scores["kinematic"]["measured_attempts"],
                "kinematic_eligible": scores["kinematic"]["eligible_attempts"],
            }
        )

parquet_path = RAW / (
    "viewer__deepseek-v41-flash-1017-baseten-low-pi-baseline-20261024"
    "__by_asset__enginecomponent_camshaft_a01.parquet"
)
if parquet_path.exists():
    table = pq.read_table(parquet_path)
    row = table.to_pylist()[0]
    row.pop("reference_image", None)
    row.pop("candidate_image", None)
    representative = {
        "source_file": parquet_path.name,
        "source_file_sha256": sha256(parquet_path),
        "source_row_count": table.num_rows,
        "source_column_count": table.num_columns,
        "removed_binary_fields": ["reference_image", "candidate_image"],
        "cleaned_row": row,
    }
    (ROOT / "representative_result_no_images.json").write_text(
        json.dumps(representative, ensure_ascii=False, indent=2, default=str) + "\n",
        encoding="utf-8",
    )
