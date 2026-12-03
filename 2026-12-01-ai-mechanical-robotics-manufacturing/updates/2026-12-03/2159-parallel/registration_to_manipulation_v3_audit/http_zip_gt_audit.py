#!/usr/bin/env python3
import binascii
import concurrent.futures
import io
import json
import struct
import urllib.request
import zipfile
import zlib
from collections import Counter, defaultdict

URL = "https://zenodo.org/api/records/24756507/files/Dataset.zip/content"


def request_range(start, end, timeout=120):
    req = urllib.request.Request(URL, headers={"Range": f"bytes={start}-{end}"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        data = response.read()
    expected = end - start + 1
    if len(data) != expected:
        raise IOError((start, end, len(data), expected))
    return data


class HTTPRangeFile(io.RawIOBase):
    def __init__(self):
        req = urllib.request.Request(URL, method="HEAD")
        with urllib.request.urlopen(req, timeout=60) as response:
            self.size = int(response.headers["Content-Length"])
        self.pos = 0

    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos

    def seek(self, offset, whence=io.SEEK_SET):
        if whence == io.SEEK_SET: self.pos = offset
        elif whence == io.SEEK_CUR: self.pos += offset
        elif whence == io.SEEK_END: self.pos = self.size + offset
        else: raise ValueError(whence)
        return self.pos

    def read(self, size=-1):
        if self.pos >= self.size: return b""
        if size is None or size < 0: size = self.size - self.pos
        end = min(self.size - 1, self.pos + size - 1)
        data = request_range(self.pos, end)
        self.pos += len(data)
        return data


def read_member(info):
    header = request_range(info.header_offset, info.header_offset + 29)
    fields = struct.unpack("<IHHHHHIIIHH", header)
    if fields[0] != 0x04034B50:
        raise ValueError((info.filename, hex(fields[0])))
    name_len, extra_len = fields[-2:]
    start = info.header_offset + 30 + name_len + extra_len
    raw = request_range(start, start + info.compress_size - 1)
    if info.compress_type == zipfile.ZIP_STORED:
        data = raw
    elif info.compress_type == zipfile.ZIP_DEFLATED:
        data = zlib.decompress(raw, -15)
    else:
        raise ValueError((info.filename, info.compress_type))
    if len(data) != info.file_size or (binascii.crc32(data) & 0xFFFFFFFF) != info.CRC:
        raise IOError((info.filename, len(data), info.file_size))
    return info.filename, json.loads(data)


def walk(obj, prefix=""):
    if isinstance(obj, dict):
        for key, value in obj.items():
            path = f"{prefix}.{key}" if prefix else key
            if not isinstance(value, (dict, list)):
                yield path, value
            yield from walk(value, path)
    elif isinstance(obj, list):
        for idx, value in enumerate(obj):
            yield from walk(value, f"{prefix}[{idx}]")


def main():
    remote = HTTPRangeFile()
    with zipfile.ZipFile(remote) as archive:
        infos = archive.infolist()
        targets = [
            x for x in infos
            if "/results/ground_truth/" in x.filename and x.filename.endswith("trial_results.json")
        ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
        records = list(pool.map(read_member, targets))
    scalars = defaultdict(Counter)
    rows = []
    for name, obj in records:
        parts = name.split("/")
        rows.append({
            "object_id": obj.get("object_id"),
            "dof": parts[4],
            "grasp_success": obj.get("grasp_success"),
            "placement_success": obj.get("placement_success"),
            "failure_reason": obj.get("failure_reason"),
            "placement_translation_error_mm": obj.get("placement_translation_error_mm"),
            "placement_rotation_error_deg": obj.get("placement_rotation_error_deg"),
            "name": name,
        })
        for path, value in walk(obj):
            low = path.lower()
            if any(k in low for k in ("success", "status", "outcome", "completed")):
                scalars[path][json.dumps(value, sort_keys=True)] += 1
    out = {
        "remote_size": remote.size,
        "members": len(infos),
        "gt_trials": len(records),
        "scalars": {key: dict(value) for key, value in scalars.items()},
        "rows": rows,
        "first": records[0] if records else None,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
