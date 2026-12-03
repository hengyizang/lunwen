#!/usr/bin/env python3
"""Check the official metadata snapshots used for core-index corrections."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SRC = ROOT / "correction_sources"


def main() -> None:
    crossref = json.loads((SRC / "crossref_FAIA251482.json").read_text())["message"]
    assert crossref["DOI"].lower() == "10.3233/faia251482"
    assert crossref["published"]["date-parts"][0] == [2025, 10, 21]
    assert crossref["issued"]["date-parts"][0] == [2025, 10, 21]

    full = json.loads((SRC / "zenodo_21450701.json").read_text())
    assert full["metadata"]["license"]["id"] == "cc-by-4.0"
    assert [(f["key"], f["size"]) for f in full["files"]] == [
        ("PMSM_Zenodo_public_archive_clean_20260720.zip", 874043891)
    ]

    fatigue = json.loads((SRC / "zenodo_24485312.json").read_text())
    files = {f["key"]: f["size"] for f in fatigue["files"]}
    assert files == {
        "zenodo_fatigue_LOMO_v2.0.0.zip": 3637607,
        "zenodo_fatigue_LOMO_v2.0.0_network_jobs.zip": 23575576,
    }
    assert sum(files.values()) == 27213183

    arxiv = (SRC / "arxiv_2609.18776.xml").read_text()
    assert "TRACER: Adaptive Multi-Robot Social Navigation via Joint Human-Response" in arxiv
    assert "Interaction-Aware Replanning" in arxiv

    mendeley = (SRC / "mendeley_z26spf23z4.html").read_text()
    assert "Published:<!-- --> <span>23 November 2026" in mendeley
    assert "10.17632/z26spf23z4.1" in mendeley

    print("PASS: P80/P83/D103/D105/D106 metadata corrections verified")


if __name__ == "__main__":
    main()
