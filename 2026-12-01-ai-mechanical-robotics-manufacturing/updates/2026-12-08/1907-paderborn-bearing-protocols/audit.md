# Paderborn bearing benchmark: source-aware and split-aware AI evaluation (2026-12-08)

## New indexed records
- D242: official Paderborn University Bearing DataCenter raw benchmark (legacy dataset; no new release date claimed).
- P229: Cekic & Akan, *Fault-Source Transfer in Motor-Current-Based Bearing Fault Diagnosis: A Bearing-Level Evaluation*, Energies 19(21), 5226; published 2026-11-02; DOI 10.3390/en19215226.
- P230: Shang et al., *Protocol- and Bearing-Allocation-Dependent Model Ranking in Vibration-Based Bearing Fault Diagnosis*, Mechanics 32(5); published 2026-11-27; DOI 10.5755/j02.mech.45697.

## Raw benchmark provenance and scope (D242)
Official Paderborn University Bearing DataCenter page states: 32 type-6203 bearings (6 healthy, 12 artificially damaged, 14 real-damage bearings from accelerated lifetime tests); synchronously measured high-resolution vibration and motor current; 4 operating conditions; 20 records × 4 seconds per bearing-condition; MATLAB files; speed, torque, radial force and temperature metadata. The benchmark page states CC BY-NC 4.0: non-commercial academic use allowed with required attribution; commercial use requires contacting the authors. The raw collection is a legacy benchmark; the official page does not provide a modern semantic version or first-publication timestamp, so D242 records release date as unknown/legacy, not 2026.

## P229: fault-source transfer on motor current
The 2026-11-02 paper uses only phase_current_1 from a 425 W PMSM rig, nominally 64 kHz and 4 s records. Inventory: 6 healthy, 12 artificial faults, 14 accelerated-lifetime faults (including 3 mixed-type KB bearings). Main analysis is N15_M07_F10 (1500 rpm, 0.7 Nm, 1000 N); N15_M01_F10 (1500 rpm, 0.1 Nm, 1000 N) is only a bounded sensitivity check.

Three predefined time-frequency/CNN probes, three fixed bearing-level splits and three seeds are used. Fault-source groups are ART, AGED (accelerated-lifetime non-mixed), and MIX (mixed-type). Four training compositions are tested against source-specific test cohorts. For CWT–EfficientNetB0, ART-only training tested on AGED gives balanced accuracy 0.6618±0.1646; adding AGED training examples yields 0.7490±0.2201, while healthy/fault recall changes from 0.3750/0.9486 to 0.5292/0.9688. Only three MIX physical bearings exist; source-inclusion directions change across probes/splits. Fixed CWT-image linear SVM is weaker in all 12 source cells and reverses two CNN inclusion-effect directions.

Critical interpretation: no causal damage-origin effect; source labels are specimen-production groups. All partitions are by physical bearing, so segments/TF images from one bearing do not cross partitions. However only 32 physical bearings and one primary condition constrain inference; second condition is not a full operating-condition generalization study. The study's own discussion says results do not establish source-population interchangeability or external deployment validity.

## P230: split allocation changes model ranking
The 2026-11-27 paper audits 2,560 official Paderborn vibration records using four compact waveform/spectrum/dual-domain configurations. It compares a bearing-disjoint mixed-condition reference, three fixed target-condition-held-out tasks with bearing overlap, four additional bearing-disjoint allocations, and a strict H/I/O extension. Leakage controls are applied before windowing. Waveform-spectrum concatenation leads mean Macro-F1 in the primary bearing-disjoint allocation, while frequency-domain leads every assessed P2 seed-task cell; alternative P1 bearing allocations change the best mean-ranked design. Strict H/I/O removes source-target bearing overlap; all three nine-bearing intervals span zero.

The evidence is methodological: avoiding leakage is necessary but does not make model selection invariant when only a small set of physical specimens is available. The accessible publisher abstract does not enumerate the exact four model names or provide a downloadable fixed split manifest in the page text; do not infer them. Article license is CC BY 4.0.

## Reproducibility and data handling
- Official raw data remain at Paderborn University; no original files were copied into the repository because CC BY-NC 4.0 does not authorize commercial redistribution.
- P229 supplementary files include bearing-level split assignments and signal-to-image settings.
- P230 reports 2,560 records and leakage controls before windowing; publisher page currently exposes the article/PDF link but not a standalone raw-data package or immutable code release.
- For future replication, split by physical bearing first, then create segments/TF images. Report per-bearing counts, source composition, condition, sensitivity/specificity and confidence intervals. Never treat windows, images, seeds, or repeated measurements as independent physical bearings.
- No new local data subset or checksum was created; this batch is a source-and-protocol index, not a data mirror.

## Evidence URLs
- https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download
- https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter
- https://doi.org/10.3390/en19215226
- https://www.mdpi.com/1996-1073/19/21/5226
- https://doi.org/10.5755/j02.mech.45697
- https://mechanika.ktu.lt/index.php/Mech/article/view/45697
- https://doi.org/10.3390/en19163884

## Full-text verification supplement for P230 (PDF checked after initial index write)
The publisher PDF identifies the four candidates precisely: A0 normalized waveform 1D-CNN (4,100 parameters); A1 log-magnitude one-sided rFFT 1D-CNN (2,980); A2 waveform+frequency concatenation (7,076); A3 learned-gate fusion (9,028). All use compact 1D convolutional branches, batch normalization, GELU and adaptive average pooling; AdamW lr 0.001, weight decay 1e-4, batch 64, max 10 epochs, patience 5, seeds 42/2025/3407. Windows are 2,048 samples, non-overlapping, at 64 kHz. Main P1 A2 Macro-F1=0.5770±0.0189; P2 A1 scores 0.3870±0.0449, 0.4097±0.0501, 0.4220±0.0678. Four alternative P1 allocations select A3, A3, A1, A2. Strict H/I/O A1 means are 0.386, 0.377, 0.374; paired bearing-cluster intervals versus runner-up all include zero. The combined-fault class has one bearing per primary P1 partition and all four models have zero mean recall for that class. These details are also now explicit in P230's papers.csv row.
