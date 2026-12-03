# -*- coding: utf-8 -*-
"""Write a 30-job test manifest (every job kind, incl. one refit with its 24 inner
deps and its reuse source) into <test_root>/manifests/. Usage: make_test_manifest.py ROOT"""
import glob
import json
import os
import sys

src = r"C:\runs\ijf_rev\manifests"
root = sys.argv[1]
want = {"lomo.released.hybrid.m00.k0", "rand.audited.cnn.strain.s0", "rand.audited.gru.all.s0",
        "loso.audited.hybrid.src0.k0", "refit.audited.cnnbigru.m05.k0", "lomo.audited.cnnbigru.m05.k0"}
jobs = []
for f in sorted(glob.glob(os.path.join(src, "*.jsonl"))):
    for l in open(f, encoding="utf-8"):
        j = json.loads(l)
        if j["id"] in want:
            jobs.append(j)
refit = [j for j in jobs if j["kind"] == "refit"][0]
deps = set(refit["deps"])
for f in sorted(glob.glob(os.path.join(src, "*.jsonl"))):
    for l in open(f, encoding="utf-8"):
        j = json.loads(l)
        if j["id"] in deps:
            jobs.append(j)
# priority: put the refit last so its deps are computed first
jobs.sort(key=lambda j: (j["kind"] == "refit", j["kind"] == "inner"))
os.makedirs(os.path.join(root, "manifests"), exist_ok=True)
with open(os.path.join(root, "manifests", "00_test.jsonl"), "w", encoding="utf-8") as fh:
    for j in jobs:
        fh.write(json.dumps(j, sort_keys=True) + "\n")
print("test manifest: %d jobs" % len(jobs))
