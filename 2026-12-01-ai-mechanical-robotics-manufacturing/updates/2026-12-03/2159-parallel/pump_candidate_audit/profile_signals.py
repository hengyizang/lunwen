#!/usr/bin/env python3
"""Profile asynchronous channel pairs and emit a normalized CC-BY sample."""

from __future__ import annotations

import csv
import hashlib
import json
import statistics
import zipfile
from collections import deque
from pathlib import Path

from audit_zip import ZIP_PATH, OUT_DIR, classify

CHANNELS = [
    ("inlet_pressure", "MPa", 100),
    ("control_port_pressure", "MPa", 2000),
    ("drain_pressure", "MPa", 100),
    ("output_pressure", "MPa", 1000),
    ("x_vibration", "g", 1000),
    ("y_vibration", "g", 1000),
    ("z_vibration", "g", 1000),
    ("output_flow", "L/min", 100),
    ("drain_flow", "L/min", 100),
    ("speed", "rev/min", 10),
    ("torque", "Nm", 10),
]


def fnum(s: str):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def main() -> None:
    profiles = []
    samples = []
    with zipfile.ZipFile(ZIP_PATH) as zf:
        for info in zf.infolist():
            if info.is_dir() or not info.filename.lower().endswith(".csv"):
                continue
            state, run = classify(info.filename)
            chan = []
            for name, paper_unit, paper_hz in CHANNELS:
                chan.append({
                    "canonical_channel": name,
                    "paper_unit": paper_unit,
                    "paper_sampling_hz": paper_hz,
                    "count": 0,
                    "time_only": 0,
                    "value_only": 0,
                    "first": [],
                    "last": deque(maxlen=3),
                    "deltas": [],
                    "prev_t": None,
                    "negative_or_zero_deltas": 0,
                })
            with zf.open(info) as raw:
                text = (line.decode("utf-8-sig", errors="replace") for line in raw)
                reader = csv.reader(text)
                header = next(reader)
                for pair_idx, ch in enumerate(chan):
                    ch["raw_time_header"] = header[2 * pair_idx]
                    ch["raw_value_header"] = header[2 * pair_idx + 1]
                for source_row, row in enumerate(reader, start=2):
                    if len(row) < 22:
                        row += [""] * (22 - len(row))
                    for pair_idx, ch in enumerate(chan):
                        ts, val = row[2 * pair_idx].strip(), row[2 * pair_idx + 1].strip()
                        if ts and val:
                            ch["count"] += 1
                            rec = (source_row, ts, val)
                            if len(ch["first"]) < 3:
                                ch["first"].append(rec)
                            ch["last"].append(rec)
                            t = fnum(ts)
                            if t is not None and ch["prev_t"] is not None:
                                d = t - ch["prev_t"]
                                if d <= 0:
                                    ch["negative_or_zero_deltas"] += 1
                                elif len(ch["deltas"]) < 1000:
                                    ch["deltas"].append(d)
                            if t is not None:
                                ch["prev_t"] = t
                        elif ts:
                            ch["time_only"] += 1
                        elif val:
                            ch["value_only"] += 1
            for ch in chan:
                first = ch.pop("first")
                last = list(ch.pop("last"))
                deltas = ch.pop("deltas")
                ch.pop("prev_t")
                median_delta = statistics.median(deltas) if deltas else None
                inferred_hz = 1.0 / median_delta if median_delta else None
                ch.update({
                    "source_entry": info.filename,
                    "state": state,
                    "run": run,
                    "first_time": first[0][1] if first else None,
                    "last_time": last[-1][1] if last else None,
                    "duration_seconds_from_time": (
                        fnum(last[-1][1]) - fnum(first[0][1])
                        if first and last and fnum(first[0][1]) is not None and fnum(last[-1][1]) is not None
                        else None
                    ),
                    "median_positive_time_step_first_1000": median_delta,
                    "inferred_sampling_hz_first_1000": inferred_hz,
                })
                profiles.append(ch)
                for position, records in (("head", first), ("tail", last)):
                    for source_row, ts, val in records:
                        samples.append({
                            "source_entry": info.filename,
                            "state": state,
                            "run": run,
                            "canonical_channel": ch["canonical_channel"],
                            "paper_unit": ch["paper_unit"],
                            "raw_time_header": ch["raw_time_header"],
                            "raw_value_header": ch["raw_value_header"],
                            "position": position,
                            "source_row_number": source_row,
                            "time": ts,
                            "value": val,
                        })

    fields = [
        "source_entry", "state", "run", "canonical_channel", "raw_time_header", "raw_value_header",
        "paper_unit", "paper_sampling_hz", "count", "time_only", "value_only", "first_time", "last_time",
        "duration_seconds_from_time", "median_positive_time_step_first_1000",
        "inferred_sampling_hz_first_1000", "negative_or_zero_deltas",
    ]
    with (OUT_DIR / "signal_profile.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(profiles)
    sample_fields = [
        "source_entry", "state", "run", "canonical_channel", "paper_unit", "raw_time_header",
        "raw_value_header", "position", "source_row_number", "time", "value",
    ]
    with (OUT_DIR / "representative_subset_long.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=sample_fields)
        w.writeheader()
        w.writerows(samples)
    print(json.dumps({"profiles": len(profiles), "representative_rows": len(samples)}, indent=2))


if __name__ == "__main__":
    main()
