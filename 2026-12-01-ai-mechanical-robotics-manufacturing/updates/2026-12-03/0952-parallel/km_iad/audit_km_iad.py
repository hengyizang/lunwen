#!/usr/bin/env python3
"""Audit the KM-IAD ZIP without loading the 2.8 GB archive into memory."""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import zipfile
from pathlib import Path


EXPECTED_SIZE = 2_789_764_159
EXPECTED_MD5 = "1972b1a5e0bd74db68cc442a40ed0501"


def digest(path: Path, algorithm: str) -> str:
    checksum = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    parser.add_argument("--out", type=Path, default=Path("rebuilt"))
    parser.add_argument("--extract-masks", action="store_true")
    parser.add_argument("--skip-full-digest", action="store_true")
    args = parser.parse_args()

    if args.archive.stat().st_size != EXPECTED_SIZE:
        raise ValueError("unexpected archive size")
    if not args.skip_full_digest and digest(args.archive, "md5") != EXPECTED_MD5:
        raise ValueError("Zenodo MD5 mismatch")

    args.out.mkdir(parents=True, exist_ok=True)
    inventory = []
    summary = collections.Counter()
    uncompressed = collections.Counter()
    identities: dict[tuple[int, int], list[str]] = collections.defaultdict(list)

    with zipfile.ZipFile(args.archive) as archive:
        for member in archive.infolist():
            if member.is_dir():
                continue
            parts = member.filename.split("/")
            product = parts[0]
            split = parts[1] if len(parts) > 1 else ""
            defect = parts[2] if len(parts) > 2 else ""
            summary[(product, split, defect)] += 1
            uncompressed[(product, split, defect)] += member.file_size
            inventory.append(
                {
                    "path": member.filename,
                    "uncompressed_bytes": member.file_size,
                    "compressed_bytes": member.compress_size,
                    "crc32": f"{member.CRC:08x}",
                    "compression": member.compress_type,
                }
            )
            if split in {"train", "test"}:
                identities[(member.file_size, member.CRC)].append(member.filename)
            if args.extract_masks and split == "ground_truth":
                archive.extract(member, args.out / "masks")

        license_text = archive.read("license.txt").decode("utf-8")

    with (args.out / "file_inventory.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=inventory[0].keys())
        writer.writeheader()
        writer.writerows(inventory)

    summary_rows = [
        {
            "product": product,
            "split": split,
            "defect": defect,
            "files": count,
            "uncompressed_bytes": uncompressed[(product, split, defect)],
        }
        for (product, split, defect), count in sorted(summary.items())
    ]
    with (args.out / "summary_by_class.csv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=summary_rows[0].keys())
        writer.writeheader()
        writer.writerows(summary_rows)

    images = [row for row in inventory if row["path"].lower().endswith(".png")]
    train = [row for row in images if "/train/" in row["path"]]
    test = [row for row in images if "/test/" in row["path"]]
    masks = [row for row in images if "/ground_truth/" in row["path"]]
    anomalies = [row for row in test if "/test/good/" not in row["path"]]
    exact_duplicate_groups = [paths for paths in identities.values() if len(paths) > 1]

    audit = {
        "archive_bytes": args.archive.stat().st_size,
        "archive_md5_verified": not args.skip_full_digest,
        "products": len({row["path"].split("/")[0] for row in images}),
        "train_good_images": len(train),
        "test_good_images": len(test) - len(anomalies),
        "test_anomaly_images": len(anomalies),
        "total_product_images": len(train) + len(test),
        "pixel_masks": len(masks),
        "exact_train_or_test_duplicate_groups_by_size_and_crc32": len(exact_duplicate_groups),
        "license_text": license_text.strip(),
    }
    (args.out / "audit.json").write_text(json.dumps(audit, indent=2) + "\n")

    assert audit["products"] == 13
    assert audit["train_good_images"] == 1_603
    assert audit["test_good_images"] == 288
    assert audit["test_anomaly_images"] == audit["pixel_masks"] == 493
    assert audit["total_product_images"] == 2_384
    assert not exact_duplicate_groups

    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
