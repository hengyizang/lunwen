#!/usr/bin/env python3
"""Extract one complete RCT press exposed by the authors' public project page."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RAW_HTML = ROOT / "rct_project.html"
OUT = ROOT / "representative"
BASE = "https://faerber-lab.github.io/RCT/static/data/material_0701420"


def download(url: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return
    with urllib.request.urlopen(url) as response:
        path.write_bytes(response.read())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    html = RAW_HTML.read_text(encoding="utf-8")
    match = re.search(r"var DATA = (\{.*?\});\s*var DATA_BASE", html, re.S)
    if not match:
        raise RuntimeError("Could not locate the author's embedded press metadata")
    data = json.loads(match.group(1))
    press = data["1"]["1"]
    if len(press["z"]) != 16 or len(press["f"]) != 16:
        raise RuntimeError("Unexpected representative-press length")

    download(f"{BASE}/vision/material_image.webp", OUT / "material_image.webp")
    download(f"{BASE}/frame/sensor_1.webp", OUT / "rest_sensor_1.webp")
    for index in range(16):
        download(
            f"{BASE}/tactile_data/position_1/sensor_1/frame_{index:02d}.webp",
            OUT / "contact_frames" / f"frame_{index:02d}.webp",
        )

    with (OUT / "press_metadata.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "material_id",
                "position",
                "sensor",
                "contact_frame",
                "robot_height_mm",
                "indentation_from_first_contact_mm",
                "force_fz_author_units",
                "source_url",
            ],
        )
        writer.writeheader()
        initial_z = press["z"][0]
        for index, (z_value, force_value) in enumerate(zip(press["z"], press["f"])):
            writer.writerow(
                {
                    "material_id": "material_0701420",
                    "position": 1,
                    "sensor": 1,
                    "contact_frame": index,
                    "robot_height_mm": z_value,
                    "indentation_from_first_contact_mm": round(abs(initial_z - z_value), 10),
                    "force_fz_author_units": force_value,
                    "source_url": f"{BASE}/tactile_data/position_1/sensor_1/frame_{index:02d}.webp",
                }
            )

    manifest = []
    for path in sorted(
        p for p in OUT.rglob("*") if p.is_file() and p.name != "SHA256SUMS"
    ):
        manifest.append(f"{sha256(path)}  {path.relative_to(OUT).as_posix()}")
    (OUT / "SHA256SUMS").write_text("\n".join(manifest) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
