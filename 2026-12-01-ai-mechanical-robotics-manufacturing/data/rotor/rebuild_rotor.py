"""Rebuild R2 cleaned features from the verified Mendeley Data v2 file."""
import argparse
import csv
import gzip
import hashlib
import io
import math
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE_URL = "https://data.mendeley.com/public-files/datasets/76vvhmstdt/files/2ec8a60d-e225-4f64-ba7c-c2b4d0ffc363/file_downloaded"
SOURCE_SHA256 = "ea254c7eec17eaf0dd3b55b051bfd87d40dc12b9afd5a82714db3fba27751bcc"
EXPECTED_ROWS = 3810
WIDTH = 36


def build(data, output):
    digest = hashlib.sha256(data).hexdigest()
    if digest != SOURCE_SHA256:
        raise ValueError(f"Source SHA-256 mismatch: {digest}")
    rows = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""))
    clean = io.StringIO(newline="")
    writer = csv.writer(clean, lineterminator="\n")
    writer.writerow(["source_row"] + [f"feature_{i:02}" for i in range(1, WIDTH + 1)])
    count = 0
    for row in rows:
        if not row:
            continue
        if len(row) != WIDTH or any(not math.isfinite(float(value)) for value in row):
            raise ValueError(f"Invalid feature row after {count} valid rows")
        count += 1
        writer.writerow([count, *row])
    if count != EXPECTED_ROWS:
        raise ValueError(f"Expected {EXPECTED_ROWS} rows, found {count}")
    with output.open("wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0, compresslevel=9) as target:
            target.write(clean.getvalue().encode("utf-8"))
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Optional copy of the original CSV")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("rotor_R2_features.csv.gz"))
    args = parser.parse_args()
    if args.source is None:
        with urlopen(Request(SOURCE_URL, headers={"User-Agent": "Research-dataset-reproduction/1.0"}), timeout=90) as response:
            data = response.read()
    else:
        data = args.source.read_bytes()
    print(f"{build(data, args.output)} feature rows written to {args.output}")


if __name__ == "__main__":
    main()
