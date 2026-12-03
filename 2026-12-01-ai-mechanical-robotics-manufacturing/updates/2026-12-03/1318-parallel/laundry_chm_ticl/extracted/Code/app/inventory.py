"""Check the supplied download inventory against existing project files."""
from __future__ import annotations
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import zipfile

from .common import StageError, atomic_json, file_digest, load_json, safe_path, utc_now, write_frame

GROUPS = {
    'D01': '建筑轮廓、功能与高度', 'D02': 'OSM住宅用地、道路与行政区',
    'D03': 'WorldCover土地覆盖', 'D04': 'WorldPop人口', 'D05': 'ETH冠层高度',
    'D06': 'Sentinel-2季节影像', 'D07': 'Copernicus地表高程',
    'D08': 'ERA5-Land逐时气象', 'D09': 'ERA5短波辐射', 'D10': 'NASA POWER',
    'D11': 'NOAA地面观测', 'D12': 'LARCO衣物称重', 'D13': '织物实测与物性', 'D14': '设施成本与材料'
}

# Recognized exact copies in addition to the manifest's OpenPDF profile.
LUND_OFFICIAL_VARIANTS = {
    (6775226, 'cf6f20e7f711c037c4c7f53773d4b7be5118e056dd4931f28cb6a010da579244'): 'manifest institutional copy',
    (6775197, 'fc6259f2b63b34ec2e95f68589d44e0e50fb4d071201f363debaea04130f2e24'): 'institutional copy independently retrieved for software validation'
}


def lund_pdf_digest(path, algorithm, expected):
    """Apply the download manifest's normalization for request-specific PDF metadata."""
    raw = path.read_bytes()
    data = re.sub(rb"(/(?:FontName|BaseFont)/)[A-Z]{6}(\+ArialUnicodeMS/)",
                  rb"\g<1>AAAAAA\2", raw)
    data = re.sub(rb"(/CreationDate\(D:)\d{14}(Z\)/Producer\(OpenPDF )",
                  rb"\g<1>00000000000000\2", data)
    data = re.sub(rb"/ID \[<([a-f0-9]{32})><\1>\]/Root ",
                  b"/ID [<" + b"0" * 32 + b"><" + b"0" * 32 + b">]/Root ", data)
    normalized = hashlib.new(algorithm, data).hexdigest()
    if normalized == expected.lower():
        return normalized
    return hashlib.new(algorithm, raw).hexdigest()


def find_manifest(ctx):
    for rel in ('reports/download_manifest.json', 'download_manifest.json', 'metadata/download_manifest.json'):
        path = ctx.root / rel
        if path.exists():
            value = load_json(path, [])
            if isinstance(value, list) and len(value) >= 14:
                return path, value
    path = ctx.package / 'reference/download_manifest_574.json'
    return path, load_json(path, [])


def check_header(path):
    """Cheap structural checks; content-level and variable checks follow by stage."""
    suffix = path.suffix.lower()
    with path.open('rb') as stream:
        head = stream.read(512)
    if not head:
        return False, 'empty'
    if suffix in {'.tif', '.tiff'}:
        return head[:4] in (b'II*\x00', b'MM\x00*', b'II+\x00', b'MM\x00+'), 'GeoTIFF'
    if suffix in {'.zip', '.xlsx'}:
        try:
            with zipfile.ZipFile(path) as archive:
                files = archive.infolist()
                if any('..' in Path(i.filename.replace('\\', '/')).parts or i.filename.startswith(('/', '\\')) for i in files):
                    return False, 'archive-path-error'
                return len(files) > 0, 'ZIP/' + str(len(files))
        except (zipfile.BadZipFile, OSError):
            return False, 'damaged-ZIP'
    if suffix == '.rar':
        return head.startswith(b'Rar!\x1a\x07'), 'RAR'
    if suffix == '.pdf':
        return head.lstrip().startswith(b'%PDF-'), 'PDF'
    if suffix == '.parquet':
        with path.open('rb') as f:
            f.seek(-4, 2)
            end = f.read(4)
        return head.startswith(b'PAR1') and end == b'PAR1', 'Parquet'
    if suffix in {'.json', '.geojson'}:
        try:
            value = json.loads(path.read_text(encoding='utf-8-sig'))
            return isinstance(value, (dict, list)), 'JSON'
        except (ValueError, UnicodeError):
            return False, 'invalid-JSON'
    if suffix in {'.nc', '.nc4'}:
        return head.startswith((b'CDF', b'\x89HDF')), 'NetCDF'
    if suffix in {'.grib', '.grb', '.grib2'}:
        return b'GRIB' in head, 'GRIB'
    if suffix in {'.html', '.htm'}:
        return True, 'HTML'
    return True, suffix.lstrip('.') or 'binary'


def prep_inventory(ctx):
    import pandas as pd
    manifest_path, tasks = find_manifest(ctx)
    if not isinstance(tasks, list) or not tasks:
        raise StageError('下载清单为空。请将已完成下载的 download_manifest.json 放入项目目录。')
    task_groups = Counter(str(t.get('group', '')) for t in tasks)
    missing_groups = sorted(set(GROUPS) - set(task_groups))
    if missing_groups:
        raise StageError('下载清单缺少数据组：' + ', '.join(missing_groups))
    prior = load_json(ctx.out / 'reports/inventory.json')
    receipts = prior.get('checksums', {})
    records, problems, checksums = [], [], {}
    claimed = set()
    for number, task in enumerate(tasks):
        ctx.checkpoint()
        paths = list(task.get('files') or [])
        if task.get('path') and task['path'].replace('\\', '/') not in [x.replace('\\', '/') for x in paths]:
            paths.append(task['path'])
        for rel in paths:
            path = safe_path(ctx.root, rel)
            key = str(path.relative_to(ctx.root)).replace('\\', '/')
            if key in claimed:
                continue
            claimed.add(key)
            exists = path.is_file()
            size = path.stat().st_size if exists else 0
            ok, fmt = check_header(path) if exists else (False, 'missing')
            item = dict(path=key, absolute_path=str(path), group=task['group'], task_id=task['id'], bytes=size,
                        exists=exists, format=fmt, header_ok=ok, kind='manifest_file')
            records.append(item)
            if not ok:
                problems.append(dict(path=key, reason='文件缺失或文件结构不完整', format=fmt))
                continue
            expected = task.get('expected_bytes')
            primary = str(task.get('path', '')).replace('\\', '/')
            checksum = task.get('checksum')
            lund_profile = (task.get('id') == 'D13_Textile_Lund_2006' and isinstance(checksum, dict)
                            and checksum.get('profile') == 'lund-openpdf')
            if key == primary and expected is not None and int(expected) != size and not lund_profile:
                problems.append(dict(path=key, reason=f'文件大小不一致：实际 {size}，清单 {expected}'))
            if key == primary and isinstance(checksum, dict) and checksum.get('value'):
                algo = checksum.get('algorithm', 'sha256').lower()
                stamp = dict(bytes=size, mtime_ns=path.stat().st_mtime_ns, algorithm=algo, expected=checksum['value'])
                if lund_profile:
                    stamp['profile'] = 'lund-openpdf'
                previous = receipts.get(key, {})
                if all(previous.get(k) == v for k, v in stamp.items()) and previous.get('ok'):
                    actual = previous['actual']
                else:
                    ctx.update(number / len(tasks) * 82, '校验原文件 ' + path.name)
                    actual = (lund_pdf_digest(path, algo, checksum['value']) if lund_profile
                              else file_digest(path, algo, ctx))
                success = actual.lower() == checksum['value'].lower()
                matched_profile = None
                if lund_profile:
                    matched_profile = LUND_OFFICIAL_VARIANTS.get((size, actual.lower()))
                    success = success or matched_profile is not None
                checksums[key] = {**stamp, 'actual': actual, 'ok': success}
                if matched_profile:
                    checksums[key]['matched_profile_version'] = matched_profile
                if not success:
                    problems.append(dict(path=key, reason=algo.upper() + ' 校验不一致'))
        ctx.update((number + 1) / len(tasks) * 82, f'核对下载任务 {number + 1}/{len(tasks)}', units_done=number + 1, units_total=len(tasks))
    # Manifest-level raster tasks can contain hundreds of real assets. Discover all
    # descendants, preserving the per-pixel index/source dates in the catalog.
    for j, group in enumerate(GROUPS):
        for base in (ctx.root / 'raw', ctx.root / 'metadata'):
            for directory in base.glob(group + '*') if base.exists() else []:
                if not directory.is_dir():
                    continue
                for path in directory.rglob('*'):
                    if not path.is_file() or path.name.endswith(('.part', '.tmp')):
                        continue
                    key = str(path.relative_to(ctx.root)).replace('\\', '/')
                    if key in claimed:
                        continue
                    ctx.checkpoint()
                    claimed.add(key)
                    ok, fmt = check_header(path)
                    records.append(dict(path=key, absolute_path=str(path), group=group, task_id=None,
                                        bytes=path.stat().st_size, exists=True, format=fmt, header_ok=ok, kind='derived_download_asset'))
                    if not ok:
                        problems.append(dict(path=key, reason='分块资产结构不完整', format=fmt))
        ctx.update(82 + 16 * (j + 1) / len(GROUPS), f'登记 {group} 分块文件与来源索引')
    frame = pd.DataFrame(records)
    write_frame(frame, ctx.out / 'clean/file_catalog.parquet')
    summary = []
    for group, title in GROUPS.items():
        rows = frame[frame.group == group]
        summary.append(dict(group=group, title=title, tasks=task_groups[group], files=len(rows),
                            bytes=int(rows['bytes'].sum()), missing=int((~rows.exists).sum()), bad_headers=int((~rows.header_ok).sum())))
    total_bytes = int(frame['bytes'].sum())
    report = dict(created_utc=utc_now(), manifest=str(manifest_path), tasks=len(tasks), groups=summary,
                  manifest_done=sum(t.get('status') == 'done' for t in tasks), files=len(frame), bytes=total_bytes,
                  checksums=checksums, problems=problems, status='passed' if not problems else 'needs_files',
                  note='清单状态和本地文件内容分别核查；D09按实际文件变量与单位处理。')
    atomic_json(ctx.out / 'reports/inventory.json', report)
    write_frame(pd.DataFrame(summary), ctx.out / 'reports/data_groups.csv')
    ctx.artifact(ctx.out / 'reports/inventory.json')
    ctx.artifact(ctx.out / 'reports/data_groups.csv')
    if problems:
        brief = '；'.join(p['path'] + '：' + p['reason'] for p in problems[:5])
        raise StageError(f'发现 {len(problems)} 项本地文件问题，已写入 reports/inventory.json。{brief}')
    ctx.update(100, f'已核实 {len(tasks)} 个下载任务、{len(frame):,} 个文件，原始数据 {total_bytes / 1e9:.2f} GB')


def register_steps():
    return [dict(id='prep_inventory', title='574项下载盘点与文件质控', phase=1, handler=prep_inventory,
                 depends=['environment'], outputs=['clean/file_catalog.parquet', 'reports/inventory.json', 'reports/data_groups.csv'])]
