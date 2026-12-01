"""Rebuild the first three complete SO-101 ring-insertion episodes from Hugging Face."""
import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

DATASET = "villekuosmanen/armnetbench_ring_insert"
REVISION = "b90487b1031505ecae9a17b22508fb3dcff01641"
JOINTS = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper"]


def get_json(url):
    with urlopen(url, timeout=60) as response:
        return json.load(response)


def main():
    info = get_json(f"https://huggingface.co/api/datasets/{DATASET}")
    if info["sha"] != REVISION:
        raise RuntimeError("The live viewer now points to another revision; use the pinned Parquet files.")
    records = []
    for offset in range(0, 700, 100):
        params = urlencode(dict(dataset=DATASET, config="default", split="train", offset=offset, length=100))
        page = get_json("https://datasets-server.huggingface.co/rows?" + params)
        for entry in page["rows"]:
            row = entry["row"]
            if row["episode_index"] < 3:
                records.append(row)
    assert [r["index"] for r in records] == list(range(637))
    assert [sum(r["episode_index"] == i for r in records) for i in range(3)] == [231, 216, 190]
    dest = Path(__file__).with_name("so101_ring_insert_episodes_000_002.csv")
    with dest.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["source_index", "episode_index", "frame_index", "task_index", "timestamp_s"]
                        + ["state_" + j for j in JOINTS] + ["action_" + j for j in JOINTS])
        for r in records:
            writer.writerow([r["index"], r["episode_index"], r["frame_index"], r["task_index"], r["timestamp"]]
                            + r["observation.state"] + r["action"])


if __name__ == "__main__":
    main()
