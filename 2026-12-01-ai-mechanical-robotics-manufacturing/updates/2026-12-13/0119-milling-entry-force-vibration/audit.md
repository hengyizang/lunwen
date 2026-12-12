# Milling-entry force + vibration dataset — admission audit

Audit date: 2026-12-13 01:19 Asia/Shanghai

## Decision
Candidate only; do not allocate a P/D main-list identifier yet. The official data deposit is unusually reproducible and has a real model-evaluation artifact, but this audit did not independently retrieve the linked full paper or verify the exact model roster and quantitative headline results in Table 11. The main-list requirement that the model/task and evaluation evidence be independently checkable is therefore not fully closed.

## Dataset identity
- Title: Milling-entry force and vibration recordings for joint recognition of tool geometry and radial engagement
- Contributors: Michal Wydra, Marcin Płodzień, Rafał Rusinek
- Mendeley Data DOI: 10.17632/y93db8mvhm.1
- Version: 1
- Published: 2026-12-02
- Official record: https://data.mendeley.com/datasets/y93db8mvhm/1
- Dataset licence: CC BY 4.0
- Code licence: MIT (per record); third-party components retain their own licences.

## Experimental content reported by the official deposit
- 54 recordings spanning 6 milling-tool geometries, 3 radial engagements and 3 feed-per-tooth groups.
- Each CSV contains 1,440 observed samples from the archived milling-entry onset.
- Three idle-corrected force channels (N) and three synchronized vibration channels (V); common reference grid 12 kHz.
- Identical measured intervals are used for force-only and force-plus-vibration inputs.
- Recording-level train/test assignments, labels, alignment/onset metadata, implementation code and frozen training settings are included.
- Saved out-of-fold results: seven models for each integer duration 64–96 ms; extension through 120 ms for four models.
- Reproduction script checks 654 aggregate scores against 35,316 recording-level decisions and reconstructs Table 11.
- Reproduction instructions: Python 3.11+; run `python verify_files.py`, then `python results/reproduce_table11.py --verify-decisions`.

## Methodological assessment
Strengths:
- Split assignment is at recording level rather than randomly assigning individual samples/windows.
- Force-only versus force-plus-vibration comparison uses the same observed intervals, reducing a major comparison confound.
- Frozen configurations and saved out-of-fold decisions allow audit beyond headline accuracy.
- The small 3 MB archive is a realistic candidate for legal, attributed redistribution under CC BY 4.0, subject to per-file notices and third-party notices.

Risks / unresolved:
- Only 54 recordings; the effective independent experimental unit is the recording, not the 1,440 samples, model decisions, or 35,316 predictions.
- Six geometries × three radial engagements × three feed groups imply a structured factorial design; verify whether recording coverage is balanced and whether every geometry/engagement combination appears across both partitions.
- Recording-level holdout prevents direct window leakage, but does not establish generalization to a new physical tool, machine, workpiece batch, or acquisition session unless those groups are also held out.
- The dataset description does not state the precise physical grouping of recordings by tool specimen/session/machine; avoid claims of cross-tool or cross-machine generalization.
- Exact model names, class metrics and the paper DOI/full bibliographic identity remain unverified in this run. The data page's quoted article title is not itself proof of peer-review status or DOI.
- The deposit is Version 1; no later version was observed on the official record.

## Redistribution / processing status
- No archive was downloaded in this run.
- No raw files were extracted, transformed, or re-uploaded.
- No local SHA-256 was computed. The publisher record says the archive includes file digests and a verification script; that is not a substitute for an independently computed digest after download.
- Keep the official Mendeley record as the canonical data source. Do not mirror the ZIP until the archive and all per-file/third-party notices are inspected.

## Next verification gate
1. Obtain the cited article's publisher/preprint full text and verify exact DOI, first-publication date, model roster, Table 11 values, and evaluation protocol.
2. Download the 3 MB archive from the official Mendeley record; inspect LICENSE-DATA.txt, LICENSE-CODE.txt, THIRD-PARTY-NOTICES.txt and FILE_INDEX.csv.
3. Run the supplied verifier and independently calculate SHA-256 for the downloaded archive and any candidate subset.
4. Inspect recording IDs and metadata for tool/specimen/session grouping before describing the split as leakage-resistant beyond recording level.
