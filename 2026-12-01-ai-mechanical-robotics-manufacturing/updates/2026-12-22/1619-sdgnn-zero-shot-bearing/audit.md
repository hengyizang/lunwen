# Audit: SD-GNN zero-shot rolling-bearing diagnosis

## Bibliographic chronology
- Title: Semantic-aware Dynamic Graph Neural Network for zero-shot rolling bearing fault diagnosis
- Authors: Gangjin Huang, Yuhao Zhang, Yichuan Ding, Weigang Fu, Changbo He, Junheng Fu
- Journal: Measurement Science and Technology
- DOI: 10.1088/1361-6501/aebfb3
- Publisher record: received 2026-05-30; revised 2026-07-31; accepted 2026-11-09; published 2026-12-18.
- Do not substitute the acceptance date or a future issue date for the first online publication date.

## Actual AI method and reported evidence
The publisher abstract describes a semantic-aware dynamic graph neural network (SD-GNN). Fault descriptions are embedded using pretrained BERT. A heterogeneous graph contains sample, attribute and class nodes. A gate-controlled fusion mechanism combines Gaussian-kernel similarity in feature space with cosine similarity in semantic space. Training uses attribute-prediction and semantic-alignment losses. The stated zero-shot protection removes unseen-class node features and associated attribute-class edges during training.

Publisher-reported mean accuracies:
- CWRU: 97.72%
- WTPB: 86.38%

Ablation studies and comparisons with other zero-shot learning methods are stated in the abstract. Exact comparator names, per-class values, sample counts, confidence intervals and run counts were not available in the accessible publisher abstract.

## Source data
### CWRU
Official Bearing Data Center: https://engineering.case.edu/bearingdatacenter
The official overview states that experiments used a 2 hp Reliance Electric motor; acceleration was measured near and remote from bearings; EDM-seeded defects covered inner race, rolling element and outer race; load range 0–3 hp and speed 1797–1720 rpm. The inspected official page did not state a data redistribution licence. Preserve source attribution and do not redistribute the files absent a clear grant.

### WTPB
Official Mendeley record: https://data.mendeley.com/datasets/md6hnhpv3b/1
- Title: Vibration and acoustic data of pitch bearing in wind turbines under time-varying load for fault diagnosis (Cond_3)
- Version: 1
- Published: 2025-02-17
- DOI: 10.17632/md6hnhpv3b.1
- Licence: CC BY 4.0
- Proportionally scaled pitch-bearing precision-machining platform; 11 fault types, three loads and two speeds; vibration and acoustic recordings. Faults include crack, wear and spalling, single and compound, artificially introduced on inner/outer raceways and rolling elements.
The 2026 SD-GNN paper therefore uses legacy data; it does not represent a new WTPB data release.

## Split and leakage audit
The abstract asserts a strict unseen-class zero-shot setup and explicit removal of unseen-class graph information. This is positive, but it does not disclose:
- which fault classes are held out in each dataset;
- whether semantic descriptions of unseen classes are allowed at inference and how they are constructed;
- number of zero-shot folds/seeds and whether reported means are across classes, folds or runs;
- exact sample/window counts and whether windows from one original recording are grouped;
- whether CWRU operating loads/speeds or WTPB operating conditions are also held out.

A zero-shot class split is not automatically a cross-machine or cross-condition split. If adjacent/overlapping windows from the same raw recording are divided across train/test, the effective independent unit is the source recording or physical bearing, not the derived window. Treat reported average accuracy as publisher-reported until full text and split manifest are obtained.

## Reproducibility and rights
No source code, model weights, split manifest or per-sample predictions were verified. IOP's page marks publisher copyright with all rights reserved, including AI training and text/data mining; this does not alter the licences of CWRU or WTPB source data. WTPB is CC BY 4.0; CWRU licence remains unstated on the inspected official page. No data were downloaded, extracted, cleaned, mirrored or hashed.

## Decision
Candidate-only audit. Do not assign a P/D number or add a core-index row until the full article's split details and experiment units can be checked. Do not create a new dataset entry for WTPB: it is an existing 2025 source dataset reused by a new 2026 paper.
