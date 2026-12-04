#!/usr/bin/env python3
"""Write a deterministic inventory of the official raw.zip without extracting it."""
import csv, zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
with zipfile.ZipFile(HERE/"raw.zip") as z, (HERE/"raw_file_inventory.csv").open("w",encoding="utf-8",newline="") as f:
    w=csv.writer(f); w.writerow(["path","uncompressed_bytes","crc32_hex"])
    for i in sorted(z.infolist(),key=lambda x:x.filename):
        if not i.is_dir(): w.writerow([i.filename,i.file_size,f"{i.CRC:08x}"])
print("wrote raw inventory")
