import io
import json
import pathlib
import urllib.request
import zipfile


class RangeReader(io.RawIOBase):
    def __init__(self, url: str, size: int):
        self.url = url
        self.size = size
        self.pos = 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=io.SEEK_SET):
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        else:
            raise ValueError(whence)
        return self.pos

    def read(self, n=-1):
        if self.pos >= self.size:
            return b""
        end = self.size - 1 if n is None or n < 0 else min(self.size - 1, self.pos + n - 1)
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
        with urllib.request.urlopen(req) as response:
            data = response.read()
        self.pos += len(data)
        return data


meta = json.loads(pathlib.Path("zenodo_19336329.json").read_text())
item = next(file for file in meta["files"] if file["key"] == "dev_valveEmu.zip")
reader = RangeReader(item["links"]["self"], item["size"])
with zipfile.ZipFile(reader) as archive:
    members = archive.infolist()
    wav = next(member for member in members if member.filename.lower().endswith(".wav"))
    target = pathlib.Path("dcase2026_representative") / pathlib.Path(wav.filename).name
    target.parent.mkdir(exist_ok=True)
    target.write_bytes(archive.read(wav))
    inventory = [
        {"path": member.filename, "bytes": member.file_size, "compressed_bytes": member.compress_size}
        for member in members
    ]
    pathlib.Path("dcase2026_valve_inventory.json").write_text(json.dumps(inventory, indent=2))
    pathlib.Path("dcase2026_extraction.json").write_text(
        json.dumps(
            {
                "source_record": "https://zenodo.org/records/19336329",
                "source_file": item["key"],
                "source_bytes": item["size"],
                "source_checksum": item["checksum"],
                "member": wav.filename,
                "member_bytes": wav.file_size,
                "local_file": str(target),
            },
            indent=2,
        )
    )
