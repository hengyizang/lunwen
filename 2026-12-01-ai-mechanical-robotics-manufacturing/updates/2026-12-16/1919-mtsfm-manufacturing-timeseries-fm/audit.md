# P295 — MTSFM manufacturing time-series foundation model audit

Audit date: 2026-12-16 (Asia/Shanghai)

## Paper identity and chronology
- Jongwon Kim et al., “MTSFM: A Manufacturing Time-Series Foundation Model from Heterogeneous Industrial Data.”
- arXiv:2612.21660v1; first submitted 2026-12-14 07:29:20 UTC. arXiv-issued DOI 10.48550/arXiv.2612.21660 is pending DataCite registration in the arXiv record; no journal DOI or peer-reviewed venue verified in this run.
- This is a new paper, not a new unified data release. The 65 source datasets are older public collections, and the two industrial case-study datasets are proprietary. Do not create a D-number for the aggregate corpus.

## Pretraining corpus
- 105 public candidate datasets screened; 34 excluded, 6 reserved for downstream evaluation, 65 used for pretraining across 11 ISIC manufacturing divisions.
- Final corpus: 12,063,332 training windows + 750,923 validation windows; 1,574,434,717 total observations; 30.05 GB source files. Each window is one channel from one segmented record, 512 steps, stride 512 (non-overlapping).
- Data sources include KAMP, NASA PCoE, IMS/XJTU-SY bearings, Bosch CNC, PHM challenges, UCI and other provider-hosted collections. There is no single downloadable MTSFM 30.05 GB package or aggregate licence. The authors state the 65 datasets are publicly accessible and list individual providers in Appendix A.3; permissions remain source-specific.
- Liquid-Sugar and Chemical Machinery plant records are proprietary and used under agreement; they are not publicly redistributable and are excluded from any open-data mirror.

## Actual model and experiments
- Backbone: MOMENT-Large, approximately 341M parameters; RevIN + patch embedding + 24-layer T5 encoder, 16 attention heads. Continual masked-reconstruction pretraining on 65-dataset manufacturing corpus, 512-step univariate windows, patch length 8, mask ratio 0.3, 2 epochs, batch size 2,048, peak LR 1e-5, AdamW, bfloat16.
- Downstream evaluation freezes the backbone and trains task-specific linear probes; 5 random seeds. Public evaluation: 3 forecasting tasks (Coal-Fired Boiler Zhejiang, Tetouan Power, Appliances Energy) and 3 public fault-classification tasks (Tennessee Eastman, Turning Chatter, ZeMA Hydraulic). A fourth fault task (Chemical Machinery) and Liquid-Sugar forecasting are proprietary site case studies.
- Against the general MOMENT-Large backbone, MTSFM reduces average MSE by 3.6% over 3 public forecasting tasks and increases average macro-F1 from 74.1 to 77.8 over 4 classification tasks (the fourth is proprietary). Liquid-Sugar MSE improves from 48.88 (site Multistage Net) to 46.97 using AdaPTS; this is not an open-data result.
- Fault task units are records, not random windows: TEP simulation run; Turning chatter cutting-test segment; hydraulic 60-s load cycle; Chemical Machinery label episode. The authors explicitly warn random window splitting within one record inflates scores.

## Public evaluation data: original sources and terms
1. Coal-Fired Boiler Zhejiang: 86,400 samples at 5 s, 30 variables, 2022-03-27 to 2022-04-01; original dataset descriptor DOI 10.1038/s41597-025-05096-4; author Figshare record is linked from the article. CC0 is indicated for the Figshare data package; verify record version before copying.
2. Tetouan Power: 52,417 ten-minute observations, 3 zone power targets, UCI DOI 10.24432/C5B034, CC BY 4.0.
3. Appliances Energy Prediction: UCI DOI 10.24432/C5VC8G, CC BY 4.0; 19,735 observations in the source record; 10-min sampling.
4. Tennessee Eastman: Harvard Dataverse DOI 10.7910/DVN/6C3JR1, V1 (2017); 500 independent runs per normal/fault condition in source description. Licence is the dataset's custom public-domain-style terms, not a generic CC0 assumption; see existing D197 audit.
5. Turning Dataset for Chatter Diagnosis: Mendeley DOI 10.17632/hvm4wh3jzx.1, v1, published 2019-05-29, CC BY 4.0; raw multi-sensor turning signals with four labels; paper uses 101 cutting experiments and 3 classes.
6. ZeMA Condition Monitoring of Hydraulic Systems: UCI DOI 10.24432/C5CW21, 2,205 cycles, 60 s each, CC BY 4.0; also Zenodo DOI 10.5281/zenodo.1323611 v1 (2018-04-26), CC BY 4.0. MTSFM uses 100 Hz pressure/power inputs and excludes temperature channels used to derive the cooling-efficiency label.

The dataset versions and licences above describe the original sources, not the MTSFM preprocessing snapshot. The paper does not publish per-file hashes or an immutable 65-source corpus manifest.

## Split, leakage and limitations
- Pretraining corpus: records segmented by physical unit, operation or test before windowing; 512-step non-overlapping windows. Validation uses the last portion of each channel segment (nominal 2%, actual 5.86% because at least one window is reserved when n>=2). No validation-based checkpoint selection or early stopping.
- Forecast tasks: chronological 8:1:1 splits.
- Public fault tasks: all windows from a record kept in one split. TEP uses run-level splits; Turning uses cutting-test segment; Hydraulic uses 60-s cycle.
- Chemical Machinery exception: nine normal machine episodes split whole, but rare fault episodes are split chronologically 60/20/20 because only one or two episodes exist per fault type. This is a meaningful within-episode temporal dependence risk; do not describe all four fault tasks as fully record-disjoint.
- Pretraining source overlap with downstream tasks: six public evaluation datasets are explicitly held out from the 65-dataset pretraining corpus; verify provider-level identity and derived copies before reproducing. The paper excludes dataset identifiers/labels/status columns from inputs.
- The model's 65-source corpus, preprocessing code, checkpoint and full training scripts were not found as downloadable artifacts in the paper's Data Availability statement; reproducibility is therefore partial, despite detailed methods and public upstream data.
- No raw data were downloaded, extracted, cleaned, mirrored or hashed in this run. This record indexes a reproducible paper protocol and its public original evaluation sources, not a newly released corpus.

## Research value
This is the strongest new smart-manufacturing paper found in this run: it gives a unified industrial time-series foundation-model experiment spanning process forecasting and mechanical fault diagnosis. Its 65-dataset pretraining corpus is promising but not independently rebuildable from a pinned manifest yet. The real contribution is the careful segmentation and record-level evaluation protocol, not just the reported aggregate gains.
