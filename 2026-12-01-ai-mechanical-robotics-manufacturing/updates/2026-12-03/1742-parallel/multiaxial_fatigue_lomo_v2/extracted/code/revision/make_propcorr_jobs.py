# -*- coding: utf-8 -*-
"""GPU jobs for the corrected-properties headline arm (data/propcorr; option C, 2026-11-04). Exact copies of the
audited jobs with only the data variant and the id changed:
  lomo.propcorr.<arch>.mXX.k0-5   480  (headline ens3 = k0-k2; seed spread = all 6)
  rand.propcorr.<arch>.all.s0-2    12  (Table 3 random split, four deep architectures)
  loso.propcorr.<arch>.srcN.k0-2   18  (E5 deep LOSO)
Writes manifests/91_propcorr.jsonl (atomic). The never-run nu-only list 90_nucorr_headline.jsonl is superseded and
must not sit in manifests/ (the worker reads every *.jsonl there).
"""
import json
import os

ROOT = r"C:\runs\ijf_rev"
MAN = os.path.join(ROOT, "manifests")
assert not os.path.exists(os.path.join(MAN, "90_nucorr_headline.jsonl")), "move the superseded 90_ manifest first"


def read(name):
    return [json.loads(l) for l in open(os.path.join(MAN, name), encoding="utf-8")]


existing = set()
for f in os.listdir(MAN):
    if f.endswith(".jsonl") and not f.startswith("91_"):
        existing |= {j["id"] for j in read(f)}
out = []
for src, keep in (("20_e1_audited.jsonl", lambda j: j["kind"] == "lomo" and j["member"] in (0, 1, 2)),
                  ("25_seedrep.jsonl", lambda j: j["variant"] == "audited" and j["member"] in (3, 4, 5)),
                  ("30_rand.jsonl", lambda j: j["variant"] == "audited" and j["subset"] == "all"),
                  ("40_loso_audited.jsonl", lambda j: j["variant"] == "audited")):
    for j in read(src):
        if not keep(j):
            continue
        assert j["variant"] == "audited" and ".audited." in j["id"]
        k = dict(j, variant="propcorr", id=j["id"].replace(".audited.", ".propcorr.", 1))
        assert k["id"] not in existing
        out.append(k)
ids = [j["id"] for j in out]
assert len(ids) == len(set(ids)) == 510, len(ids)
assert sum(i.startswith("lomo.") for i in ids) == 480
tmp = os.path.join(MAN, "91_propcorr.jsonl.tmp")
with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
    for j in out:
        fh.write(json.dumps(j, sort_keys=True) + "\n")
os.replace(tmp, os.path.join(MAN, "91_propcorr.jsonl"))
print("written %d jobs" % len(out))
