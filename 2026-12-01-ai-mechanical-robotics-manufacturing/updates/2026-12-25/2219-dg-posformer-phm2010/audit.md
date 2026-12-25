# DG-PoSFormer / PHM2010 cross-tool wear prediction — candidate audit
Date: 2026-12-25 22:19 Asia/Shanghai
Status: candidate only; no P/D assignment; no core-index change.

## New paper (paper date kept separate from data date)
Wenbo Zhao and Jian Mao, “Cross-Tool Wear Prediction in Milling Using Multi-Sensor Features and a Dual-Gated, Position-Enhanced Transformer,” Machines 14(12), 1412. DOI: 10.3390/machines14121412. Publisher page records published 2026-11-28 (received 2026-10-10; revised 2026-11-23; accepted 2026-11-26). Article CC BY. This is a new paper using the older PHM Society 2010 milling challenge data; it is not a new data release.

## Actual AI experiment
DG-PoSFormer combines a causal dilated TCN, multi-scale convolutional positional embeddings, and multiplicative feature/context gates on attention. It predicts maximum flank wear (µm) for the final pass in a 20-pass input window. Input is 115 pass-level multi-sensor features. Each of three cutters C1/C4/C6 contributes 296 windows; windows are built per cutter and never cross cutter boundaries.

Leave-one-tool-out: two cutters train, one held out; hyperparameters selected by two-fold cutter-wise validation on the two training cutters. Five random seeds, three folds. Mean MAE 4.23 µm, RMSE 5.30 µm, R² 0.981; 32.3% lower RMSE than strongest baseline average. Per held-out cutter RMSE: C1 3.21, C4 5.12, C6 7.58 µm. C6's final 45 passes exceed training wear range. Within-cutter Diebold-Mariano tests p<0.01 for cases 1–2 and p≤0.018 for case 3, but only three physical cutters exist; authors explicitly say this does not statistically establish generalization to all unseen cutters. Six directed single-tool tasks: best MAE/RMSE in five of six.

## Dataset (old source, not new)
PHM Society 2010 PHM Data Challenge, data released 2010-06-02. Official challenge page says six cutter records c1…c6; c1/c4/c6 are training records and c2/c3/c5 are test records. Each file ~800 MB compressed bzip2. Each training record has wear after each cut plus about 300 individual acquisition CSV files; seven channels: 3-axis force (N), 3-axis vibration (g), AE-RMS (V), acquired at 50 kHz/channel. Official challenge page states cutter speed 10,400 RPM, feed 1,555 mm/min, radial depth 0.125 mm, axial depth 0.2 mm. The new paper's LOTO uses only the three official training cutters, not the official c2/c3/c5 test set. Do not confuse this paper's three-fold LOTO result with the original challenge's official train/test split.

Access: official PHM Society page provides direct c1…c6 links. Dataset is old and publicly accessible, but the page does not state a clear data redistribution license. Thus no mirror/subset redistribution pending rights clarification. No files downloaded; no local checksum claimed.

## Leakage / reproducibility notes
- Good: split by complete cutter identity; windows are cutter-local; each window contains target pass plus 19 predecessors, no future pass; hyperparameter selection excludes test cutter.
- Single-tool validation uses five contiguous blocks and discards 19 passes on either side to prevent overlapping windows crossing train/validation.
- Limitation: only three cutters in cross-tool experiment, all nominally same cutting setup; cutter-level uncertainty dominates seed variability. No machine/material/condition-held-out validation.
- Article reports 296 windows per cutter (888 total), not 888 independent physical experiments. Original data contains many acquisition files per cut; don't conflate CSV count, pass count, and model-window count.
- Reproduction needs feature extraction/preprocessing and exact cutter-level data. Publisher article describes model/protocol but no verified public training-code package was found in this audit.

## Admission decision
Candidate paper-quality AI evidence is strong, and raw source data is accessible at the official PHM Society page. However, no explicit dataset license and no independently verified full reproduction package were found. Keep as candidate audit only; no formal P/D number, no core index entry, no data redistribution.

## Sources
- Publisher full text and dates/DOI/CC BY: https://www.mdpi.com/2075-1702/14/12/1412
- PHM Society official 2010 challenge data page and acquisition details: https://phmsociety.org/phm_competition/2010-phm-society-conference-data-challenge/
