# Primary and corroborating sources — P267 / D478

1. Zenodo official dataset record (v1, date, size, rights, experimental description): https://zenodo.org/records/23949914
2. Dataset DOI: https://doi.org/10.5281/zenodo.23949914
3. Paper DOI: https://doi.org/10.1109/LSENS.2026.3714000
4. IEEE Sensors Letters citation metadata: https://ieeexplore.ieee.org/document/ (resolve by DOI; publisher page should be preferred for final citation metadata)
5. Author manuscript / full text copy used to inspect architecture, split protocol, accuracy and latency: https://www.researchgate.net/publication/410268275_Contact_Events_and_Slip_Onset_Detection_Based_on_a_Piezoelectric_Sensing_System_and_Embedded_Machine_Learning

Evidence distinction:
- Dataset scale, v1 date, file size, CC BY 4.0 and hardware/data collection description are taken from Zenodo.
- MLP/1D-CNN architecture, 70/15/15 split, accuracy, embedded latency and memory are taken from the article manuscript.
- The split-leakage concern is an audit inference from the stated order of segmentation and splitting, not an author-admitted defect. It remains conditional because the manuscript does not provide an immutable trial-level split manifest.
