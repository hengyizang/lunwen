# Primary-source ledger — P267

1. **IOP Publishing, Version of Record** — *An edge-deployable noise-robust bearing fault diagnosis framework for intelligent condition monitoring*. Published 2026-12-04; DOI 10.1088/2631-8695/aec7a2.  
   https://iopscience.iop.org/article/10.1088/2631-8695/aec7a2/meta  
   Evidence: author list, publication date, model name, two datasets, −5 dB AWGN metrics, Jetson Orin NX latency, and data availability statement. Publisher page says rights are reserved.
2. **Case Western Reserve University Bearing Data Center** — official source data download page.  
   https://engineering.case.edu/bearingdatacenter/download-data-file  
   Evidence: public access to original CWRU bearing recordings. This audit did not establish a dataset-specific CC licence; no redistribution.
3. **IOP issue listing** — confirms article number 235513 and DOI.  
   https://iopscience.iop.org/issue/2631-8695/8/23
4. **Existing repository provenance** — prior CWRU-related D126 record is referenced only to avoid duplicate dataset registration; it was not used as research evidence or as a source for the paper's claims.

## Excluded candidate found during this run

**CrackMNIST v2.1.0** is a substantive data correction released 2026-12-14: reflected samples now invert vertical displacement and signed K_II correctly, and crack-tip masks snap to the nearest interpolation-grid node. The same eight experiments, augmentation parameters and split assignments remain, yielding 8,794 unique observed DIC fields and 70,352 derived samples. Dataset licence CC BY 4.0; code MIT. Version DOI: https://doi.org/10.5281/zenodo.25011840. Official package notes and split counts: https://pypi.org/project/crackmnist/ . The 2026 Scientific Data descriptor (DOI 10.1038/s41597-026-07722-1) documents only machine-readability/supervised-learning sanity checks, without a quantitative held-out AI benchmark in the accessible paper record; its companion symbolic-regression annotation method is not a benchmark of models trained on the released dataset. Therefore it is recorded here as a high-priority candidate/data correction, **not** promoted to the main list under the user's actual-AI-experiment threshold. No CrackMNIST data were downloaded or mirrored.

## Retrieval limitations

No dedicated Exa endpoint or independent sub-agent runtime was available in this run. Evidence was checked against the publisher and original institutional data page; no GitHub/local content was used to select or substantiate the research.
