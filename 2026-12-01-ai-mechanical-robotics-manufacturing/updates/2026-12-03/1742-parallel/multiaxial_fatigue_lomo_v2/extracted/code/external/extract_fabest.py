# E9: extract the 42CrMo4 +QT per-test data from the FABEST workbook (read-only; VBA never run).
# Usage: python -I extract_fabest.py <FAB_v20261023.xlsm> <out_dir>
import csv
import os
import sys

import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
src, out_dir = sys.argv[1], sys.argv[2]
SHEETS = ["FAB060", "FAB062", "FAB064", "FAB065", "FAB070", "FAB072", "FAB074", "FAB075"]
wb = openpyxl.load_workbook(src, read_only=True, data_only=True, keep_vba=False)
rows_out = []
for sh in SHEETS:
    ws = wb[sh]
    grid = [list(r) for r in ws.iter_rows(min_row=1, max_row=20, values_only=True)]
    hdr1, hdr2, hdr3 = grid[0], grid[1], grid[2]
    # locate columns from the headers
    c_id = hdr1.index("point ID")
    chans = [i for i, v in enumerate(hdr1) if isinstance(v, str) and v.startswith("load channel")]
    c_cyc = hdr1.index("number of cycles")
    c_stat = [i for i, v in enumerate(hdr1) if isinstance(v, str) and v.startswith("finished")][0]
    c_com = hdr1.index("comments") if "comments" in hdr1 else None
    kinds = [hdr2[c] for c in chans]                      # 'tension-compression' / 'torsion'
    assert hdr3[c_cyc] == "till END" and hdr3[c_cyc + 1] == "till break", (sh, hdr3)
    for r in grid[3:]:
        pid = r[c_id]
        if not pid or not str(pid).startswith(sh + "_"):
            break
        rec = dict(sheet=sh, test_id=str(pid), n_end=r[c_cyc], n_break=r[c_cyc + 1],
                   status=r[c_stat], comment=(r[c_com] if c_com is not None else None))
        rec.update(sig_a=0.0, sig_m=0.0, tau_a=0.0, tau_m=0.0, phase_deg=0.0, freq_hz=None)
        for c, k in zip(chans, kinds):
            amp, mean, f, ph = r[c], r[c + 1], r[c + 2], r[c + 3]
            if k.startswith("tension"):
                rec["sig_a"], rec["sig_m"] = amp, mean
            elif k.startswith("torsion"):
                rec["tau_a"], rec["tau_m"] = amp, mean
                rec["phase_deg"] = ph
            else:
                raise ValueError((sh, k))
            rec["freq_hz"] = f
        rows_out.append(rec)
os.makedirs(out_dir, exist_ok=True)
cols = ["sheet", "test_id", "sig_a", "sig_m", "tau_a", "tau_m", "phase_deg", "freq_hz", "n_end", "n_break",
        "status", "comment"]
with open(os.path.join(out_dir, "42CrMo4_FABEST_raw.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    for rec in rows_out:
        w.writerow(rec)
for rec in rows_out:
    print("%-7s %-16s sa %8s sm %4s ta %10s tm %4s ph %4s f %4s Nend %10s Nbrk %10s %-11s %s" % (
        rec["sheet"], rec["test_id"], rec["sig_a"], rec["sig_m"], str(rec["tau_a"])[:9], rec["tau_m"],
        rec["phase_deg"], rec["freq_hz"], rec["n_end"], rec["n_break"], rec["status"], rec["comment"]))
print("rows:", len(rows_out))
# properties and context
for name in ("READ ME", "Tensile test"):
    ws = wb[name]
    print("\n===", name)
    for i, row in enumerate(ws.iter_rows(values_only=True)):
        vals = ["" if v is None else str(v)[:60] for v in row]
        while vals and vals[-1] == "":
            vals.pop()
        if vals:
            print(i + 1, " | ".join(vals))
        if i > 45:
            break
