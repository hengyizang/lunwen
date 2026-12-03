# Primary-source evidence map

GitHub and the existing local delivery were used only after discovery to check whether the item had already been delivered. They were not used to establish scientific facts.

| Source | Evidence role | Fixed date/version | Retained evidence |
|---|---|---|---|
| [Nature Protocols article](https://doi.org/10.1038/s41596-026-01449-4) | Current protocol identity, 286-sample SVM stage, 14 active-learning loops, 135 fabricated samples, ANN/property/inverse-design task, code-availability claim | Version of record 2026-11-16 | `raw/crossref_protocol.json`, `raw/pubmed_protocol.xml` |
| [Original Nature Nanotechnology paper](https://doi.org/10.1038/s41565-024-01635-z) | Actual robot/ML experiment, SVM suggested-sample success >94%, fivefold ANN training, ~17% MRE, model comparisons and physical validation | Published 2024-03-18 | `raw/crossref_original.json`, `raw/pubmed_original.xml`; full open text at PMC11186784 |
| [Zenodo record 20807885](https://zenodo.org/records/20807885) | Public workbook, record timestamps, fixed DOI, file inventory/checksum, CC BY 4.0 | created 2026-06-23; metadata publication date 2026-11-16; updated 2026-11-24; no explicit version | `raw/zenodo_record.json`, `raw/Dataset.xlsx` |

The Zenodo record is typed as `publication`, not `dataset`, even though its sole file is the model-training workbook. Preserve that metadata distinction.
