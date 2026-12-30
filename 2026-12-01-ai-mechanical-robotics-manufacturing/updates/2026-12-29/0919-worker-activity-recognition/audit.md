# Candidate audit — Multimodal IMU–RTLS Manufacturing Motion Dataset for Worker Activity Recognition

**Shanghai audit date:** 2026-12-29 09:19 CST  
**Disposition:** candidate only; do not assign a permanent P/D identifier yet.  
**Scope:** AI × smart manufacturing / human-centric production / mechatronic assembly process sensing.

## Primary publication

Andrea Sbaragli and Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition,” *Sensors* 26(20), 6665 (2026). DOI: [10.3390/s26206665](https://doi.org/10.3390/s26206665). Publisher first-publication date: **2026-10-21** (received 2026-09-21, revised 2026-10-04, accepted 2026-10-19). The journal issue designation is not substituted for the online publication date.

Publisher full text: https://www.mdpi.com/1424-8220/26/20/6665  
PMC full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC13709466/

## Data assets and experimental units

The paper releases two related but distinct datasets through Zenodo record **23266446** (the paper states it was accessed 2026-10-18): https://zenodo.org/records/23266446

### A. RMS Gross Worker Activity Recognition

- 814,065 RTLS positioning samples.
- Eight reconfigurable production layouts/setups, each repeated on two different days.
- More than 40 workers.
- Six UWB anchors; worker tags sampled at 10 Hz and workstation tags at 1 Hz.
- Labels: workstation proximity, robot workstation, storage and travel/logistics.
- The production task is a human-centric assembly workflow; labels are aligned from reviewed camera recordings.
- Baselines: LSTM (278,536 parameters), Random Forest (70 trees), and Industrial DBSCAN.
- Reported aggregate micro-F1: DBSCAN 87%, LSTM 86%, RF 82%. LSTM was selected as the operational baseline because Storage F1 was 92% vs DBSCAN's 64%; Travel remains difficult (LSTM 48%, DBSCAN 52%, RF 29%).

The reported 70/15/15 split is grouped by recording-day × setup, with two exceptions split between operators; all recordings from a given operator within a combination remain in one subset. The paper says `GrossSplit.xlsx` documents exact assignments. Feature extraction is performed after partitioning. This is materially stronger than random sample splitting, though only eight setups and the observed workers/layouts are represented.

### B. Assembly Fine Worker Activity Recognition

- Approximately 7 hours and more than one million sensor samples.
- 50 complete centrifugal-pump assembly repetitions involving three workers, over five recording days; participant 3 also contributes a separate 45-minute basic-operation session.
- Two IMUs (dominant hand and upper back), 52 Hz, tri-axial acceleration and orientation/quaternion streams; RFID smart glove at 10 Hz.
- Five classes: pick/deposit, hexagonal screwing, jack screwing, Phillips screwing, and heterogeneous manual/transition activity.
- Models: encoder-only Transformer (76,233 parameters), 1D ResNet (1,106,181), and 1D SqueezeNet (360,325).
- Reported macro/aggregate F1: SqueezeNet 85.2%, ResNet 84.3%, Transformer 82.0%; SqueezeNet Manual-class F1 is 73.5%.

Split protocol: full assembly recordings from Days 1–3 train, Day 4 validation, Day 5 test. Participant 3's separate continuous basic-operation session is segmented into non-overlapping repetition windows and those windows are randomly allocated across subsets. Therefore, despite the day-based split for full assembly, the participant-3 session is not a clean session-held-out test; adjacent windows from that one session may be correlated across partitions. The paper provides `range.xlsx` and `DataSplit.txt` for reconstruction. Training-only statistics are used for standardization; seed 42, Adam, max 300 epochs and early stopping on validation macro-F1.

## Licensing and access gate

The article itself is CC BY 4.0. The authors state that both generated datasets are publicly available at the Zenodo record above. **The dataset-specific Zenodo licence metadata and exact immutable file manifest could not be independently verified in this run.** Do not infer that the dataset files inherit the article's CC BY licence. Consequently this is not yet eligible for the formal data main list, and no raw file is mirrored or redistributed.

No dataset payload was downloaded; no extraction, cleaning, or local SHA-256 was performed. The Zenodo record is retained as the official access route.

## Privacy and reproducibility

The paper says participants consented, sensor data were anonymised, and the identity mapping is not included. Video recordings were temporarily used for annotation and deleted after one week; the public release is sensor/RTLS-oriented, not a release of identifiable video.

Reproduction details include sensor rates, model sizes, seeds, optimizer, windows, split files, training hardware and model-selection rule. A remaining methodological limitation is that only one annotator produced the activity labels. Fine-grained generalisation should be re-evaluated with participant-held-out and complete-session-held-out splits, especially for the participant-3 auxiliary session.

## Related-source deduplication

- FactoryNet is already catalogued as D143; its v4/v5 scope and licence correction have existing audits (including PR #375 and PR #316). No duplicate record is created here.
- The Open Industrial IoT Datasets paper remains a separate data-resource candidate and lacks a quantified AI model benchmark in its reported paper; it is not merged with this worker-activity dataset.

## Decision

**Candidate-only audit.** The study has real industrial activity data and reproducible model comparisons, but formal admission is held pending confirmation of the Zenodo dataset's own licence and immutable release manifest. The strongest research opportunity is robust operator/session transfer rather than reproducing the paper's reported within-campaign scores.
