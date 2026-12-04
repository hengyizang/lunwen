"""The study data, read straight from the SQL dump.

This is the only code the notebooks share besides config.yaml. It does three things and no
science: it identifies the dump (sha256), it lists the recordings (the cohort table), and it
returns the telemetry frames of every recording as a table in time order. Windows, splits,
models, thresholds and statistics live in the notebooks.

    import sys; sys.path.insert(0, "scripts")   # from playbooks/; the notebooks do this in their setup cell
    import dataset
    rec = dataset.recordings()          # one row per primary recording (cohort table)
    frames = dataset.frames()           # {recording_id: DataFrame(ts, <channels>...)}
    fp = dataset.fingerprint()          # {"sql_sha256": ..., "sql_size": ..., "n_recordings": N}

No database, no cache: the dump is parsed on every call (about 25 s for frames()). Set
STUDY2_RECORDINGS=<dir> to read per-recording parquet files written by materialise() instead.
"""
from __future__ import annotations

import hashlib
import io
import os
import re
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.csv as pacsv
import yaml

ROOT = Path(__file__).resolve().parents[2]            # playbooks/scripts/dataset.py -> the folder holding playbooks/ and dataset/
CFG = yaml.safe_load((ROOT / "playbooks" / "config.yaml").read_text(encoding="utf-8"))
SQL = ROOT / CFG["study"]["input"]

_COPY = re.compile(rb"\nCOPY public\.(\w+) \(([^)]*)\) FROM stdin;\n")
_scan_cache: dict | None = None


# One pass over the dump: content hash plus the byte offset of every COPY block.
def _scan() -> dict:
    global _scan_cache
    if _scan_cache and _scan_cache["size"] == SQL.stat().st_size and _scan_cache["mtime"] == SQL.stat().st_mtime:
        return _scan_cache
    h = hashlib.sha256()
    blocks: dict[str, dict] = {}
    chunk = 64 * 1024 * 1024
    with SQL.open("rb") as fh:
        base, carry = 0, b""
        while True:
            buf = fh.read(chunk)
            if not buf:
                break
            h.update(buf)
            data = carry + buf
            for m in _COPY.finditer(data):
                start = base - len(carry) + m.start()
                blocks[m.group(1).decode()] = {
                    "columns": [c.strip() for c in m.group(2).decode().split(",")],
                    "payload_start": start + len(m.group(0)),
                }
            carry = data[-4096:]
            base += len(buf)
    _scan_cache = {"sha256": h.hexdigest(), "size": SQL.stat().st_size, "mtime": SQL.stat().st_mtime, "blocks": blocks}
    return _scan_cache


def sql_sha256() -> str:
    return _scan()["sha256"]


def fingerprint() -> dict:
    """What every result block records as its input identity."""
    s = _scan()
    return {"sql_sha256": s["sha256"], "sql_size": s["size"], "n_recordings": int(len(recordings()))}


def _rows(table: str) -> list[dict]:
    s = _scan()
    b = s["blocks"][table]
    cols = b["columns"]
    out = []
    with SQL.open("rb") as fh:
        fh.seek(b["payload_start"])
        for raw in fh:
            line = raw.decode("utf-8", errors="replace")
            if line.rstrip("\n") == "\\.":
                break
            parts = line.rstrip("\n").split("\t")
            out.append({c: (None if v == "\\N" else v) for c, v in zip(cols, parts)})
    return out


def _ts(value: str | None) -> pd.Timestamp | None:
    if value is None:
        return None
    t = pd.Timestamp(value)
    return t.tz_convert("UTC") if t.tzinfo else t.tz_localize("UTC")


def recordings() -> pd.DataFrame:
    """The cohort table: one row per primary recording with frames, sorted by recording id."""
    users = {u["id"]: u for u in _rows("users")}
    sessions = {s["id"]: s for s in _rows("sessions")}
    rows = []
    for r in _rows("recordings"):
        if int(r.get("data_frames_count") or 0) <= 0 or (r.get("dataset_tier") or "") != "primary":
            continue
        u = users.get(r["user_id"], {})
        s = sessions.get(r["session_id"], {})
        started, ended = _ts(r["started_at"]), _ts(r.get("ended_at"))
        rows.append({
            "recording_id": int(r["id"]),
            "user_id": str(r["user_id"]),
            "user_name": (u.get("study_participant_code") or str(r["user_id"])).strip(),
            "day": int(r["day_number"]),
            "task": r.get("task_name"),
            "n_frames": int(r["data_frames_count"]),
            "record_rate_ms": int(s.get("record_rate_ms") or 20),
            "session_id": int(r["session_id"]),
            "started_at": started.isoformat() if started is not None else None,
            "ended_at": ended.isoformat() if ended is not None else None,
            "duration_s": (ended - started).total_seconds() if started is not None and ended is not None else None,
        })
    return pd.DataFrame(rows).sort_values("recording_id").reset_index(drop=True)


def describe(rec: pd.DataFrame) -> pd.DataFrame:
    """Recordings per operator and day, with the frame total; the first thing a notebook prints."""
    t = rec.pivot_table(index="user_name", columns="day", values="recording_id", aggfunc="count", fill_value=0)
    t.columns = [f"D{c}" for c in t.columns]
    t["recordings"] = t.sum(axis=1)
    t["frames"] = rec.groupby("user_name")["n_frames"].sum()
    t["hours"] = (rec.groupby("user_name")["duration_s"].sum() / 3600).round(2)
    return t


def all_channels() -> list[str]:
    """Every channel any preset in config.yaml uses, in first-seen order."""
    seen: list[str] = []
    for p in CFG["presets"].values():
        for c in p["channels"]:
            if c not in seen:
                seen.append(c)
    for a, b, _ in CFG["residual_pairs"]:
        for c in (a, b):
            if c not in seen:
                seen.append(c)
    return seen


class _Range(io.RawIOBase):
    def __init__(self, path: Path, start: int, end: int) -> None:
        self._fh = path.open("rb")
        self._fh.seek(start)
        self._left = end - start

    def readable(self) -> bool:
        return True

    def readinto(self, b) -> int:
        if self._left <= 0:
            return 0
        data = self._fh.read(min(len(b), self._left))
        b[: len(data)] = data
        self._left -= len(data)
        return len(data)

    def close(self) -> None:
        self._fh.close()
        super().close()


def _data_frames_range() -> tuple[list[str], int, int]:
    s = _scan()
    b = s["blocks"]["data_frames"]
    # The payload ends at the "\." line just before the next COPY block.
    nxt = min(v["payload_start"] for v in s["blocks"].values() if v["payload_start"] > b["payload_start"])
    with SQL.open("rb") as fh:
        fh.seek(max(b["payload_start"], nxt - 65536))
        tail = fh.read(nxt - max(b["payload_start"], nxt - 65536))
    idx = tail.rfind(b"\n\\.\n")
    if idx < 0:
        raise ValueError("COPY terminator of data_frames not found")
    end = max(b["payload_start"], nxt - 65536) + idx + 1
    return b["columns"], b["payload_start"], end


def frames(channels: list[str] | None = None, verbose: bool = True) -> dict[int, pd.DataFrame]:
    """Telemetry frames per recording, rows in time order, one DataFrame per recording.

    Columns: ts (epoch ms), day, task, user_id, user_name, then the requested channels
    (default: every channel any preset uses). Frames outside a recording's start and end time
    are dropped, as are recordings without frames.
    """
    rec = recordings()
    if os.environ.get("STUDY2_RECORDINGS"):
        return _frames_from_parquet(Path(os.environ["STUDY2_RECORDINGS"]), rec, channels)
    channels = list(channels or all_channels())
    cols, start, end = _data_frames_range()
    missing = [c for c in channels if c not in cols]
    if missing:
        raise ValueError(f"channels not in the dump: {missing}")
    wanted = ["id", "session_id", "created_at"] + channels
    types = {c: pa.float64() for c in channels}
    types.update({"id": pa.int64(), "session_id": pa.int64(), "created_at": pa.string()})
    table = pacsv.read_csv(
        pa.PythonFile(_Range(SQL, start, end), mode="r"),
        read_options=pacsv.ReadOptions(column_names=cols, block_size=64 * 1024 * 1024),
        parse_options=pacsv.ParseOptions(delimiter="\t", quote_char=False, escape_char=False, double_quote=False),
        convert_options=pacsv.ConvertOptions(null_values=["\\N"], strings_can_be_null=True, column_types=types, include_columns=wanted),
    )
    df = table.to_pandas()
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True, format="ISO8601").dt.as_unit("ns")
    # epoch milliseconds, rounded to nearest, from nanoseconds; the unit is forced because pandas may
    # otherwise parse these strings at microsecond resolution and the row order would then be lost
    df["ts"] = ((df["created_at"].astype("int64") + 500_000) // 1_000_000).astype("int64")
    if not (1.0e12 < df["ts"].min() and df["ts"].max() < 4.0e12):
        raise RuntimeError("ts is not in epoch milliseconds; refusing to continue")
    out: dict[int, pd.DataFrame] = {}
    by_session = {sid: g for sid, g in df.groupby("session_id", sort=False)}
    for r in rec.itertuples(index=False):
        g = by_session.get(r.session_id)
        if g is None:
            continue
        m = g["created_at"] >= pd.Timestamp(r.started_at)
        if r.ended_at:
            m &= g["created_at"] <= pd.Timestamp(r.ended_at)
        d = g[m].sort_values("created_at", kind="stable").sort_values("ts", kind="stable").reset_index(drop=True)
        if not len(d):
            continue
        d = d[["ts"] + channels].copy()
        d.insert(1, "day", r.day)
        d.insert(2, "task", r.task)
        d.insert(3, "user_id", r.user_id)
        d.insert(4, "user_name", r.user_name)
        out[int(r.recording_id)] = d
    if verbose:
        print(f"frames: {len(out)} recordings, {sum(len(v) for v in out.values()):,} rows, {len(channels)} channels")
    return out


def _frames_from_parquet(folder: Path, rec: pd.DataFrame, channels: list[str] | None) -> dict[int, pd.DataFrame]:
    channels = list(channels or all_channels())
    out = {}
    for r in rec.itertuples(index=False):
        p = folder / f"rec_{r.recording_id}.parquet"
        if not p.is_file():
            continue
        d = pd.read_parquet(p).sort_values("ts").reset_index(drop=True)
        d = d[["ts"] + [c for c in channels if c in d.columns]].copy()
        d.insert(1, "day", r.day); d.insert(2, "task", r.task); d.insert(3, "user_id", r.user_id); d.insert(4, "user_name", r.user_name)
        out[int(r.recording_id)] = d
    return out


def materialise(folder: Path | None = None) -> Path:
    """Optional: write one parquet per recording so frames() can skip parsing the dump.

    The folder is a derived copy of the dump, nothing more; point STUDY2_RECORDINGS at it.
    """
    folder = Path(folder or ROOT / "recordings")
    folder.mkdir(parents=True, exist_ok=True)
    for rid, d in frames(all_channels(), verbose=False).items():
        d.to_parquet(folder / f"rec_{rid}.parquet", index=False)
    return folder


if __name__ == "__main__":
    import time
    t0 = time.time()
    r = recordings()
    print(f"{len(r)} recordings, {r['user_name'].nunique()} operators, {r['n_frames'].sum():,} frames; sha256 {sql_sha256()[:12]}  ({time.time() - t0:.1f} s)")
    print(describe(r))
    t0 = time.time()
    f = frames()
    print(f"frames in {time.time() - t0:.1f} s")
