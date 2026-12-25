# Evidence audit — PMSM and servo-drive monitoring

## A. Main paper–dataset candidate: inverter-driven PMSM

### Bibliographic and date identity
- Gurhan Ertasgin and Tolga Yuksel.
- *Leakage-Free Evaluation of Machine Learning and Deep Learning Models for Fault Diagnosis of Inverter-Driven PMSM Drives*.
- Electronics, 2026, 15(23), 5458.
- First publication date shown by publisher: 2026-11-23.
- DOI: 10.3390/electronics15235458.
- This is a new 2026 evaluation paper using older data, not a new 2026 raw-data collection.

### Data provenance and scale
- Original dataset creator: Abdelkabir Bacha.
- Title: *Comprehensive Dataset for Fault Detection and Diagnosis in Inverter-Driven PMSM Systems*.
- Concept DOI: 10.5281/zenodo.14482932.
- Zenodo record describes 10,892 samples, 9 operational conditions, 8 raw measurements, 15 derived features, 10 Hz sampling; CC BY 4.0.
- The 2026 paper states the processed file has 10,892 rows and 26 columns: 8 raw sensor channels, class label, timestamp, and 16 derived quantities. Its model inputs comprise 24 channels excluding label and timestamp.
- Data collection is from a low-power test bench with a PMSM converted from a car alternator, fixed speed 10 rad/s, fixed supply voltage and nominal ambient 25 °C.
- The raw release has one file per class with wall-clock timestamps.

### Version discrepancy
- Zenodo page header and citation metadata identify Version 2.0.
- The same page's descriptive text announces “New in Version 3.0” and names `PMSM-inverter-fault-diagnosis-3.0.zip`.
- The 2026 article cites the concept DOI and says `converted_dataset.csv` was used unchanged.
- Do not silently resolve this contradiction. No version-specific DOI/manifest was confirmed in this run. This blocks definitive version pinning and any mirror.

### AI experiments and reported metrics
- 18 analytical classifiers, 19 deep architectures, and two ensembles.
- Signal representations include five transforms; feature selection and hyperparameter selection are nested within chronological inner-validation splits.
- Blocked 5-fold evaluation; each class block is tested, with a guard band equal to the window length.
- CatBoost: 98.99% accuracy (mean ± SD across folds), 99.33% pooled balanced accuracy, 98.89% pooled macro-F1, MCC 0.9862.
- Five-Transformer ensemble: 98.78% accuracy, MCC 0.9833.
- Random stratified split of overlapping windows raises mean accuracy across the 18 analytical classifiers from 94.95% to 99.49%; six reach 100%.
- Removing temperature channels lowers the best accuracy to 74.09%; temperature-only input still reaches up to 99.24%.

### Leakage and external validity
- Each class was collected as one contiguous recording, with each recording in a different session/time block on one afternoon. Recording order differs from class order.
- The blocked split and guard band reduce adjacent/overlapping-window leakage.
- They do not remove session identity or thermal-history confounding. Temperature baselines are correlated with class recording sequence; the article explicitly reports this.
- No fault class was recorded twice. There is no independent whole-session holdout for each class.
- Thus the results do not establish generalization to new sessions, different drives, operating points, or ambient temperatures.
- The 32-sample guard is described as the least conservative allowed setting; results influenced by temporal proximity should be treated as upper estimates.

### Reproducibility
- Public dataset URL and data licence are stated in the paper.
- The paper gives substantial methodological detail, model families, windowing, nested selection and evaluation procedure.
- A public, pinned training-code release was not confirmed in this audit.
- No raw archive was downloaded; no SHA-256 calculated.

## B. Related recent servo dataset update — data-only, not a qualifying AI experiment
- Zhilevski, Slavov & Yordanov, *Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor*.
- Mendeley Data V14, published 2026-12-14; DOI 10.17632/g28trvywnx.14.
- Related Data in Brief paper DOI: 10.1016/j.dib.2026.113451; collection date Aug 2026, electronic publication 2026-11-19.
- 3PI12.06 brushed PM DC servo motor; up to 13 speed setpoints; 8 conditions; 98 condition × speed operating points.
- Four modalities: armature-current BIN, vibrometer WAV (44.1 kHz/16-bit/stereo), smartphone M4A, vibrometer spot XLS.
- 386 repository files are reported in the associated article (98 BIN, 98 WAV, 98 M4A, 91 XLS and one STP) plus metadata, README, licence and quality folder.
- CC BY 4.0.
- Important quality caveats: one current file is incomplete; seven low-speed spot-measurement files are missing; 94/98 vibrometer waveform files have some clipping (maximum 0.93% of samples); sensors were recorded sequentially, not synchronously; each operating point was recorded once. Do not treat modalities as synchronized sample-level pairs or split segments as independent observations.
- This is a useful new V14 data release, but the descriptor paper does not itself report a qualifying AI benchmark. Keep separate from the PMSM AI paper.

## C. Screened but excluded
- *Cross-Condition Industrial Robot Fault Diagnosis* (Processes, first publication 2026-11-25, DOI 10.3390/pr14233791): reports 90.41% mean accuracy for cross-load transfer, 85.20% for cross-speed transfer and 71.92% for combined load/speed transfer. However, its data statement says data are available from the corresponding author upon reasonable request, not as an accessible public raw-data release. Exclude from main paper–dataset list.
- *Structured Reinforcement Learning for PID Gain Adaptation with Command Shaping in Six-Joint Servo Control* (online 2026-12-10, DOI 10.32604/cmc.2026.091562): DDPG adjusts PID gains in six-joint servo control and includes PyBullet UR5 tracking; matched fixed-gain PID with the same command shaping outperforms retained DDPG on aggregate tracking metrics. Data are available from the corresponding author upon reasonable request. Exclude from main list.
- *Hybrid Method for Fault Diagnosis and Localization in Induction Motors* (Machines, 2026-11-19, DOI 10.3390/machines14111381): autoencoder ensemble trained only on healthy data; public SUSU-IMMF DOI 10.5281/zenodo.23046466. The publisher reports experimental evaluation, but the data record's version, file scale and data licence were not confirmed in this run. The peer-review report also raises a window-count discrepancy (4,266 expected vs 4,290 shown) and asks for variability, false-alarm rates and leave-one-frequency/load-out robustness. Keep as a separate candidate pending dataset and evaluation audit; do not duplicate its related Russian-language article (DOI 10.14529/cmse260401) as an independent experiment without checking overlap.

## Decision
One high-value AI × mechatronics paper–dataset pairing is documented as a candidate with explicit caveats. Formal P/D numbering is withheld because the Zenodo version ambiguity and session confounding are material. The DC servo V14 update is recorded separately as a data-only update. No core-index mutation or raw-data mirror is made.
