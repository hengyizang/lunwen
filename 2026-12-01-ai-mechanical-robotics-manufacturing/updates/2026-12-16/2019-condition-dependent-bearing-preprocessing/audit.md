# P296 — Condition-dependent bearing preprocessing under synthetic impulse interference

## Admission decision

**Admit as a paper record (P296), reuse existing dataset D242; do not create a new dataset ID.** The study performs concrete ML experiments on an openly accessible institutional bearing dataset and uses a bearing-disjoint evaluation. The paper is new; the Paderborn measurements are an older, independently released resource.

## Bibliographic identity and chronology

- Xiaozhe Sheng; Hongbo Zhang.
- *Condition-dependent effects of lightweight vibration preprocessing on bearing fault classification under synthetic impulse interference*.
- Engineering Research Express 8 (2026), article 235520.
- DOI: [10.1088/2631-8695/aec8f5](https://doi.org/10.1088/2631-8695/aec8f5).
- Publisher first-online date: **2026-12-09** (received 2026-10-20; revised 2026-11-17; accepted 2026-12-01).
- Dataset: Paderborn University Bearing DataCenter, already catalogued as **D242**. The data-center page does not state an original release date or semantic version; do not assign 2026-12-09 to the dataset.

## Data and experimental units

The study reports **15 physical bearings** under four operating conditions. The Paderborn source collection catalogued in D242 contains 32 physical bearings (6 healthy, 12 artificially damaged, 14 real-damage/run-to-failure bearings), with four operating conditions and nominally 20 four-second records per bearing-condition combination at 64 kHz. Those collection-wide figures are not the sample count used by this paper.

The physical bearing is the generalization unit. Five-fold bearing-disjoint evaluation is materially stronger than random segmentation/window splitting. The study reports record-level Macro-F1, healthy false-alarm rate, matched bearing-level changes and CPU processing time.

## AI/ML experiments

Compared preprocessing:
- Raw vibration;
- Butterworth band-pass;
- Hampel;
- Median filter.

Compared predefined Random Forest and Support Vector Machine pipeline types. Evaluation distinguishes:
1. reference-condition model transfer to a target operating condition;
2. training within each target condition.

Synthetic sparse impulse corruption is injected at test time. It is not a field-noise acquisition.

Reported examples:
- Reduced-torque transferred Raw-SVM Macro-F1: clean **0.4788 ± 0.3620**, contaminated **0.2222 ± 0.2041**.
- Reduced-torque transferred Hampel pipeline under contamination: **0.5000 ± 0.3333**.
- Within-condition Hampel under contamination: **0.4904 ± 0.3489**, but healthy false-alarm rate remains **50%** (51% on clean input).
- Under reduced-speed and reduced-radial-load conditions, contaminated Raw-SVM can outperform Hampel in within-condition evaluation.
- Median record-processing time: SVM-Hampel **99.48 ms** vs SVM-Raw **33.49 ms**.

Interpretation: robustness to synthetic spikes, fault discrimination, false alarms and computational cost are separate objectives. No universal recommendation for Hampel preprocessing follows.

## Split, leakage and reproducibility audit

- The five folds are bearing-disjoint; preserve the bearing as the group key in any reproduction.
- Do not random-split records/windows from the same physical bearing across train/test.
- The paper separates reference-condition transfer from within-target-condition training; these are different evaluation protocols and must not be pooled.
- The public abstract/full-text index reports the 15-bearing/four-condition scope and five-fold protocol. The exact per-fold bearing IDs and complete code were not independently verified in this audit.
- Appendix tables and figures are published separately at [10.1088/2631-8695/aec8f5/data1](https://doi.org/10.1088/2631-8695/aec8f5/data1).
- Synthetic test-only impulses do not establish robustness to real plant transients, sensor clipping, electromagnetic interference or changing sensor mounting.
- The 50% healthy false-alarm rate in the cited within-condition contaminated Hampel result is operationally unacceptable without threshold recalibration or a separate alarm policy.
- The paper page states IOP rights are reserved, including for text/data mining and AI training. This does not change the separate D242 source-data licence.

## Data access and licence

- Official raw source: [Paderborn University Bearing DataCenter](https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download).
- Existing repository record: D242; source-data licence recorded there as **CC BY-NC 4.0**. Commercial use is not covered by that licence.
- No raw data were downloaded, transformed, mirrored or redistributed in this run. No local SHA-256 is claimed.
- This paper reuses D242; no duplicate dataset row or D-number is created.

## Decision

P296 is admitted as a reproducible, source-linked paper entry with an explicit caveat: exact fold membership and full training implementation still require author artifact verification. D242 remains the sole dataset record.
