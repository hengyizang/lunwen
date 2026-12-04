#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python scripts/make_tables.py
python scripts/make_figures.py
python scripts/r1_make_tables.py
python scripts/r1_make_figures.py
python scripts/audit.py
echo "== cached reproduction complete: manuscript/tables_R1.json, manuscript/figs_R1/, manuscript/numbers_map.csv =="
