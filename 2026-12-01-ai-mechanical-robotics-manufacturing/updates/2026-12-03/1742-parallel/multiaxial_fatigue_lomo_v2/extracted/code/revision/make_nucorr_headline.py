# -*- coding: utf-8 -*-
"""Headline switch to corrected Poisson's ratios (his decision 2026-11-04: nu = 0.30 for 304SS, Haynes188, mild;
the released 0.105 / 0.5 / 0.404 are artefacts, see study2/revisions/NU_ORIGIN.md).
The LOMO ens3 members k0-k2 on nucorr already exist (70_e1b_nucorr). This manifest adds, as exact copies of
the audited jobs with only the data variant (and id) changed:
  rand.nucorr.<arch>.all.s0-2      12  (Table 3 random split, all four deep architectures)
  lomo.nucorr.<arch>.mXX.k3-5     240  (seed spread, 6 members)
  loso.nucorr.<arch>.srcN.k0-2     18  (E5 deep LOSO)
Writes manifests/90_nucorr_headline.jsonl (atomic).
"""
import json
import os

ROOT = r"C:\runs\ijf_rev"
MAN = os.path.join(ROOT, "manifests")


def read(name):
    return [json.loads(l) for l in open(os.path.join(MAN, name), encoding="utf-8")]


existing = set()
for f in os.listdir(MAN):
    if f.endswith(".jsonl") and not f.startswith("90_"):
        existing |= {j["id"] for j in read(f)}

out = []
for src, keep in (("30_rand.jsonl", lambda j: j["variant"] == "audited" and j["subset"] == "all"),
                  ("25_seedrep.jsonl", lambda j: j["variant"] == "audited" and j["member"] in (3, 4, 5)),
                  ("40_loso_audited.jsonl", lambda j: j["variant"] == "audited")):
    for j in read(src):
        if not keep(j):
            continue
        k = dict(j)
        k["variant"] = "nucorr"
        k["id"] = j["id"].replace(".audited.", ".nucorr.", 1)
        assert k["id"] != j["id"] and k["id"] not in existing
        assert {a: b for a, b in k.items() if a not in ("variant", "id")} == \
               {a: b for a, b in j.items() if a not in ("variant", "id")}
        out.append(k)
ids = [j["id"] for j in out]
assert len(ids) == len(set(ids)) == 270, len(ids)
tmp = os.path.join(MAN, "90_nucorr_headline.jsonl.tmp")
with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
    for j in out:
        fh.write(json.dumps(j, sort_keys=True) + "\n")
os.replace(tmp, os.path.join(MAN, "90_nucorr_headline.jsonl"))
print("written %d jobs: %s" % (len(out), sorted({i.split(".")[0] for i in ids})))
