# 2026-12-08 04:25 Shanghai — industrial AI-agent fault-diagnosis paper

## Decision
Add **P219** as a new research-paper record only. Do not add a dataset record: the study evaluates two public bearing sources (CWRU and Paderborn) plus an industrial CNC spindle-motor dataset whose raw data are available on request, not openly downloadable. The two public-source records are already represented in the inventory as D126 (CWRU-related reproducibility bundle; source-data rights remain unresolved) and D123 (Paderborn-related reproducibility artifact; original Paderborn signal terms are CC BY-NC 4.0).

## Paper
Yiming He, Chao Zhao, Yunkang Cao, Weiming Shen, “An LLM-Enabled Human–Machine Collaborative Fault Diagnosis Framework via Industrial AI Agents,” *IET Collaborative Intelligent Manufacturing*, first published 2026-09-10, DOI: https://doi.org/10.1049/cim2.70080.

The LLM is used for task interpretation, signal-source identification and routing among registered small specialist models (SSMs); deterministic SSMs retain signal-level diagnosis. The publisher reports 87.33% SSM-selection accuracy and 75.00% end-to-end diagnosis accuracy, without additional labeled examples to train a separate router.

## Reproducibility and split audit
- CWRU: cross-load, train at 0 HP and test at 3 HP.
- Paderborn: bearing-identity split; held-out bearing identities are K006, KA22 and KI18 in the published table.
- CNC spindle: 18 motors, 14 for training and 4 previously unseen motors for testing; four-channel input windows of shape [5120, 4].
- CWRU and Paderborn use single-channel [5120, 1] windows.
- This is stronger than random overlapping-window splitting because the physical bearing/motor identity is separated for PU and CNC. However, the paper does not provide a complete downloadable industrial CNC raw-data package or a public immutable split manifest/code snapshot in the publisher statement.
- Data availability statement: data available on request. Do not claim the industrial spindle data are openly downloadable.
- Do not redistribute CWRU or Paderborn originals under this paper record. D123 documents Paderborn's CC BY-NC source restriction; D126 documents unresolved CWRU source-data rights.

## Scope
This is a research-paper increment, not a new open dataset. No raw signals were downloaded, mirrored, transformed or rehosted in this batch. No dataset SHA-256 is claimed. The paper itself is open access on the publisher site.

## Sources checked
See sources.md. The publisher's full text and experimental tables were read; dates are based on the publisher's “First published” field, not issue/volume dates.
