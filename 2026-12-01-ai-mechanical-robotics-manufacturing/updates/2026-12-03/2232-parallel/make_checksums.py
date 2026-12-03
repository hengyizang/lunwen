#!/usr/bin/env python3
from hashlib import sha256
from pathlib import Path


batch = Path(__file__).resolve().parent
project = batch.parents[2]
packages = [
    "xai_llm_fault_diagnosis",
    "today_rotating_machinery_audit",
    "predist",
    "channel_identity_fault_diag",
    "wind_turbine_fault_cause",
    "smaw",
    "physiomniduplex_bench",
]


def digest(path: Path) -> str:
    h = sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_manifest(root: Path) -> None:
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.name != "SHA256SUMS")
    with (root / "SHA256SUMS").open("w", encoding="utf-8", newline="\n") as handle:
        for path in files:
            handle.write(f"{digest(path)}  {path.relative_to(root).as_posix()}\n")


for name in packages:
    write_manifest(batch / name)
write_manifest(batch)

root_manifest = project / "SHA256SUMS"
files = sorted(p for p in project.rglob("*") if p.is_file() and p != root_manifest)
with root_manifest.open("w", encoding="utf-8", newline="\n") as handle:
    for path in files:
        handle.write(f"{digest(path)}  {path.relative_to(project).as_posix()}\n")
