"""Rebuild the RoboTrack-Bench Ego-Exo4D timing table with standard Python."""
import argparse
import csv
import hashlib
import io
from pathlib import Path
from urllib.request import urlopen

SOURCE = ("https://huggingface.co/datasets/allenai/RoboTrack-Bench/raw/"
          "e2553502951f3844a05e11bc217843844fc3d5ed/egoexo4d_clips.csv")
SOURCE_OBJECT = "6f539a742cff72f855ee6c1e3f8caee06b224180"


def write_table(raw, destination):
    blob = b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw
    if hashlib.sha1(blob).hexdigest() != SOURCE_OBJECT:
        raise ValueError("Unexpected source CSV. Use the pinned revision.")
    records = list(csv.DictReader(io.StringIO(raw.decode("utf-8"))))
    clips = set()
    pairs = {}
    for row in records:
        clip = row["clip"]
        view = row["view"]
        if view not in {"ego", "exo"} or clip in clips or not clip.endswith("_" + view):
            raise ValueError(f"Invalid clip or duplicate: {clip}")
        clips.add(clip)
        for field in ("start_frame", "end_frame_exclusive", "num_frames", "width", "height", "fps"):
            row[field] = int(row[field])
        start, end, count = row["start_frame"], row["end_frame_exclusive"], row["num_frames"]
        if start < 0 or end - start != count or min(count, row["fps"], row["width"], row["height"]) <= 0:
            raise ValueError(f"Inconsistent frame information: {clip}")
        pair = clip.rsplit("_", 1)[0]
        key = (pair, row["take_uid"], start, end, row["fps"])
        pairs.setdefault(key, set()).add(view)
        row["pair_id"] = pair
        row["duration_seconds"] = format(count / row["fps"], ".6f")
    if len(clips) != 42 or len(pairs) != 21 or any(views != {"ego", "exo"} for views in pairs.values()):
        raise ValueError("Expected 42 unique clips comprising 21 synchronized view pairs.")
    fields = ("pair_id", "clip", "take_name", "take_uid", "view", "video_file", "start_frame",
              "end_frame_exclusive", "num_frames", "width", "height", "fps", "duration_seconds")
    with destination.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(sorted(records, key=lambda r: (r["pair_id"], r["view"])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Previously downloaded original CSV")
    parser.add_argument("--output", type=Path, default=Path("robotrack_egoexo4d_clip_windows.csv"))
    args = parser.parse_args()
    if args.source:
        source_bytes = args.source.read_bytes()
    else:
        with urlopen(SOURCE, timeout=60) as response:
            source_bytes = response.read()
    write_table(source_bytes, args.output)
