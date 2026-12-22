# 2026-12-22 16:19 — SD-GNN zero-shot bearing diagnosis audit

Candidate-only research audit. No P/D identifier is assigned in this batch because the accessible publisher record does not expose enough detail to verify the exact zero-shot class split, per-class sample counts, and reproducible training/evaluation protocol. Existing CWRU and WTPB source datasets are linked rather than duplicated.

## Main candidate

Huang et al., “Semantic-aware Dynamic Graph Neural Network for zero-shot rolling bearing fault diagnosis,” *Measurement Science and Technology*, published online 2026-12-18, DOI [10.1088/1361-6501/aebfb3](https://doi.org/10.1088/1361-6501/aebfb3).

Publisher abstract reports SD-GNN with BERT-encoded fault-attribute descriptions, a three-layer heterogeneous graph (sample/attribute/class nodes), gate-controlled fusion of Gaussian feature-space and cosine semantic-space similarities, and joint attribute-prediction/semantic-alignment loss. Reported average zero-shot accuracies: 97.72% on CWRU and 86.38% on WTPB. Publisher says unseen-class node features are zeroed and unseen-class attribute-class edges removed during training.

## Reused source datasets (paper date and dataset dates are separate)

- CWRU Bearing Data Center: official source describes a 2 hp Reliance motor, seeded EDM bearing defects, acceleration measurements and 0–3 hp loads. The official page does not state a standalone dataset licence in the inspected page; do not assume unrestricted redistribution.
- WTPB: Guo et al., “Vibration and acoustic data of pitch bearing in wind turbines under time-varying load for fault diagnosis (Cond_3),” Mendeley Data v1, published 2025-02-17, DOI 10.17632/md6hnhpv3b.1, CC BY 4.0. Proportionally scaled pitch-bearing platform; 11 fault types, three loads, two rotational speeds, vibration and acoustic files. This is older source data used by a newly published 2026 paper.

## Eligibility status

Promising new paper and actual AI experiment, but candidate-only pending full protocol verification. The publisher abstract gives aggregate accuracies but not exact unseen fault classes, per-class support, baseline table, number of independent runs, signal-window unit, or train/test grouping. Full article access is subscription-gated in the inspected publisher page. No training code or model weights were verified. No raw data were downloaded or redistributed; no local checksum is claimed.
