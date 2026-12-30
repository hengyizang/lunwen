# Sources — Worker Activity Recognition candidate

All factual claims in this audit are grounded in the following publisher, full-text, and author-designated data sources. GitHub is not used as a research evidence source.

1. Publisher full text, *Sensors* 26(20), 6665 (published 2026-10-21), DOI 10.3390/s26206665: https://www.mdpi.com/1424-8220/26/20/6665
   - Abstract and dataset scale: https://www.mdpi.com/1424-8220/26/20/6665#section-abstract
   - Sensor acquisition, model definitions, training protocol and split design: Sections 4.1–5.2.
   - Data availability statement: Zenodo record 23266446.
   - Article licence: CC BY 4.0, stated in publisher footer. This is the article licence, not proof of the dataset files' licence.
2. PubMed Central full-text record: https://pmc.ncbi.nlm.nih.gov/articles/PMC13709466/
   - Confirms DOI, publication date and bibliographic metadata.
3. Author-designated Zenodo data record: https://doi.org/10.5281/zenodo.23266446 and https://zenodo.org/records/23266446
   - Cited by the paper's Data Availability Statement. Exact record-level licence, file list, checksums and immutable version were not successfully inspected in this run; no claim is made about them.
4. FactoryNet deduplication context (existing repository audit only; not used as evidence for the new paper): existing PR #375, “Correct FactoryNet v4 scale, licensing and evaluation caveats,” and PR #316, “Update existing D143: FactoryNet v4/v5 release and coverage audit.”

## Key evidence locations in the publisher article

- Publication chronology: page header and Publication History.
- Gross dataset size and setup design: Sections 3.1 and 5.1.
- Fine dataset size and session design: Section 3.2.
- Sensor rates: Section 4.1.
- LSTM, RF, DBSCAN and neural architecture/training details: Sections 4.2.1–4.2.2.
- Split protocol: Sections 5.1–5.2.
- Reported metrics and class-level limitations: Sections 5.1–5.2 and Conclusions.
- Consent, anonymisation, data availability and article licence: end matter.
