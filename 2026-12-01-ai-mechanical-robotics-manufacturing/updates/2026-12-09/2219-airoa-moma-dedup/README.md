# 2026-12-09 — AIRoA MoMa duplicate-record correction

## Scope
This is a correction-only batch. No new research item is added. The official-source review reconfirmed the already catalogued AIRoA MoMa 5k artifact and identified a duplicate pair introduced in the 2026-12-09 index revision.

## Primary evidence (not GitHub)
- arXiv v1, first submitted 2026-11-30: https://arxiv.org/abs/2611.40310v1
- AIRoA release announcement, 2026-08-03 (states public release on 2026-07-31): https://airoa.org/updates/20260803/487/
- Japanese METI/GENIAC project results: https://geniac.meti.go.jp/selection_data_3/result/result_detail/index.html
- Official dataset card and terms: https://huggingface.co/datasets/airoa-org/airoa-moma-5k

## Verified facts
- Public artifact: 1,184,259 successful Primitive-Action (PA) episodes; 180,905,084 frames; 5,025.1 hours at 10 Hz; 425,518 reconstructed Short-Horizon Task (SHT) instances; 93 SHT templates.
- Collection: April 2025–January 2026; public card reports 44 physical Toyota HSR units across five sites. The broader collection platform paper reports over 80,000 teleoperation hours from 56 HSRs across eight sites; these are not the public 5k release counts.
- Format: packed LeRobot v3.0 (Parquet + AV1); original per-episode v2.1 layout remains in the companion storage bucket. The v3.0 repack changes packaging, not episode count.
- Split/outcome: public 5k release is train-only and success-only. Episode unit is a PA, not a complete SHT. Preserve SHT UUID/order; do not randomly split PA episodes or frames. For meaningful generalization tests, create grouped holdouts by SHT execution, physical robot, site, and task template.
- License/access: AIRoA Public Dataset Terms of Use, not a standard CC/OSI license. Requires accepting the Japanese authoritative terms and intended-use/affiliation information. Research and development use only; no redistribution of original data, derivative datasets, or copies; derivative models may not be redistributed. Therefore no raw data or representative subset was mirrored.
- Paper experiment distinction: paper reports continual pretraining on a separate internal 15,952-hour collection (4,046,550 PA episodes), not on the public 5,025-hour success-only artifact. Fine-tuning evaluation reports 60/70 successful real-robot PA trials (85.7%) over five tasks/fourteen steps; this is PA-level testing from designated initial states, not full long-horizon SHT success.

## Duplicate correction
The index contained both D219 and D245 for the same official dataset artifact, and both P03 and P233 for the same arXiv paper (arXiv:2611.40310 v1). The authoritative retained records are D219 and P03. D245 and P233 were removed; P03 remains linked to D219. No other records were changed.

## Reproducibility and risk notes
- No official validation/test split is supplied for the public 5k dataset.
- The paper's internal CPT data and the public 5k dataset are distinct artifacts and must not be conflated.
- The 60/70 PA trial result has limited trial count and does not establish site- or robot-held-out generalization.
- No dataset bytes were downloaded, extracted, cleaned, or redistributed in this batch; no SHA-256 for raw dataset files is claimed.

## Delivery
Core index deduplication only. The retained D219/P03 entries and all other records are preserved.
