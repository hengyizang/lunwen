"""Check the published file manifest or reproduce a measurement archive from Local Captures."""
import argparse
import csv
import gzip
import hashlib
import json
import shutil
from pathlib import Path
from tempfile import NamedTemporaryFile

def table(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,strict=True))

def inside(root, relative):
    path=(root/relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f'Path outside dataset: {relative}')
    return path

def digest(stream):
    return hashlib.file_digest(stream,'sha256').hexdigest()

def restore(target, record, original):
    # Write a new archive, then verify. A previously distributed gzip may use a different zlib version.
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent,delete=False) as tmp:
        temporary=Path(tmp.name)
    try:
        with original.open('rb') as source, temporary.open('wb') as output:
            if target.suffix=='.gz':
                with gzip.GzipFile(filename='',mode='wb',fileobj=output,compresslevel=1,mtime=0) as zipped:
                    shutil.copyfileobj(source,zipped,2**20)
            else:
                shutil.copyfileobj(source,output,2**20)
        opener=gzip.open if target.suffix=='.gz' else open
        with opener(temporary,'rb') as data:
            if digest(data)!=record['source_sha256']:
                raise ValueError(f'Changed input: {original}')
        if target.exists(): raise FileExistsError(target)
        temporary.rename(target)
    finally:
        temporary.unlink(missing_ok=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('dataset',type=Path,help='Published folder containing file_manifest.csv')
    p.add_argument('--decoded',action='store_true',help='Also verify the original digital CSV bytes')
    p.add_argument('--run-id',help='Only the named run')
    p.add_argument('--recreate',type=Path,metavar='CAPTURE_ROOT',help='Recreate selected measurement files from the original local captures')
    p.add_argument('--output',type=Path,help='New directory required with --recreate')
    a=p.parse_args()
    if bool(a.recreate)!=bool(a.output):p.error('Use --recreate and --output together.')
    if a.output and a.output.exists():p.error('A new output directory is required.')
    ledger=table(a.dataset/'selection.csv')
    records=table(a.dataset/'run_index.csv')
    manifest=table(a.dataset/'file_manifest.csv')
    selected={(r['campaign'],r['condition'],r['repeat']):r for r in ledger if r['included']=='1'}
    if len(records)!=len(selected) or len({r['run_id'] for r in records})!=len(records):
        raise ValueError('Index identities or selection counts disagree.')
    paths={}
    for r in records:
        key=(r['campaign'],r['condition'],r['repeat'])
        source=selected[key]['source_directory']
        for name in ['run.json','msp.csv','f280.csv','digital.csv.gz']+(['pi.csv'] if r['campaign']=='PI_Controller' else []):
            paths[r['relative_directory']+'/'+name]=(r['run_id'],r['source_digital_sha256'],source+'/'+name.removesuffix('.gz'))
    if set(paths)!={r['path'] for r in manifest} or len(paths)!=len(manifest):
        raise ValueError('Manifest and run index disagree.')
    if a.run_id and a.run_id not in {r['run_id'] for r in records}:p.error('Unknown run ID')
    n=0
    for item in manifest:
        rel=item['path']; run_id, digital_sha, local=paths[rel]
        if a.run_id and run_id!=a.run_id:continue
        if rel.endswith('.gz') and item['source_sha256']!=digital_sha:raise ValueError(f'Index digest mismatch: {rel}')
        if a.recreate:
            restore(inside(a.output,rel),item,inside(a.recreate,local))
        else:
            f=inside(a.dataset,rel)
            if f.stat().st_size!=int(item['bytes']):raise ValueError(f'Length mismatch: {rel}')
            with f.open('rb') as stream:
                if digest(stream)!=item['sha256']:raise ValueError(f'SHA-256 mismatch: {rel}')
            if a.decoded and f.suffix=='.gz':
                with gzip.open(f,'rb') as stream:
                    if digest(stream)!=item['source_sha256']:raise ValueError(f'Decoded SHA-256 mismatch: {rel}')
        n+=1
    print(f'{n} measurement files verified.')
if __name__=='__main__':
    main()
