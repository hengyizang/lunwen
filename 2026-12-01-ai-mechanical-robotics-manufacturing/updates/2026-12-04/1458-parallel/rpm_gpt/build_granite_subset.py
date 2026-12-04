#!/usr/bin/env python3
from __future__ import annotations
import argparse,csv
from pathlib import Path
from openpyxl import load_workbook
FILES={"GR025_wat-sat_measurements.xlsx":("GR025","water",100.0),"GR550_gly-sat_measurements.xlsx":("GR550","glycerol",400.0),"GR550_wat-sat_measurements.xlsx":("GR550","water",400.0),"GR800_gly-sat_measurements.xlsx":("GR800","glycerol",400.0),"GR800_wat-sat_measurements.xlsx":("GR800","water",400.0)}
FIELDS=["source_doi","source_file","specimen","fluid","condition_sheet","pc_reported","pax_reported","frequency_hz","e_att_area","e_fft_reported","e_att_fft","nu_fft","nu_att_fft"]
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("source_dir",type=Path); ap.add_argument("output",type=Path); a=ap.parse_args(); rows=[]
    for fn,(spec,fluid,upper) in FILES.items():
        for ws in load_workbook(a.source_dir/fn,read_only=True,data_only=True).worksheets:
            vals=ws.iter_rows(values_only=True); header=[str(x) for x in next(vals)]
            for vr in vals:
                raw=dict(zip(header,vr))
                if raw.get("freq") is None or float(raw["freq"])>upper*1.01: continue
                rows.append({"source_doi":"10.5281/zenodo.14182650","source_file":fn,"specimen":spec,"fluid":fluid,"condition_sheet":ws.title,"pc_reported":raw.get("Pc"),"pax_reported":raw.get("Pax"),"frequency_hz":raw.get("freq"),"e_att_area":raw.get("E_att_area"),"e_fft_reported":raw.get("E_fft"),"e_att_fft":raw.get("E_att_fft"),"nu_fft":raw.get("nu_fft"),"nu_att_fft":raw.get("nu_att_fft")})
    with a.output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(f"wrote {len(rows)} rows from {len(FILES)} files and 18 sheets")
if __name__=="__main__": main()
