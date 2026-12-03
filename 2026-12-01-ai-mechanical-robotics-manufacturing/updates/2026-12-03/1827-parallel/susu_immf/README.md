# SUSU-IMMF / Machines 2026 evidence package

## Decision

**Recommend as a new AI × mechatronics main-list item, with explicit caveats.**
It joins a newly public raw induction-motor signal dataset to a publisher-verified
autoencoder experiment. The fixed dataset DOI and article DOI were absent from
the current local delivery tree at the final duplicate check.

## Identity and release dates

- Dataset: *SUSU-IMMF – South Ural State University Induction Motor Multi-Fault Dataset*.
- Fixed dataset DOI: `10.5281/zenodo.23046466`; concept DOI: `10.5281/zenodo.23046465`.
- Zenodo metadata publication date: **2026-09-29**; record created
  **2026-10-08 11:38:59 UTC**, modified **2026-10-08 11:39:00 UTC**.
- Zenodo has no explicit `version` string. Treat fixed record ID `23046466` as
  the immutable release identifier, not the concept DOI alone.
- Paper: Shestakov et al., *Hybrid Method for Fault Diagnosis and Localization
  in Induction Motors Based on Physics-Informed Features and an Autoencoder
  Ensemble*, *Machines* 14(11), 1381.
- Paper DOI: `10.3390/machines14111381`; publisher first-public date:
  **2026-11-19**. The date is printed on the article page and is not inferred
  from the issue number.

## Dataset scale, units and license

- License: **CC BY 4.0** in the fixed Zenodo metadata.
- 21 `.7z` archives; **74,124,270,175 bytes** (74.124 decimal GB;
  69.034 GiB). Every archive has an official content URL and MD5 in
  `derived/file_manifest.csv`.
- Seven motor conditions × three supply frequencies (30/40/50 Hz); each archive
  contains three load levels (L1/L2/L3): **63 motor-condition × operating-mode
  cells**.
- Official description gives M1-M4 as one four-minute continuous recording per
  mode and M5-M7 as four one-minute recordings per mode. This implies
  **144 matched recording intervals** and **288 MAT files** (one electrical/
  tachometer and one vibration file per interval), based on the stated naming
  scheme. These inner-file counts are derived from the description, not verified
  by unpacking all archives.
- Signals: three phase currents, three line voltages and tachometer at 50 kHz;
  three-axis vibration at 100 kHz. A one-minute electrical MAT table is
  3,000,000 × 7; a one-minute vibration MAT table is 6,000,000 × 3.
- Dataset labels: M1 healthy; M2 three damaged rotor bars; M3 bearing defects;
  M4 modified-stator motor with open short-circuit path; M5/M6/M7 stator
  inter-turn short circuits at 4/2/0 ohm circuit resistance.

No raw archive was mirrored here: the release is 74.124 GB and the smallest
official archive is still about 3.5 GB. This package therefore preserves the
complete fixed-record metadata, all 21 official raw endpoints, sizes and MD5
checksums. A byte-range fragment of a compressed 7z archive would not be a
scientifically useful raw-data subset and was deliberately not misrepresented
as one.

## Verifiable AI experiment

- Task: healthy-only anomaly detection plus localization among rotor, bearing,
  and stator faults.
- Models: three specialized convolutional/recurrent autoencoders. The paper
  reports LPC-based rotor and bearing representations and a time-domain stator
  representation; Adam, MSE, batch 256, maximum 50 epochs and early stopping.
- Main development split: for every healthy reference-motor recording and all
  nine operating modes, the first 60% is training, the next 20% validation and
  the last 20% threshold calibration. Three windows before each boundary are
  removed, and moving averages are computed independently within each subset.
- Independent test conditions are different physical motor conditions, not
  windows from the healthy reference motor. The main test contains 16,902
  representations: healthy 4,266; rotor fault 4,266; bearing fault 4,266;
  stator fault 4,104.
- Main result: **99.48 ± 0.09% classification accuracy over 10 runs** at the
  paper's threshold multiplier k=5. Per-class recalls are 99.585 ± 0.053%
  healthy, 98.340 ± 0.355% rotor, and 100% for bearing and stator faults.
- Ablation: alternate LPC orders reduce mean accuracy to **78.32 ± 2.93%**.
- Six leave-one-operating-condition experiments each use 10 runs. Accuracy on
  the excluded frequency/load ranges from **96.95 ± 0.06% to 99.99 ± 0.01%**.
- Strong generalization warning: swapping which healthy physical motor is the
  reference lowers the seed-42 result to **90.59%**, with **37.01% false alarms**
  on the other healthy motor. This is useful negative evidence, not omitted.

## Split and leakage audit

1. **Boundary overlap is handled locally.** Two-second segments overlap by
   1.5 s. The authors remove three windows before each train/validation/
   calibration boundary and perform moving averaging within each subset, which
   prevents the stated overlapping source intervals from crossing boundaries.
2. **The main test is motor-condition separated, but not a broad specimen-level
   benchmark.** Each diagnostic condition is essentially one physical motor
   configuration. High window-level accuracy therefore must not be read as
   population-level transfer across unseen machines.
3. **Operating modes recur in development and main test.** The main experiment
   is not operating-condition-held-out. The separate six-experiment protocol is
   the relevant evidence for missing-frequency/load transfer.
4. **Adjacent windows are highly correlated.** Reported `n` counts are
   overlapping/averaged representations, not independent motor experiments.
   Confidence based on these windows would overstate effective sample size.
5. **Healthy motor identity is a material confounder.** The reference-motor swap
   creates a 37.01% false-alarm rate on the other nominally healthy motor,
   demonstrating domain sensitivity.
6. **Label crosswalk mismatch.** The paper reuses M1-M5 labels differently from
   the current Zenodo M1-M7 schema. Paper M1 maps plainly to dataset M1; paper
   rotor M4 and bearing M5 correspond semantically to dataset M2 and M3; paper
   modified healthy M2 corresponds semantically to dataset M4. The publisher
   does not identify which one of dataset M5/M6/M7 is the paper's stator-fault
   M3. Do not silently equate those labels; exact raw-file reproduction needs
   an author-confirmed crosswalk.

## Reproduction status

- Raw signals, signal channels, sample rates, split chronology, segment length/
  overlap, model architectures, optimizer, early stopping, thresholds, run
  counts and test representation counts are described by the official sources.
- No official code artifact is linked in the article's Data Availability
  Statement. Reimplementation is possible from the methods, but exact
  bit-for-bit reproduction is not established.
- The paper is itself CC BY; the dataset is CC BY 4.0. Only Zenodo metadata and
  derived manifests are included in this compact package.

## Package verification

Run:

```bash
python3 scripts/audit_susu.py
sha256sum -c SHA256SUMS
```

The audit reconstructs the complete 7 × 3 archive grid, totals official byte
sizes, checks DOI/date/license fields and regenerates the file manifest and
summary from the preserved fixed-record JSON.
