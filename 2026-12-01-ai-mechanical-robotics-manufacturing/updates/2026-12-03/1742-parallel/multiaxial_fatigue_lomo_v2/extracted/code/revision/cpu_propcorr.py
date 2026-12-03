# -*- coding: utf-8 -*-
"""Corrected-properties arm (data/propcorr, option C 2026-11-04), tabular part: work/A1_propcorr/analysis with
the v4 scripts (lane_cpu.make_workdir), then 01_tabular_gap.py and 07_ablation.py, exactly as the audited arm.
Deterministic; rerun from the start after an interruption. Run with the Anaconda v4 python."""
import sys
import lane_cpu as L

d = L.make_workdir("A1_propcorr", "propcorr")
for s in ("01_tabular_gap.py", "07_ablation.py"):
    L.say("propcorr: %s start" % s)
    L.run_script(d, s, "cpu_A1_propcorr_%s.log" % s.split(".")[0])
    L.say("propcorr: %s done" % s)
print("ok", d)
