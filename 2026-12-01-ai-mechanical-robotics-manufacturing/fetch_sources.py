"""Fetch a publisher file identified in this snapshot. Python 3 standard library."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent


def manifest():
    sources = {}
    with (ROOT / "papers" / "papers.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["pdf_url"]:
                key = row["paper_id"]
                sources[key] = (row["pdf_url"], key + ".pdf", None, None)
    with (ROOT / "verified_downloads.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            sources[row["dataset_id"]] = (row["url"], row["filename"], int(row["bytes"]), row["sha256"])
    return sources


def fetch(source, folder):
    url, filename, size, expected = source
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / filename
    if target.exists():
        raise FileExistsError(f"Output already exists: {target}")
    temporary = None
    try:
        request = Request(url, headers={"User-Agent": "research-snapshot/2026-12-01"})
        with urlopen(request, timeout=90) as response, NamedTemporaryFile(dir=folder, delete=False) as out:
            temporary = Path(out.name)
            digest = hashlib.sha256()
            total = 0
            for chunk in iter(lambda: response.read(1024 * 1024), b""):
                out.write(chunk)
                digest.update(chunk)
                total += len(chunk)
        if size is not None and (total != size or digest.hexdigest() != expected):
            raise ValueError("File size or SHA-256 differs from the publisher manifest")
        if target.suffix == ".pdf":
            with temporary.open("rb") as reader:
                if b"%PDF-" not in reader.read(1024):
                    raise ValueError("The publisher did not return a PDF; consult its landing page")
        os.link(temporary, target)
        print(target, total, digest.hexdigest())
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main():
    available = manifest()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", choices=sorted(available), nargs="+")
    parser.add_argument("--out", type=Path, default=Path("downloads"))
    args = parser.parse_args()
    for item in args.id:
        fetch(available[item], args.out)


if __name__ == "__main__":
    main()
