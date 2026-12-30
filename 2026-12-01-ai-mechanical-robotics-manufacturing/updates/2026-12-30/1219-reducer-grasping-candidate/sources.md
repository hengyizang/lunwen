# Sources — reducer-part recognition and robotic grasping

1. PLOS ONE full text and publication metadata (published 2026-12-03; DOI 10.1371/journal.pone.0363830): https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/
2. PubMed record and abstract metrics: https://pubmed.ncbi.nlm.nih.gov/43131345/
3. PLOS/PMC supporting-information description (S1–S5, including original image set, split manifests, training records and code): https://pmc.ncbi.nlm.nih.gov/articles/PMC13833112/pdf/
4. Dataset DOI cited by the article: https://doi.org/10.5281/zenodo.24032239 — resolver could not be independently opened during this audit; do not treat repository version, file manifest or license as verified.
5. PLOS paper states article-level Creative Commons Attribution terms; dataset package license requires separate confirmation.

Key evidence extracted from the article:
- 600 original images; 10 reducer-part classes; 5,976 annotated instances.
- Image split 240/240/120; training-only augmentation to 1,440.
- Five-seed mean mAP@0.5 92.18% ± 0.56%; test mAP@0.5 92.6%.
- 200 robot grasp trials; 84.0% baseline vs 94.0% proposed system.
- Cross-split duplicate screening uses SHA-256 and dHash/layout heuristics; it does not prove physical-specimen-disjoint splits.
