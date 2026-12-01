"""Join the two pinned AeroZoo publisher tables, preserving failed runs."""
import csv
import json
from pathlib import Path
from urllib.request import urlopen

BASE = "https://huggingface.co/datasets/nvidia/AeroZoo/raw/fea76ae5250207202d9ed348c7fc4e3a06adf515/"


def load(name):
    with urlopen(BASE + name, timeout=90) as response:
        return json.load(response)


def main():
    designs = load("splits/cases.json")["cases"]
    outcomes = load("release-v1.3.json")["cases"]
    cases = [row for row in designs if row["split"] != "mascots"]
    assert len(cases) == 4360 and {row["case_id"] for row in cases} == set(outcomes)
    path = Path(__file__).with_name("benchmark_cases.csv")
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["case_id","geometry_bank","enclosure_family","boundary_profile","body_layout","reynolds_range_low","reynolds_range_high","geometry_sha256","planned_split","solver_status","mean_flow_quality"])
        for row in cases:
            result = outcomes[row["case_id"]]
            low, high = row["reynolds_decade"]
            writer.writerow([row["case_id"], row["bank"], row["family"], row["profile"],
                             row["body_layout"], format(low, ".15g"), format(high, ".15g"),
                             row["source_geometry_sha256"], row["split"], result["status"],
                             result.get("solution_quality")])


if __name__ == "__main__":
    main()
