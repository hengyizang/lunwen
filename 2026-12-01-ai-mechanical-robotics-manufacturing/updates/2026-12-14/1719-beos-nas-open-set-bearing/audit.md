# P269 — BEOS-NAS open-set bearing fault diagnosis

## Bibliographic record
- Chenhui Zhao, Zuyu Li, Yueheng Tang, Wai Yie Leong, Feifan Zhang. “BEOS-NAS: Bayesian Evidential Neural Architecture Search for Open-Set Bearing Fault Diagnosis from Vibration Sensor Data.”
- *Sensors* 26(23), 7735. Publisher page date: 2026-12-07. DOI: https://doi.org/10.3390/s26237735
- This is the publisher's stated page/publication date, not an inference from the issue number.

## Actual AI experiment
- Proposed Bayesian Evidential Open-Set Neural Architecture Search: probabilistic architecture distribution + Dirichlet evidential head + Boundary-aware Virtual Unknown Synthesis (BVUS) in latent feature space; risk-constrained bilevel search; distillation of posterior-path disagreement into a single-pass uncertainty estimator.
- Benchmarks use measured vibration from CWRU, Paderborn University (PU), and Southeast University (SEU).
- Reported mean AUROC: 96.4% ± 0.5% within-condition and 92.8% ± 0.8% cross-condition open-set protocols.
- Selected network: 0.74M parameters, 14.6M MACs, 1.18 ms CPU inference per segment.
- The paper tests open-set recognition, condition shift, calibration and efficiency; it is not a field deployment study.

## Data, units and official access
- CWRU: drive-end accelerometer; fault subset 12 kHz, normal baseline 48 kHz; fault diameters 0.007/0.014/0.021 in and 0–3 hp loads. Official MATLAB download: https://engineering.case.edu/bearingdatacenter/download-data-file
- PU: 32 bearings, four operating settings; 64 kHz housing acceleration; compound-damage bearings KB23, KB24, KB27 treated as unknown. Official dataset page: https://mb.uni-paderborn.de/kat/forschung/bearing-datacenter/data-sets-and-download
- SEU: drivetrain dynamics simulator; 5,120 Hz motor vibration at 20 Hz–0 V and 30 Hz–2 V; concurrent inner/outer-race damage is unknown. Publisher's data statement points to the source repository: https://github.com/cathysiyu/Mechanical-datasets/tree/master/gearbox/bearingset
- No new raw dataset is introduced; existing dataset IDs should be cross-linked, not duplicated. The publisher's article is CC BY, but that licence does not extend to upstream recordings. CWRU page does not state a blanket reuse licence; PU terms must be checked at source; SEU redistribution terms are not confirmed here.

## Split/leakage audit
- OS-W: known recordings split 60:20:20 into fitting, calibration and test; held-out fault classes appear only at test.
- OS-C: source condition supplies fitting/calibration; target conditions supply known and unknown test measurements.
- PU recording indices and contiguous CWRU/SEU recording blocks are assigned before windowing. Windows are 2048 samples, stride 1024 (50% overlap); standardization uses fitting statistics only.
- This prevents overlapping windows from straddling assigned block boundaries, but adjacent blocks from one recording can retain the same recording signature; PU recordings at different indices/loads may belong to the same physical bearing. The authors explicitly state replacement-bearing generalization requires bearing-ID-disjoint partitions.
- Virtual unknowns are generated in latent feature space from known training/validation representations; all test segments are measured source recordings, not synthetic test data.
- Supplementary material and training scripts are not represented here as downloaded artifacts. No raw recordings were downloaded, extracted or mirrored; no SHA-256 computed.

## Assessment
Qualifies as a new AI/mechatronics experimental paper with real sensor datasets, explicit open-set protocols and measured compute. The most important caveat is that condition-held-out and bearing-identity-held-out are different claims; do not summarize the reported cross-condition AUROC as full unseen-machine generalization.
