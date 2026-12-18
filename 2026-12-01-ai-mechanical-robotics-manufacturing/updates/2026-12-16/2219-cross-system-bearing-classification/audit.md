# P297 audit — cross-system bearing fault classification

Audit date: 2026-12-16 (Asia/Shanghai)

## Decision
Add P297 as a newly published peer-reviewed paper. Do not create a new raw-dataset ID: all five physical datasets pre-exist and retain their original providers, versions and licenses. Link the paper to the already catalogued reproducibility artifact D189 only as a related software/research artifact; the paper's current Data Availability Statement separately points to Zenodo DOI 10.5281/zenodo.25087267. That latter deposit was not downloaded or compared byte-for-byte with D189 in this run, so it is not represented as a verified D189 version update.

## Bibliographic chronology
- Ramazan Güngüneş, “AI-Based Bearing Fault Classification Using Vibration Sensor Data: Effects of Signal Representations and Decision Thresholds.”
- Sensors 2026, 26(24), 7947.
- Version of Record / publisher page date: 2026-12-16.
- DOI: 10.3390/s26247947.
- The paper's volume/issue numbering is not used as the publication date.
- Article license: CC BY (publisher page). This does not replace licenses of the underlying recordings.

## Actual AI experiments
The main source-learning cohort is 59 MCC5–THU vibration recordings. The primary multichannel model is a 16-feature spiking neural network (SNN), with a separately defined nine-feature single-channel SNN and controls including Random Forest, Extra Trees, SVM and a 1D CNN envelope-spectrum reference. Nested validation groups source recordings by operating-condition group; feature normalization, calibration and threshold selection are source-only. Fixed models and source-derived decision rules are then evaluated without target fitting on Ottawa, UODS-VAFDC, KAIST and NLN-EMP.

Reported primary M16 SNN:
- Source MCC5–THU ROC-AUC: 0.9504.
- Ottawa 32-recording external ROC-AUC: 0.7285.
- Source-derived threshold 0.8766 changes correct Ottawa decisions from 21/32 to 25/32 versus threshold 0.50, retaining all 16 bearing-fault recordings.
- Physical-time SNN vs memoryless SNN source ROC-AUC difference: 0.0018; conditional 95% group-bootstrap interval [-0.0071, 0.0109], not significant.
- An exploratory Extra Trees setup selected from Ottawa performance classifies 31/32 Ottawa recordings and 14/26 NLN-EMP speed–experiment conditions at its fixed threshold, but alarms on all 96 Ottawa recordings labelled with non-bearing motor faults.

The paper explicitly distinguishes score discrimination, decision transferability and fault specificity. It does not claim a universal classifier ranking.

## Data provenance, versions, units and licenses
1. MCC5–THU V1 — DOI 10.17632/6s3dggj9mw.1. Selected 59 source recordings: 12 healthy, 23 inner-race and 24 outer-race faults; 29 speed-circulation and 30 torque-circulation runs. Three-axis vibration, 12.8 kHz, 90 s per selected record. CC BY 4.0 according to the paper's data statement.
2. UOEMD-VAFCVS V2 — DOI 10.17632/msxs4vj48g.2. 32 binary target recordings (16 healthy, 16 bearing fault) plus 96 non-bearing-fault controls. 10 s recordings; three vibration channels with cited sensor models; 42 kHz original acquisition. CC BY 4.0. The paper states selected binary records are byte-equivalent between V1 and V2. Crucial confound: the two binary classes each come from a different physical motor, so motor identity and bearing condition cannot be separated.
3. UODS-VAFDC V1 — DOI 10.17632/y2px5tg92h.1. 60 recordings from 20 physical bearings; primary paired subset uses 20 recordings from 10 bearings. 42 kHz, 10 s. CC BY 4.0.
4. KAIST rotating-machine dataset V6 — DOI 10.17632/ztmf3m7h5x.6. Paper's selected cohort: 21 binary recordings (3 healthy, 9 inner-race, 9 outer-race) plus 24 non-bearing-fault controls; 25.6 kHz. CC BY 4.0 according to the paper.
5. NLN-EMP V4 — DOI 10.4121/2b61183e-c14f-4131-829b-cc4822c369d0.v4. Paper's cohort: 805 signal segments nested within 26 speed–experiment conditions (9 healthy, 8 inner-race and 9 outer-race conditions). 20 kHz original vibration; selected channel data are resampled to 12.8 kHz. CC0 1.0 per dataset README/paper statement.

The publisher identifies a separate reproducibility deposit for software, trained models, derived data, supplementary numerical tables and figures: https://doi.org/10.5281/zenodo.25087267. The paper does not provide a new physical raw-data package. This deposit was not downloaded, so its current file manifest, exact byte size, checksum and license were not independently verified here.

## Split integrity and leakage / inference audit
- Source MCC5–THU is grouped by operating-condition groups in nested validation, and all data-dependent preprocessing/thresholding is source-only.
- The paper treats NLN-EMP speed–experiment conditions as primary evaluation units, not the 805 nested segments as 805 independent motors.
- UODS-VAFDC paired-bearing bootstrap accounts for repeated observations of the same physical bearing.
- Major limitation: Ottawa's 16 healthy and 16 faulty binary records map to two distinct physical motors, one per class. Therefore cross-system performance cannot establish generalization across independent motors.
- MCC5–THU metadata do not fully establish physical motor/session independence; source group validation is not a population-level leave-one-machine-out test.
- KAIST/NLN-EMP remain single-rig or condition-level external checks, not independent fleet-level replication.
- The 31/32 Ottawa Extra Trees result was exploratory model selection on Ottawa and must not be reported as an untouched test result.
- All 96 Ottawa non-bearing fault controls alarmed under that exploratory ET threshold: excellent binary separation does not imply bearing-fault specificity.
- Conditional bootstrap intervals exclude model-refitting uncertainty and multiplicity adjustment; they should not be read as full population confidence intervals.

## Reproducibility
The article supplies detailed model and signal-processing settings, nested split logic, source-derived thresholds, supplementary Tables S1–S17, and a Zenodo deposit (10.5281/zenodo.25087267) for software/models/derived outputs. Earlier related Zenodo artifact D189 is catalogued separately. Before claiming bitwise reproduction, compare the new Zenodo deposit against D189 and verify environment lockfiles, source-record manifests, predictions and checksums. This run did not download raw signals or Zenodo artifacts, did not extract or redistribute subsets, and generated no local SHA-256 values.

## Inclusion conclusion
Qualifies as P297 because the newly published article contains actual AI experiments, fixed-model external evaluations, explicit source-only nested validation, non-bearing-fault controls and a publisher-linked reproducibility deposit. No new D ID is warranted because all physical raw datasets are pre-existing; retain the official source links and per-source licenses.
