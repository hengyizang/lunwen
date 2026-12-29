# IMPACT — primary sources and verification notes

1. **First public paper / full text:** arXiv:2604.10409, v1 submitted 2026-04-12 — https://arxiv.org/abs/2604.10409
2. **Publisher DOI:** ACM Multimedia 2026 Dataset Track, DOI 10.1145/3767308.3838649 — https://doi.org/10.1145/3767308.3838649
3. **Institutional publication record:** Karlsruhe Institute of Technology, online since 2026-11-09, published 2026-11-10; publisher version noted 2026-12-16 — https://publikationen.bibliothek.kit.edu/en/1000200691
4. **Author project page:** https://diwen.ai/IMPACT/ (112 trials, 13 participants, 39.5 video hours, five views, v1.1 release and split protocol).
5. **Official data card:** https://huggingface.co/datasets/KratosWen/IMPACT (v1.1, CC BY-NC-SA 4.0, 201 GB, 2.8 GiB sample, 8.49 MB annotations archive, checksums and bundle coverage).
6. **Version changelog:** https://huggingface.co/datasets/KratosWen/IMPACT/blob/main/v1.1/CHANGELOG.md (annotation and video changes in v1.1).
7. **Annotation archive file page:** https://huggingface.co/datasets/KratosWen/IMPACT/blob/main/v1.1/annotations/IMPACT-v1.1-annotations.zip (8.49 MB; remote SHA-256 published there).

## Key paper sections verified
- Data acquisition and sensor configuration: arXiv HTML, Sections 3.1–3.3.
- Task definitions and splits: Section 4; trial-level S1–S4 grouping and forecasting/retrieval leakage controls.
- Baselines and metrics: Sections 4.3 and 5, Tables 2–5.
- Limits: recovery classes are rare; controlled workstation and two configurations limit deployment generalization.

## Access/redistribution
Dataset assets are CC BY-NC-SA 4.0; code Apache-2.0; third-party components retain their own terms. No source dataset files are included in this audit. An attempted download of the 8.49 MB annotations archive failed; no local SHA-256 was computed.
