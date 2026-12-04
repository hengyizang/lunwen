"""Compare mean shaft speed from signed encoder travel with single-channel Hall periodicity."""
import argparse
import csv
import gzip
import json
import statistics
import sys
from collections import deque
from datetime import datetime
from pathlib import Path

WINDOWS = ((25, 38), (55, 95), (105, 119))

def hall_rises(folder, start):
    """Keep Hall B rises bounded on both sides by levels lasting over 400 microseconds."""
    archive = folder / 'digital.csv.gz'
    stream = gzip.open(archive, 'rt', encoding='utf-8-sig', newline='') if archive.exists() else (
        folder / 'digital.csv').open(encoding='utf-8-sig', newline='')
    edges = deque(maxlen=3)
    rises = []
    with stream:
        reader = csv.reader(stream)
        header = next(reader)
        hall = header.index('Hall Sensor B')
        time = header.index('Time [s]')
        previous = next(reader)[hall]
        for row in reader:
            level = row[hall]
            if level == previous:
                continue
            previous = level
            stamp = row[time]
            dt = datetime.fromisoformat(stamp)
            # ISO parser resolves microseconds. Recover sub-microsecond digits if present.
            fraction = stamp.partition('.')[2].split('+')[0].split('-')[0].rstrip('Z')
            extra_ns = int((fraction+'000000000')[6:9])
            elapsed = (dt - start).total_seconds() + extra_ns * 1e-9
            edges.append((elapsed, level))
            if len(edges) == 3:
                (left, _), (mid, state), (right, _) = edges
                if state == '1' and mid-left > .0004 and right-mid > .0004:
                    rises.append(mid)
    return rises

def compare(folder):
    meta = json.loads((folder/'run.json').read_text(encoding='utf-8-sig'))
    rises = hall_rises(folder, datetime.fromisoformat(meta['scheduled_start_utc']))
    with (folder/'f280.csv').open(encoding='utf-8-sig', newline='') as stream:
        packets = list(csv.DictReader(stream))
    for start, stop in WINDOWS:
        group = [p for p in packets if start <= float(p['host_elapsed_s']) < stop]
        periods = [b-a for a,b in zip(rises, rises[1:]) if start <= a < b < stop and .004 < b-a < .15]
        if len(group) < 2 or not periods:
            raise ValueError(f'Insufficient rotation data in {folder} for [{start}, {stop})')
        first, last = group[0], group[-1]
        counts = (int(last['encoder_count_unwrapped']) - int(first['encoder_count_unwrapped']) + 2**31) % 2**32 - 2**31
        seconds = (int(last['ms']) - int(first['ms'])) % 2**32 / 1000
        if seconds <= 0:
            raise ValueError(f'Invalid encoder device time in {folder}')
        yield [meta['run_id'], start, stop, len(group), len(periods), round(60*counts/(4000*seconds), 2),
               round(60/(3*statistics.median(periods)), 2)]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('runs', type=Path, nargs='+', help='Steadily rotating release run directories')
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(['run_id','window_start_s','window_stop_s','encoder_packets','hall_periods',
                     'encoder_travel_rpm','hall_b_speed_magnitude_rpm'])
    for folder in args.runs:
        writer.writerows(compare(folder))

if __name__ == '__main__':
    main()
