# Candidate audit — milling-entry force + vibration / quaternion networks

**Review date:** 2026-12-11 (Asia/Shanghai)  
**Decision:** high-priority candidate; do not assign a P/D identifier or alter core indexes yet.

## Why it matters

Mendeley Data v1 was published 2026-12-02, DOI [10.17632/y93db8mvhm.1](https://doi.org/10.17632/y93db8mvhm.1). It explicitly supports the fixed-window experiment in Table 11 of the associated work titled *Quaternion networks for recognising milling-tool geometry and radial engagement from cutting forces with and without vibration measurements*.

The official record describes 54 milling-entry recordings covering six tool geometries, three radial engagements, and three feed-per-tooth groups. Each CSV contains 1,440 observed samples from the archived milling-entry onset: three idle-corrected force channels (N) and three synchronized vibration channels (V), on a common 12 kHz reference grid.

## AI experiment and reproducibility evidence visible on the official deposit

- The title of the linked study identifies quaternion networks as the model family and joint recognition of tool geometry and radial engagement as the task.
- The deposit says saved out-of-fold results cover seven models at each integer duration from 64 to 96 ms, with an extension through 120 ms for four models.
- The accompanying script reconstructs Table 11's first observed crossings and peak values from 654 aggregate scores; the checks are linked to 35,316 recording-level decisions.
- Recording-level train/test assignments, labels, onset/alignment metadata, implementation code, and frozen training settings are included.
- Reproduction instructions: Python 3.11+; run `python verify_files.py`, then `python results/reproduce_table11.py --verify-decisions`; code README describes model refitting.

**Important evidence gap:** the accessible Mendeley record does not expose the associated paper's DOI, venue, publication date, complete model names, per-model metric values, or full split construction in its visible metadata. Until the publisher/author full text is independently located and checked, the AI experiment cannot be audited to the same standard as a fully qualified main-list entry. This candidate is therefore not promoted to the core paper/dataset CSVs.

## License and redistribution

The Mendeley v1 record states:
- Measurements, metadata, archived configurations, results, and research documentation: **CC BY 4.0**.
- Contributors' original Python code: **MIT**.
- Third-party components retain their own licenses; inspect `THIRD-PARTY-NOTICES.txt` and per-file license data before redistribution.

The official deposit lists a 3 MB ZIP plus a 22.2 KB file index. This review did not download or extract the archive, so no local file count, extracted size, or computed SHA-256 is claimed.

## Leakage / evaluation cautions

- The official deposit explicitly provides recording-level train/test assignments, which is preferable to random window splitting.
- The 35,316 decisions are predictions/decision records, not 35,316 independent physical milling trials.
- All windows derived from one recording must remain in that recording's assigned partition.
- The same measured intervals are used for force-only and force-plus-vibration inputs; these are paired modalities, not independent samples.
- Generalization to unseen tool geometry, radial engagement, feed group, machine, or workpiece remains unproven unless the paper's split table confirms those are held out.

## Disposition

Keep as a high-priority candidate pending primary-paper identification and full-text verification. Do not infer missing performance numbers from the dataset title or summary. Do not mirror the ZIP until archive contents and all third-party notices have been checked.
