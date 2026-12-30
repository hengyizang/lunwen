# Worker Activity Recognition dataset — Zenodo licence and release-record correction

**Review date:** 2026-12-30 (Asia/Shanghai)  
**Related existing candidate:** PR #434.  
**Decision:** retain candidate status; correct data-access and licence fields. No new P/D identifier.

## Primary paper

Andrea Sbaragli and Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition,” *Sensors* 26(20), 6665 (2026), DOI [10.3390/s26206665](https://doi.org/10.3390/s26206665). Publisher publication date: **2026-10-21** (received 2026-09-21; revised 2026-10-04; accepted 2026-10-19). Article is CC BY 4.0.

## Dataset record correction

The paper's Data Availability Statement points to Zenodo record [10.5281/zenodo.23266446](https://doi.org/10.5281/zenodo.23266446). The live Zenodo landing page identifies:

- Title: *Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU*
- Published: 2026-10-09, version v1; modified 2026-10-20.
- Rights: **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
- Visible downloadable artifact: `WAR_Dataset.zip`, **82.9 MB**, Zenodo-listed MD5 `583700a349432d6e9a311bdac5c72ac4`.
- Zenodo page's aggregate “Data volume” statistic says **2.7 GB**. This is not the listed ZIP transfer size; likely an uncompressed/aggregate storage statistic, but the page does not define the relationship. Keep both numbers with units and do not call them contradictory file sizes.

This resolves PR #434's earlier statement that dataset-specific licence could not be independently verified. The article's CC BY 4.0 and Zenodo's CC BY 4.0 agree. The paper PDF licence does not by itself establish dataset licence; the Zenodo record does.

## Actual data and AI experiments

Two separately collected manufacturing datasets:

1. **RMS Gross WAR:** 814,065 RTLS positioning samples; eight reconfigurable production setups, each repeated on two days; more than 40 workers. Tasks include workstation proximity and logistics activity recognition. Baselines: LSTM, Random Forest and Industrial DBSCAN. Aggregate F1: DBSCAN 87%, LSTM 86%, RF 82%. LSTM is selected as the operational baseline because Storage F1 is 92% versus DBSCAN 64%, not because it wins aggregate F1.
2. **Assembly Fine WAR:** approximately seven hours and more than one million samples; 50 complete pump-assembly cycles by three workers, two IMUs and an RFID smart glove. Transformer, ResNet and SqueezeNet are compared. SqueezeNet F1 85.2%, ResNet 84.3%, Transformer 82.0%; SqueezeNet's Manual-class F1 is 73.5%.

The article gives reproducible model details, including a 278,536-parameter one-layer LSTM (128-sample windows, one-sample stride, Adam, 300 epochs) and CNN/Transformer comparison. The Gross WAR LSTM/RF split is 70/15/15 with recording day/setup grouping; individual operator records remain in one subset in the two explicitly shared day/setup exceptions. Feature extraction occurs after splitting. The repository's `GrossSplit.xlsx` is named as the split reconstruction aid.

For Fine WAR, full recordings from days 1–3 are training, day 4 validation and day 5 test. The separate Participant 3 basic-operation session is segmented into non-overlapping repetition windows and those windows are randomly allocated across subsets. Thus day grouping protects the main full-assembly recordings, but the Participant 3 windows share one participant and one continuous session across splits: do not describe the entire Fine split as participant-independent or session-independent. Adjacent overlap leakage is reduced by non-overlapping windows, but session-specific characteristics may still cross partitions.

## Reproducibility and limitations

- Data artifact is publicly listed, but this run could not download the ZIP because the execution environment's DNS resolution failed. No extraction, cleaning, local SHA-256, or redistribution was performed.
- Preserve the Zenodo-provided MD5 as publisher metadata only; it is not a locally recomputed checksum.
- The visible 82.9 MB ZIP and 2.7 GB Zenodo “Data volume” statistic should both be retained pending clarification of compressed versus aggregate/uncompressed accounting.
- Fine WAR uses only three workers and one separate session for Participant 3. The paper itself calls for further participants, classes, repeated seeds and split sensitivity analysis.
- Gross WAR Travel is difficult (F1 29–52% across models); DBSCAN's aggregate 87% exceeds LSTM's 86%, while LSTM is selected for the Storage KPI.
- No evidence here establishes generalisation to unseen factories, layouts or workers.

## Repository handling

This is a correction to the candidate audit in PR #434, not a new dataset. No data files were copied. No existing file was overwritten. No main index change is required because the item remains candidate-only and already has a pending audit PR.
