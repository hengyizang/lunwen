# Dump the structure of an Excel file (read-only, VBA never run). Usage: python -I peek_xlsx.py <file> [sheet ...]
import sys

import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
path = sys.argv[1]
want = sys.argv[2:]
wb = openpyxl.load_workbook(path, read_only=True, data_only=True, keep_vba=False)
print("sheets:", wb.sheetnames)
for name in (want or wb.sheetnames[:3]):
    ws = wb[name]
    print("\n=== %s (max_row %s, max_col %s)" % (name, ws.max_row, ws.max_column))
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        vals = ["" if v is None else str(v)[:18] for v in row]
        while vals and vals[-1] == "":
            vals.pop()
        if vals:
            print(i + 1, " | ".join(vals))
        if i > 60:
            print("...")
            break
