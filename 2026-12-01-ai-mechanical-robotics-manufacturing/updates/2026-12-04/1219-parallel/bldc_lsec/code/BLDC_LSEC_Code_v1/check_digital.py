"""Inspect one BLDC-LSEC digital export using the supplied streaming C++ scanner."""
import argparse
import csv
from datetime import datetime, timezone
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

FIELDS='rows malformed backwards first_utc_ns last_utc_ns rows_in_window hall_edges gate_edges nfault_low_markers median_sync_period_us median_sync_high_us changed_mask any_high_mask all_high_mask whole_file_changed_mask'.split()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run',type=Path)
    parser.add_argument('scanner',type=Path,help='Compiled logic_audit executable')
    args=parser.parse_args()
    with (args.run/'msp.csv').open(newline='',encoding='utf-8-sig') as stream:
        rows=list(csv.DictReader(stream))
    start=datetime.fromisoformat(rows[0]['capture_start_utc'])
    offset=start-datetime(1970,1,1,tzinfo=timezone.utc)
    epoch_ns=((offset.days*86400+offset.seconds)*1000000+offset.microseconds)*1000
    lo,hi=[epoch_ns+int(r['timestamp_us'])*1000 for r in [rows[0],rows[-1]]]
    with tempfile.TemporaryDirectory() as scratch:
        raw=Path(scratch)/'digital.csv'
        with gzip.open(args.run/'digital.csv.gz','rb') as inp, raw.open('wb') as out:
            shutil.copyfileobj(inp,out,2**20)
        result=subprocess.run([str(args.scanner.resolve()),str(raw),str(lo),str(hi)],check=True,text=True,capture_output=True)
    vals=result.stdout.split()
    if len(vals)!=len(FIELDS):raise ValueError('Unexpected scanner output')
    stats={k:(float(v) if k.startswith('median') else int(v)) for k,v in zip(FIELDS,vals)}
    print(json.dumps(stats,indent=2))
    if stats['malformed'] or stats['backwards'] or not stats['rows_in_window']:raise SystemExit(1)
if __name__=='__main__':
    main()
