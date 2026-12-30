# SD-GNN zero-shot rolling-bearing diagnosis — audit

Audit date: 2026-12-30 (Asia/Shanghai)

## Decision
Add the paper as a new research entry (P266). The two underlying datasets are pre-existing resources, not new datasets and not re-numbered here. This qualifies for the research index because the publisher identifies the model, task, quantitative experiments, and direct source-data access.

## Paper identity and dates
- Gangjin Huang, Yuhao Zhang, Yichuan Ding, Weigang Fu, Changbo He, Junheng Fu.
- “Semantic-aware Dynamic Graph Neural Network for zero-shot rolling bearing fault diagnosis.”
- Measurement Science and Technology, published online 2026-12-18.
- DOI: 10.1088/1361-6501/aebfb3.
- Received 2026-05-30; revised 2026-07-31; accepted 2026-11-09; published 2026-12-18. Do not substitute volume/issue metadata for online publication date.
- Publisher page: https://iopscience.iop.org/article/10.1088/1361-6501/aebfb3/meta

## AI experiment
The proposed SD-GNN uses BERT embeddings to encode textual fault-attribute descriptions, a three-layer heterogeneous graph (sample, attribute, class nodes), and a gate-controlled fusion of Gaussian feature-space similarity and cosine semantic similarity. Joint attribute-prediction and semantic-alignment losses are used.

Publisher abstract reports average zero-shot diagnosis accuracy:
- CWRU: 97.72%
- WTPB (publisher data statement spells it WTPB; dataset title uses “pitch bearing”): 86.38%

The publisher states that ablations and comparisons with other zero-shot-learning methods were conducted. The publisher abstract does not expose the full numerical baseline table, class-wise results, or complete split manifest; do not infer these.

## Source data, dates, scale, access and licensing
1. CWRU Bearing Data Center
   - Official access: https://engineering.case.edu/bearingdatacenter
   - The paper cites DOI 10.1016/j.ymssp.2015.04.021 for the dataset.
   - Direct official access is identified by the publisher. A clear dataset-level redistribution licence was not verified in the available official page evidence; treat redistribution rights as unspecified and do not mirror.
   - Dataset size/version: not stated in the publisher data-availability statement; retain the official source rather than inventing a count.

2. Wind-turbine pitch-bearing vibration/acoustic dataset (WTPB)
   - Mendeley Data v1, published 2025-02-17; DOI 10.17632/md6hnhpv3b.1.
   - Official record: https://data.mendeley.com/datasets/md6hnhpv3b/1
   - Dataset description: proportionally scaled pitch-bearing test platform; vibration and acoustic recordings covering 11 fault types, three loads, two rotational speeds, and single/compound faults. Faults include crack, wear and spalling at inner/outer raceways and rolling elements.
   - Licence: CC BY 4.0 on the Mendeley record.
   - File-level byte size and exact sample/channel counts were not exposed in the retrieved record; do not fabricate them.

## Split/leakage and reproducibility cautions
- The publisher abstract says unseen-class node features are zeroed and all associated attribute-class edges are removed during training, explicitly to prevent semantic graph leakage.
- The public publisher page does not disclose the complete class split, sample counts per split, sensor channels, windowing, random seeds, or training code. These are still required for an exact reproduction.
- A strict zero-shot claim should be audited at the class level: unseen class labels/attributes must not enter training through graph edges, text prompts, normalization, feature selection, or tuning.
- The two datasets represent different physical settings. Results should not be pooled as if they were one common benchmark or one common sensor distribution.
- This paper is a new 2026 study using older public datasets. Dataset publication dates remain separate from paper publication date.

## Data handling
No raw files were downloaded, extracted, cleaned, mirrored, or re-distributed in this round. No local SHA-256 was generated. The official Mendeley licence is recorded as published metadata; it is not a claim that files were locally verified.
