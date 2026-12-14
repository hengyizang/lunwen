# P268 — Cross-rig and few-shot bearing diagnosis

## Bibliographic record
- Chenhui Zhao; Wai Yie Leong. “Architectural Behavior in Cross-Rig and Few-Shot Bearing Fault Diagnosis: A Controlled Multidataset Study with MLBA-Net as a Lightweight Reference Model.”
- *Machines* 14(12), 1429. Publisher page date: 2026-12-01. DOI: https://doi.org/10.3390/machines14121429
- This is a December issue article with an explicit publisher page date of 1 December 2026; use that page date rather than infer from issue metadata.

## Actual AI experiment
- Nine architectures, including MLBA-Net (548,874 parameters; convolutional time-frequency stem, parallel bidirectional Mamba and LSTM branches, gated fusion, band attention and query pooling).
- Three measured vibration datasets: CWRU, Paderborn University (PU), Southeast University (SEU); six directed source→target transfers; target support k=0,1,5,10,20 labeled windows per fault group; ten paired seeds (42–51).
- Main metric is group Macro-F1. Across 216 model-pair comparisons from k=0 to k=20, 106 mean differences change sign; 89 changes survive direction-wise Holm correction, but only 31 show corrected opposite advantages at both endpoints. Thus architecture ranking is strongly transfer-direction and supervision dependent, not a universal winner claim.
- MLBA-Net on CWRU→PU: group Macro-F1 0.324, 0.369, 0.402, 0.434, 0.496 for k=0,1,5,10,20 (10 seeds). At k=1 it is not a multiplicity-corrected leader.
- A PU real-damage sensitivity experiment uses 576 test windows. When earlier recordings of the same physical test bearings are available during model development, group Macro-F1 is 0.864–0.916; with those bearing identities held out it falls to 0.378–0.436. Training-set size also differs, so this is an important physical-entity dependence warning rather than a pure causal estimate.
- A separately retrained LSTM-only MLBA-Lite is not statistically distinguishable from the full model in the limited tested cells; nonsignificance is not equivalence.

## Data and access
- CWRU: official Case Western Reserve Bearing Data Center, MATLAB recordings; drive-end fault signals at 12 kHz (and normal baseline may be 48 kHz); official download page: https://engineering.case.edu/bearingdatacenter/download-data-file. The page exposes the files but does not state a blanket redistribution licence. Do not mirror.
- PU: official Paderborn KAt DataCenter, 32 bearings and four operating settings in the study; 64 kHz housing acceleration. Official entry: https://mb.uni-paderborn.de/kat/forschung/bearing-datacenter. PU dataset is commonly distributed under CC BY-NC 4.0; verify current dataset-specific terms at download.
- SEU: publisher Data Availability Statement points to the Mechanical-datasets bearing recordings; source pointer: https://github.com/cathysiyu/Mechanical-datasets/tree/master/dataset. Treat as source-only access; this audit does not independently assert a redistribution licence.
- These are pre-existing datasets; no new dataset ID is assigned. Their original release dates and versions are not newly established by this paper.

## Split/leakage and reproducibility
- Publisher states PU recording indices and contiguous CWRU/SEU recording blocks are assigned before windowing; 2048-sample windows, stride 1024 (50% overlap), fitting statistics only for standardization. This prevents overlapping windows from crossing the assigned contiguous block boundary.
- The paper itself warns adjacent blocks in one recording can share its vibration signature, and PU recording indices/loads can refer to the same physical bearing. Full replacement-bearing generalization therefore requires bearing-ID-disjoint fitting/calibration/test.
- Supplementary Code_and_Configurations.zip and Results_and_Predictions.zip provide class mappings, split manifests, seeds, seed-level results, predictions and statistical scripts within their documented coverage; raw recordings must be obtained from providers. No intermediate caches or checkpoints included.
- Licence: article is open access under CC BY (article text); this does not grant rights to CWRU/PU/SEU source recordings.
- No raw data were downloaded or redistributed in this run; no local checksum is claimed.

## Assessment
Qualifies as a new AI/mechatronics experimental study using accessible official source datasets and unusually explicit cross-rig protocols. Main contribution is a controlled empirical account of model-rank reversals and bearing-identity leakage, not a claim that MLBA-Net is state of the art.
