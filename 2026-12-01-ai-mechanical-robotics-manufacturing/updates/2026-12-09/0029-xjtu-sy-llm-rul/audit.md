# 2026-12-09 — XJTU-SY cross-bearing LLM RUL audit

## New paper P231
Kai Wang, Meng Yan, Daqian Yu, Gaoping Xu, Yize Sun. “Bearing Remaining Useful Life Prediction and Maintenance Decision Support Using a Large Language Model.” *Applied Sciences* 16(21), 10864 (publisher page date: 2026-11-02). DOI: https://doi.org/10.3390/app162110864

Publisher full text: https://www.mdpi.com/2076-3417/16/21/10864

### Actual AI experiment
- DeepSeek-R1-0528-Qwen3-8B, 4-bit QLoRA/SFT; two distinct RUL readouts: generated numeric token and a learned regression head.
- Inputs are engineered causal vibration descriptors (RMS, envelope peak, spectral band power), operating condition, Online Health Indicator and its increments. The LLM is not trained directly on raw vibration.
- Baselines: ExtraTrees, GBDT, MLP, LSTM, GRU, TCN and compact Transformer.
- Dataset: 15 XJTU-SY LDK UER204 bearings, three speed/load conditions, 9,216 one-minute observations. Each observation contains two 1.28-s vibration channels sampled at 25.6 kHz (32,768 samples/channel).
- Five bearing-disjoint folds; each fold has 9 train / 3 validation / 3 test bearings, stratified by condition; every bearing is test exactly once. Three LLM seeds (42, 2026, 3407).
- Test seed 42: LSTM best sample-pooled normalized MAE 0.134; direct-token LLM best bearing-equal MAE 0.174. Three-seed temporal projection reduced overestimation proportions above 0.1 and 0.2 by 35.762% and 55.666%.
- Median batch-one end-to-end LLM inference latency: 10.744 s/observation on RTX 3090.

### Interpretation and leakage audit
This is a materially useful cross-bearing evaluation, not cross-condition transfer: every fold trains on all three operating conditions. It is one bearing type and one accelerated-life rig, not unseen rig/field validation. The target is normalized life fraction, not calibrated minutes/hours; individual bearing lengths vary from 42 to 2,538 observations. The authors explicitly separate online-observable HI from retrospective Offline HI and exclude endpoint/future waveforms/true RUL from model inputs. Five-fold bearing disjointness is the correct independent experimental unit; 9,216 observations are not 9,216 independent bearings. The LLM is not shown to outperform compact baselines consistently: LSTM leads pooled MAE and the token readout leads bearing-equal MAE. No calibrated uncertainty is supplied.

### Reproducibility and license
Publisher provides Source_code.zip, configurations/reference environment and machine-readable Numerical_evidence.zip as supplementary files; article is CC BY. Raw XJTU-SY vibration data is separately obtained from its original provider. Official author dataset page: https://biaowang.tech/xjtu-sy-bearing-datasets/ (page states updated 2021-06-29). It provides public download links and asks users to cite the 2020 IEEE Transactions on Reliability paper DOI 10.1109/TR.2018.2882682. It states 15 complete run-to-failure bearings, two PCB 352C33 accelerometers, 25.6 kHz, 32,768 points per channel and one acquisition per minute. The data page does not specify a standard open-data license or grant redistribution rights; do not mirror or redistribute raw files without clarification.

## New dataset index D243
XJTU-SY Bearing Datasets, original author page above. Dataset is historical; page update 2021-06-29 is not treated as first-publication date. Dataset DOI is not assigned on the original author page. Do not confuse the cited 2020 paper DOI with a dataset DOI.

## Related reproducibility artifact (not a new raw-data record)
Mendeley Data v1, published 2026-11-10, DOI 10.17632/tf7cgfp6br.1, CC BY 4.0: https://data.mendeley.com/datasets/tf7cgfp6br/1. It contains 40 indexed files, derived bearing-level analysis tables and five Python standard-library scripts to recompute evaluation-dependence analyses from XJTU-SY and PHM2012-PRONOSTIA experiments. It explicitly excludes raw vibration, training code, checkpoints and full prediction arrays; scripts recompute summary analyses without model training. It is a useful audit artifact, not a substitute for raw data or an independent AI training benchmark, so no separate D/P ID was assigned.

## Other direction checks
- Smart manufacturing: ISP-AD paper remains a strong candidate but is already referenced in the prior audit trail; CC BY-NC-SA 4.0 only. It contains 312,674 fault-free patches and 246,375 defective patches (245,664 synthetic, 711 real). No duplicate record created.
- Robotics/mechatronics: GD-HDD remains a promising real harmonic-drive dataset (12 conditions, 7 single, 3 dual, 1 triple compound fault groups), but its paper is primarily dataset/review publication and no fully documented AI benchmark result was verified in this pass; no new entry.
- FORGE remains gated by Hugging Face access conditions and placeholder license metadata; no redistribution.
- KU Leuven Motor-Bearing dataset remains an existing record, no duplicate.

No raw datasets were downloaded, extracted or redistributed in this pass; no new SHA-256 was claimed. No independent subagents were actually launched and no dedicated Exa endpoint was available; research used fresh academic search, publisher full text and original author/institutional data pages.
