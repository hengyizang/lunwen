#!/usr/bin/env python3
"""Materialize the fixed MA-Bench episode-0 representative subset."""

from __future__ import annotations

import csv
import hashlib
import shutil
from pathlib import Path


REVISION = "998f29cb2ec39904c07f9f3e6bdc9d928ee454e4"
BASE = f"https://huggingface.co/datasets/EmbodiedCity/MA-Bench/resolve/{REVISION}"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "_full_h5"
    output = here / "representative"
    tasks = sorted(path.name for path in (source / "tasks").iterdir() if path.is_dir())
    records = []
    for task in tasks:
        instruction_source = here / "raw" / "instructions" / f"{task}.json"
        instruction_target = output / "tasks" / task / "instructions.json"
        instruction_target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(instruction_source, instruction_target)
        records.append((instruction_target, f"{BASE}/tasks/{task}/instructions.json", "task instructions"))
        for agent in ("agent_a", "agent_b"):
            rel = Path("tasks") / task / "episode0" / agent / "trajectory.h5"
            target = output / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / rel, target)
            records.append((target, f"{BASE}/{rel.as_posix()}", "original HDF5 trajectory"))

    with (output / "source_manifest.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["local_path", "source_url", "upstream_revision", "bytes", "sha256", "content"])
        for target, url, content in records:
            writer.writerow(
                [target.relative_to(here).as_posix(), url, REVISION, target.stat().st_size, sha256(target), content]
            )


if __name__ == "__main__":
    main()
