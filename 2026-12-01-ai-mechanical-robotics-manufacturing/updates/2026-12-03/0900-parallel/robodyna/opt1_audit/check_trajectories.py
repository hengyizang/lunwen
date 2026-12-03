"""Audit hit_target/opt1 at a pinned revision. Requires duckdb; see README.md."""
import argparse
import csv
import hashlib
import json
import tempfile
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent
REV = "a68f1ba8bed77aa20a1a34fe9f5361b1ad3b1bcc"
BASE = "https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/resolve/"

def obtain(item, cache):
    destination = cache / Path(item["path"]).name
    expected = item["lfs"]["oid"]
    if not destination.exists() or hashlib.sha256(destination.read_bytes()).hexdigest() != expected:
        for attempt in range(3):
            try:
                with urllib.request.urlopen(BASE + REV + "/" + item["path"] + "?download=true", timeout=30) as remote:
                    data = remote.read(item["size"] + 1)
                if len(data) != item["size"] or hashlib.sha256(data).hexdigest() != expected:
                    raise ValueError("Published size or SHA-256 mismatch: " + item["path"])
                destination.write_bytes(data)
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
    return destination

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Optional directory for downloaded Parquet files")
    args = parser.parse_args()
    items = json.loads((ROOT / "upstream_tree.json").read_text())
    episodes = {r["episode_index"]: r for r in map(json.loads,(ROOT.parent/"raw_meta/episodes.jsonl").read_text().splitlines())}
    source_zip = ROOT / "hit_target_opt1_trajectories.zip"
    with tempfile.TemporaryDirectory() as temporary:
        cache = args.cache or Path(temporary)
        cache.mkdir(exist_ok=True, parents=True)
        if source_zip.exists():
            with zipfile.ZipFile(source_zip) as archive:
                for item in items:
                    name = Path(item["path"]).name
                    (cache/name).write_bytes(archive.read(name))
        with ThreadPoolExecutor(max_workers=8) as pool:
            local = list(pool.map(lambda item: obtain(item, cache), items))
        records = []
        with duckdb.connect() as db:
            for item, path in zip(items, local):
                blob = path.read_bytes()
                digest = hashlib.sha256(blob).hexdigest()
                if digest != item["lfs"]["oid"] or len(blob) != item["size"]:
                    raise ValueError(path.name)
                values = db.execute('SELECT episode_index, frame_index, "observation.state", action FROM read_parquet(?) ORDER BY frame_index', [str(path)]).fetchall()
                ep = int(path.stem.split("_")[-1])
                assert len(values) == episodes[ep]["length"]
                assert [r[1] for r in values] == list(range(len(values)))
                assert all(i == ep and len(s) == len(a) == 14 and None not in s+a for i,_,s,a in values)
                scalar_matches = sum(sum(x == y for x,y in zip(s,a)) for _,_,s,a in values)
                records.append((ep, len(values), sum(s == a for _,_,s,a in values), len(values)*14, scalar_matches, len(blob), digest))
        assert {r[0] for r in records} == set(episodes)
        with (ROOT/"per_episode.csv").open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["episode_index","frames","identical_frames","scalar_pairs","identical_scalar_pairs","source_bytes","sha256"])
            writer.writerows(records)
        if not source_zip.exists():
            with zipfile.ZipFile(source_zip, "w", compression=zipfile.ZIP_DEFLATED) as output:
                for path in local:
                    entry = zipfile.ZipInfo(path.name, date_time=(2026,12,3,0,0,0))
                    entry.compress_type = zipfile.ZIP_DEFLATED
                    output.writestr(entry,path.read_bytes())
        print("episodes, frames, identical frames, scalar pairs, identical scalar pairs, bytes",
              len(records), *(sum(r[i] for r in records) for i in range(1,6)))

if __name__ == "__main__":
    main()
