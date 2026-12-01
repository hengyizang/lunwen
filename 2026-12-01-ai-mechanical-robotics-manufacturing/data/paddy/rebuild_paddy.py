"""Reproduce the 25-row, episode-level Paddy Data export using standard Python."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

DATASET = "PaddyDataCollection/cable_sorting_sample"
REVISION = "2263b2e4db2b74162ceb0e188d4faaee1677e325"
SOURCE_DIR = "meta/paddy/episodes"
ROOT = "https://huggingface.co"
FIELDS = (
    "episode_index", "episode_uuid", "session_id", "trial_id", "scene_id",
    "outcome", "operator_note", "failed_subtasks", "converted_frames",
    "frame_rate_hz", "action_lag_left_ms", "action_lag_right_ms",
    "right_wrench_valid_fraction", "subtask_spans_json", "source_path",
)


def read_json(url):
    with urlopen(url, timeout=90) as response:
        return json.load(response)


def retrieve(local_root):
    if local_root:
        for path in sorted((local_root / SOURCE_DIR).glob("*.json")):
            yield path.relative_to(local_root).as_posix(), json.loads(path.read_bytes())
    else:
        listing = read_json(f"{ROOT}/api/datasets/{DATASET}/tree/{REVISION}/{SOURCE_DIR}")
        for item in listing:
            path = item["path"]
            if item["type"] == "file" and path.endswith(".json"):
                yield path, read_json(f"{ROOT}/datasets/{DATASET}/raw/{REVISION}/{path}")


def episode_row(path, record):
    link = record["link"]
    meta = record["metadata"]
    conversion = record["conversion"]
    spans = []
    for subtask in conversion["subtasks"]:
        start = subtask["start_row"]
        end = subtask["end_row"]
        if not 0 <= start < end <= conversion["rows"]:
            raise ValueError(f"Invalid subtask frame interval in {path}")
        spans.append({"subtask_index": subtask["index"], "start_row": start,
                      "end_row": end, "outcome": subtask["outcome"]})
    failed = (str(item["subtask_index"]) for item in spans if item["outcome"] == "failure")
    result = {
        "episode_index": link["episode_index"], "episode_uuid": link["episode_uuid"],
        "session_id": link["session_id"], "trial_id": link["trial_id"],
        "scene_id": meta["scene_id"], "outcome": meta["outcome"],
        "operator_note": meta["notes"], "failed_subtasks": "|".join(failed),
        "converted_frames": conversion["rows"], "frame_rate_hz": conversion["fps"],
        "action_lag_left_ms": conversion["action_latency_ms"]["left"]["arm"],
        "action_lag_right_ms": conversion["action_latency_ms"]["right"]["arm"],
        "right_wrench_valid_fraction": conversion["force_torque_valid_ratio"]["right"],
        "subtask_spans_json": json.dumps(spans, separators=(",", ":")), "source_path": path,
    }
    # Stable spelling for integer-valued JSON numbers (e.g. 1.0 -> 1).
    for field in ("action_lag_left_ms", "action_lag_right_ms", "right_wrench_valid_fraction"):
        value = result[field]
        if isinstance(value, float) and value.is_integer():
            result[field] = int(value)
    return result


def write_table(records, destination):
    rows = sorted((episode_row(path, record) for path, record in records),
                  key=lambda row: row["episode_index"])
    checks = (
        [r["episode_index"] for r in rows] == list(range(25)),
        len({r["episode_uuid"] for r in rows}) == 25,
        Counter(r["outcome"] for r in rows) == {"success": 22, "failure": 3},
        sum(r["converted_frames"] for r in rows) == 27953,
        {r["episode_index"] for r in rows if r["outcome"] == "failure"} == {3, 14, 18},
        len({r["session_id"] for r in rows}) == 3,
        sum(len(json.loads(r["subtask_spans_json"])) for r in rows) == 72,
        all(r["frame_rate_hz"] == 30 and 0 <= r["right_wrench_valid_fraction"] <= 1 for r in rows),
    )
    if not all(checks):
        raise ValueError("The source episodes do not satisfy the published release totals.")
    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, help="Pinned local dataset mirror (optional)")
    parser.add_argument("--output", type=Path, default=Path("paddy_cable_sorting_all_25_episodes.csv"))
    args = parser.parse_args()
    write_table(retrieve(args.source_root), args.output)
