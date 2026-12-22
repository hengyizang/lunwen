# P271 audit — heterogeneous multimodal neural network for metal multiaxial fatigue

**Decision:** eligible as a paper-level AI experiment using existing dataset D247; no new dataset ID. This is a separate 2026 paper and must not be mistaken for a new release of the underlying fatigue measurements.

## Bibliographic record
- Li, Jibin; Han, Jun; Wang, Jun; Ai, Yudi; Lei, Qi. “A Heterogeneous Multi-Modal Parallel Deep Learning Framework for Multiaxial Fatigue Life Prediction of Metals.”
- *Technologies* 14(10), 618 (2026), published 2026-10-01.
- DOI: https://doi.org/10.3390/technologies14100618
- Publisher full text: https://www.mdpi.com/2227-7080/14/10/618
- Article license: Creative Commons Attribution (CC BY), as stated by publisher.

## Actual AI experiment
Three-branch parallel network:
1. DNN over four static material properties (elastic modulus, tensile strength, yield strength, strain-hardening exponent);
2. BiGRU with four-head self-attention over 241-step, two-channel loading sequences;
3. 1D-CNN over the same sequence to capture local patterns.
The target is log10 fatigue life. Training details include PyTorch 2.4.1, AdamW, MSE, batch size 20, maximum 1,000 epochs, early stopping patience 50, and an NVIDIA RTX 4060. The model is reported as approximately 8.34M parameters, ~1 h training and 0.54 ms inference per sample.

The fixed sample-level split reports R²=0.9052, MAE=0.1912 and MSE=0.0600 in log-life units. Ablations include DNN, GRU without attention, 1D-CNN, GRU, and two-branch combinations. Crucially, the paper’s five-fold results do **not** support a stable advantage for the full model: the three-branch model has R²=0.7913±0.0372 versus DNN+GRU at 0.7980±0.0642. The paper also reports elsewhere a 0.9048±0.0010 figure in the five-fold discussion; this conflicts with its Table 2 and concluding summary and should be treated as an internal reporting inconsistency, not silently harmonized.

## Dataset provenance and version
- Reuses D247 / Chen et al., “A deep learning dataset for metal multiaxial fatigue life prediction,” Scientific Data (2024), DOI https://doi.org/10.1038/s41597-024-03862-4.
- The cited dataset version is Materials Cloud v2, DOI https://doi.org/10.24435/materialscloud:ad-xk, published 2024-08-07; the current Materials Cloud archive has a newer v3 record/DOI and reports 1,195 records. Keep the paper’s stated v2/1,167 sample count separate from the newer archive count.
- The paper describes 40 metals, 48 loading paths and 1,167 samples. Each sample has a 241×2 stress/strain loading sequence plus material properties and fatigue-life label.
- The article states no new data were created and points to the 2024 source dataset. The source archive is publicly accessible but its record page does not clearly state a reusable data license; do not mirror or redistribute the raw data absent license clarification.
- The paper itself is CC BY; that does not grant rights to relicense the underlying source measurements.

## Evaluation and leakage/generalization audit
- The paper uses sample-level stratified random 4:1 train/test split and sample-level five-fold CV. It does not hold out material identities, source papers, laboratories or experimental campaigns.
- Material identity therefore overlaps train/test. This estimates interpolation among represented materials, not generalization to an unseen alloy. Repeated specimens or related records from a common source campaign may also remain correlated across folds; the article does not publish a specimen/source-group split manifest.
- A more defensible follow-up should group by material-condition domain and, where recoverable, original source paper/lab/campaign; report leave-one-material-out and source-study-held-out metrics, plus per-material uncertainty.
- The article does not provide a dedicated code/model artifact DOI in its data statement. Hyperparameters and software are partly described, but exact seeds, complete training code and a frozen split manifest are not established from the article.

## Reproducibility status
**Partial.** Raw data are accessible from the official Materials Cloud source, but the source-data license is unclear; the article supplies substantial model details but not a complete executable release or fixed split IDs. No source data were downloaded or copied in this audit. No checksum is claimed.

## Relation to existing work
- P236 already covers Seidi & Kaviari (2026), DOI 10.1186/s40323-026-00334-9, on the same underlying D247 data with LSBoost/XGBoost/Deep Forest.
- PR #307 already audits the September 2026 Zenodo LOMO reproducibility artifact (DOI 10.5281/zenodo.22973713) and cross-material evaluation. Do not create a second dataset record for that artifact.
- This P271 record is a distinct paper/model experiment, not a new dataset release.
