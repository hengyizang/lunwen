# P298 — Machine-learning predictive maintenance on a real wire-drawing line

## Bibliographic identity and chronology

- Ahmet Pişmişoğlu, Erkan Caner Ozkat, Mehmet Konar, “Machine Learning-Based Predictive Maintenance of a Wire Drawing Machine Using Vibration and Motor Current Signals”.
- DOI: [10.17531/ein/225078](https://doi.org/10.17531/ein/225078)
- Journal: *Eksploatacja i Niezawodność – Maintenance and Reliability*, 29(1), 2027.
- Publisher article page gives **Online publication date: 2026-07-29**. The publisher-hosted PDF first page instead says **Online: 2026-07-23**. These first-party records conflict by six days; retain both and use the article page date provisionally until the publisher clarifies. The 2027 issue label is not the first-publication date.
- Dataset D46 was published separately on Zenodo on 2026-07-24 (v1). Do not conflate the dataset deposit date with either article date.

## Data and access

Reuse existing **D46**, DOI [10.5281/zenodo.21526135](https://doi.org/10.5281/zenodo.21526135), version v1, submitted 2026-07-24. Zenodo lists CC BY 4.0. The official record describes one real multi-pass wire-drawing production line with eight sequential drawing blocks (Blocks 2–9), 47,706 timestamped records at 30-second cadence over 33 active production days and three run-to-maintenance cycles. Each row contains per-block motor current, RMS vibration velocity, RMS acceleration and peak acceleration, plus overall line speed. The visible file manifest lists \`dataset.xlsx\` at 10.2 MB and analysis scripts. The Zenodo page's aggregate “Data volume” field says 1.8 GB, which does not agree with the visible file manifest; use the named file sizes as the reproducible download inventory and flag the page-level discrepancy.

This is the same raw industrial dataset already catalogued as D46. No duplicate dataset ID is created. D46 already contains a 99-row representative subset in the repository; this run did not create another copy. A fresh binary download was attempted but the execution environment could not resolve the Zenodo host, so no new extraction, cleaning, local SHA-256 or re-upload is claimed.

## Actual AI experiment

The paper formulates binary machine-level maintenance-state prediction. Labels are derived from maintenance timestamps: records within 72 hours before an intervention are positive; the first 12 hours after maintenance are excluded. Of 47,706 raw rows, 25,143 remain for modelling: 7,541 positive and 17,602 normal. These are 30-second time records, not independent machines or independent failures.

Inputs combine current and vibration measurements from the eight blocks. Engineering features include current/vibration indicators, a vibration-to-current ratio, six-hour slope terms, block-level health indices and a machine-level Composite Health Index (CHI). Models include Random Forest (400 trees, depth 12), Extra Trees (500 trees), and XGBoost (500 trees, depth 5, learning rate 0.05). The reported weighted ensemble is:
- Extra Trees: 0.65
- Random Forest: 0.30
- XGBoost: 0.05

The operational decision layer adds probability smoothing, hysteresis, CHI gating and temporal persistence (4-of-6 to enter; 1-of-4 to exit). The publisher-hosted paper reports a recall near 0.90 and F1 near 0.75–0.76.

## Critical result and integrity checks

The high recall is accompanied by a substantial alarm burden:
- Enhanced hybrid table: recall 0.900, precision 0.6574, F1 0.760, FPR 0.3966, 197.79 false positives/day.
- Decision-layer improvement over the raw weighted hybrid is only 207.13 to 197.79 false positives/day (about 4.5%).
- Authors explicitly state that no plant-specific false-alarm tolerance was established and that the result is not a validated deployment claim.

**Internal numerical inconsistency:** Table 5 gives TP=6,796, FP=6,980, TN=10,620, FN=747, which sum to all 25,143 modelling rows. Recomputing from those counts gives precision 0.493, recall 0.901 and F1 approximately 0.638—not the table's precision 0.6574 and F1 0.760. The paper also says the model is evaluated on a chronological test set, but does not provide the train/validation/test boundary timestamps or the test-set size that would reconcile the full-dataset confusion-matrix total. Do not quote the headline F1 as independently verified.

## Split, leakage and generalisation audit

The article says earlier observations train the model and later observations test it, and says hyperparameters/ensemble weights are selected on training validation data. However, the chronological boundary, exact counts per split, per-cycle allocation and repeated-run seeds are not published in the paper. It is therefore not possible to verify that the displayed confusion matrix is test-only or to reproduce the reported metrics.

Additional risks:
1. 30-second records are strongly autocorrelated; a row-level random split would be invalid. Only three maintenance cycles exist, all from one physical production line.
2. A robust external test should hold out a complete maintenance cycle (or use rolling-origin evaluation), with a purge/embargo at least as long as the 72-hour label horizon and the feature lookback. The paper's unspecified chronological split cannot be assumed to do this.
3. Z-score normalisation and baseline statistics are described, but the paper does not unambiguously state that every statistic is fitted on training-only observations. If computed using the full timeline, future information leaks into the features.
4. Maintenance-required is a schedule/event-proximity proxy, not a verified component-failure label. The 72-hour horizon is a design choice and can encode maintenance policy.
5. CHI is derived from all eight coupled blocks on one line; performance on another line, motor fleet or drawing process is untested.

## Reproducibility and disposition

- The Zenodo D46 deposit exposes the raw workbook and scripts associated with the companion dataset/leakage work. The paper itself does not provide a clearly linked immutable code release or split manifest for this particular CHI/ensemble study.
- The paper lists model hyperparameters and decision-layer settings, but missing split boundaries, preprocessing fit scope and inconsistent confusion-matrix metrics prevent faithful independent reproduction.
- **Main-list status:** include P298 as a real industrial AI experiment linked to existing D46, with a prominent reproducibility/metric warning. Do not interpret 0.90 recall as deployment-ready evidence.
- **Data handling:** reuse D46; no new D-number, no additional raw data copy and no SHA-256 claim.
