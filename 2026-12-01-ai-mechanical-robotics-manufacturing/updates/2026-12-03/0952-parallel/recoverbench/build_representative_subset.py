#!/usr/bin/env python3
"""Extract one untouched RecoverBench evaluation scene per task and degree."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import shutil
import tarfile
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "raw" / "eval_data.tar"
DESTINATION = ROOT / "representative_scenes"


def main() -> None:
    if DESTINATION.exists():
        shutil.rmtree(DESTINATION)
    DESTINATION.mkdir()
    selected: dict[tuple[str, str], tuple[str, dict[str, object]]] = {}
    manifest: list[dict[str, object]] = []
    with tarfile.open(ARCHIVE) as archive:
        members = {member.name: member for member in archive.getmembers()}
        for name in sorted(members):
            if not name.endswith(".json"):
                continue
            npz_name = str(Path(name).with_suffix(".npz"))
            if npz_name not in members:
                continue
            metadata = json.load(archive.extractfile(members[name]))
            key = (metadata["env_fingerprint"]["env_args"]["env_name"], metadata["labels"]["degree"])
            selected.setdefault(key, (name, metadata))
        assert len(selected) == 12
        for (task, degree), (json_name, metadata) in sorted(selected.items()):
            npz_name = str(Path(json_name).with_suffix(".npz"))
            json_bytes = archive.extractfile(members[json_name]).read()
            npz_bytes = archive.extractfile(members[npz_name]).read()
            with np.load(io.BytesIO(npz_bytes), allow_pickle=False) as arrays:
                fields = "|".join(sorted(arrays.files))
                post_state_length = int(np.asarray(arrays["post_sim_state"]).size)
            for source_name, content in ((json_name, json_bytes), (npz_name, npz_bytes)):
                output_name = f"{task}__{degree}__{Path(source_name).name}"
                (DESTINATION / output_name).write_bytes(content)
                manifest.append(
                    {
                        "task": task,
                        "degree": degree,
                        "scene_id": metadata["scene_id"],
                        "error_name": metadata["labels"]["error_name"],
                        "source_member": source_name,
                        "output_file": output_name,
                        "bytes": len(content),
                        "sha256": hashlib.sha256(content).hexdigest(),
                        "npz_fields": fields if source_name.endswith(".npz") else "",
                        "post_state_length": post_state_length if source_name.endswith(".npz") else "",
                    }
                )
    with (DESTINATION / "manifest.csv").open("w", newline="", encoding="utf-8") as destination:
        writer = csv.DictWriter(destination, fieldnames=list(manifest[0]))
        writer.writeheader()
        writer.writerows(manifest)
    print(f"Extracted {len(selected)} scenes as {len(manifest)} untouched files")


if __name__ == "__main__":
    main()
