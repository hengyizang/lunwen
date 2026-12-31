# Sources — Mini Wheelbot Dataset audit

All factual claims in the paired audit were checked against these primary or institutional sources on 2026-12-31.

1. arXiv paper, first-public v1 (2026-01-16): https://arxiv.org/abs/2601.11394
2. Zenodo dataset v2, DOI 10.5281/zenodo.18260659, live record, file size, MD5 and CC BY 4.0 license: https://zenodo.org/records/18260659
3. Earlier Zenodo dataset record v1, DOI 10.5281/zenodo.18234245: https://zenodo.org/records/18234245
4. RWTH dataset companion software page: https://github.com/wheelbot/dataset
5. NLM Dataset Catalog entry for the v2 Zenodo DOI and CC BY 4.0 metadata: https://datasetcatalog.nlm.nih.gov/dataset?q=0001956818

## Date and version handling

- Paper first public date is taken from the arXiv v1 record, not the Zenodo dataset creation date.
- Dataset v2 is identified by its own Zenodo DOI 10.5281/zenodo.18260659; the older v1 DOI is not substituted.
- Zenodo exposes “Published 2026 | Version v2” and technical Created/Modified 2026-01-19. No more exact v2 public-release timestamp is asserted.
- Paper corpus size (about 11 GB) and Zenodo downloadable archive (3.9 GB) are reported separately.
- Zenodo's MD5 is publisher metadata only; no local SHA-256 was computed.
