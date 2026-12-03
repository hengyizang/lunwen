"""Shared I/O and cooperative progress for the local research pipeline."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import math
import os
from pathlib import Path
import re
import subprocess
import threading
import time

VERSION = "2.0.0"


class StageError(RuntimeError):
    pass


class PausedError(RuntimeError):
    pass


class StopRequested(RuntimeError):
    pass


def json_safe(value):
    if isinstance(value, dict):
        return {str(k): json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(v) for v in value]
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, (dt.datetime, dt.date)):
        return value.isoformat()
    if hasattr(value, "tolist"):
        return json_safe(value.tolist())
    if hasattr(value, "item"):
        return json_safe(value.item())
    if isinstance(value, float) and not math.isfinite(value):
        return None
    return value


def atomic_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(json_safe(obj), ensure_ascii=False, indent=2, default=str, allow_nan=False), encoding="utf-8")
    os.replace(tmp, path)
    return path


def load_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (FileNotFoundError, ValueError):
        return {} if default is None else default


def write_frame(df, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.stem + ".tmp" + path.suffix)
    if path.suffix.lower() in {".csv", ".tsv"}:
        df.to_csv(tmp, index=False, encoding="utf-8-sig", sep="\t" if path.suffix == ".tsv" else ",")
    elif path.suffix.lower() == ".gpkg":
        df.to_file(tmp, driver="GPKG")
    else:
        df.to_parquet(tmp, index=False)
    os.replace(tmp, path)
    return path


def read_frame(path, **kwargs):
    path = Path(path)
    import pandas as pd
    if path.suffix.lower() in {".csv", ".tsv"}:
        return pd.read_csv(path, sep="\t" if path.suffix == ".tsv" else ",", **kwargs)
    if path.suffix.lower() == ".gpkg":
        import geopandas as gpd
        return gpd.read_file(path, **kwargs)
    import pyarrow.parquet as pq
    metadata = pq.read_schema(path).metadata or {}
    if b"geo" in metadata:
        import geopandas as gpd
        return gpd.read_parquet(path, **kwargs)
    return pd.read_parquet(path, **kwargs)


def write_csv(rows, path, fieldnames=None):
    if hasattr(rows, "to_csv"):
        return write_frame(rows, path)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = list(rows)
    fields = fieldnames or list(dict.fromkeys(k for r in rows for k in r))
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(json_safe(v), ensure_ascii=False) if isinstance(v, (dict, list, tuple)) else json_safe(v) for k, v in row.items()})
    os.replace(tmp, path)
    return path


def safe_path(root, relative):
    root = Path(root).resolve()
    rel = str(relative).replace("\\", "/")
    if re.match(r"^[A-Za-z]:", rel):
        target = Path(relative).resolve()
    else:
        target = (root / rel).resolve()
    if target != root and root not in target.parents:
        raise StageError("文件路径超出项目目录：" + str(relative))
    return target


def require_files(ctx, paths):
    resolved = [safe_path(ctx.out, p) for p in paths]
    absent = [str(p.relative_to(ctx.out)) for p in resolved if not p.exists()]
    if absent:
        raise StageError("请先完成前置步骤，缺少：" + "；".join(absent[:10]))
    return resolved


def source_file(ctx, group, pattern=None):
    """Find only beneath this project's downloaded raw/metadata tree."""
    choices = []
    for base in (ctx.root / "raw", ctx.root / "metadata"):
        if not base.exists():
            continue
        for folder in base.glob(group + "*"):
            if folder.is_file():
                continue
            choices.extend(p for p in folder.rglob(pattern or "*") if p.is_file() and not p.name.endswith((".part", ".download.json")))
    if not choices:
        raise StageError(f"未找到 {group} 的 {pattern or '数据文件'}。")
    return sorted(choices)[0]


def file_digest(path, algorithm="sha256", ctx=None):
    h = hashlib.new(algorithm)
    with Path(path).open("rb") as f:
        while chunk := f.read(8 * 1024 * 1024):
            if ctx:
                ctx.checkpoint()
            h.update(chunk)
    return h.hexdigest()


def run_process(ctx, args, cwd=None, env=None, log_file=None):
    """Run an argument array (never shell text) with cooperative stop and progress."""
    flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    process_env = os.environ.copy()
    if env:
        process_env.update({str(k): str(v) for k, v in env.items()})
    output_lines = []
    with subprocess.Popen([str(x) for x in args], cwd=cwd, env=process_env,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          encoding="utf-8", errors="replace", text=True,
                          creationflags=flags, bufsize=1) as proc:
        import queue
        lines = queue.Queue()
        def reader():
            for line in proc.stdout:
                lines.put(line.rstrip())
            lines.put(None)
        threading.Thread(target=reader, daemon=True).start()
        ended = False
        try:
            while not ended or proc.poll() is None:
                ctx.checkpoint()
                try:
                    line = lines.get(timeout=.15)
                except queue.Empty:
                    continue
                if line is None:
                    ended = True
                elif line:
                    output_lines.append(line)
                    if len(output_lines) > 2000:
                        output_lines.pop(0)
                    ctx.log(line[-1600:])
                    match = re.search(r"(?:^|\s)(\d{1,3})%", line)
                    if match:
                        ctx.update(progress=min(99.9, float(match.group(1))), message=line[-180:])
            code = proc.wait()
        except BaseException:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
            raise
    result = "\n".join(output_lines)
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        Path(log_file).write_text(result, encoding="utf-8")
    if code:
        raise StageError(f"处理程序退出码 {code}：" + result[-1600:])
    return result


def utc_now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def balanced_take(frame, n, group_cols, seed=20261119):
    """Deterministic proportional round-robin without duplicated rows."""
    import numpy as np
    if len(frame) <= n:
        return frame.copy()
    rng = np.random.default_rng(seed)
    groups = [rng.permutation(g.index.to_numpy()).tolist() for _, g in frame.groupby(group_cols, dropna=False, sort=True)]
    selected = []
    while groups and len(selected) < n:
        remaining = []
        for group in groups:
            if group and len(selected) < n:
                selected.append(group.pop())
            if group:
                remaining.append(group)
        groups = remaining
    return frame.loc[selected].copy()
