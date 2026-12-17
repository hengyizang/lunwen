# Additional candidates screened — 2026-12-17

## Deep drawing inline defect classification — not admitted to main list

Paper: Papdo Tchasse, Mathias Liewald & Kim Rouven Riedmüller, *Inline monitoring of the part quality of deep drawing processes using vibration sensors and machine learning*, Scientific Reports, DOI 10.1038/s41598-026-83898-1; first online 2026-12-14 (Article in Press). Publisher full text: https://www.nature.com/articles/s41598-026-83898-1

Actual experiment: Aida NST-S2-6300 servo-mechanical press, CR4 sheet, five externally mounted MEMS vibration sensors (10–1000 Hz, 4–20 mA), five draw-in sensors, 40 total strokes. Nine strokes characterize sensor behavior; 31 additional strokes vary blank-holder force (525–875 kN), lubrication (10–100% of 2 g/m²), and spacer height (0–0.5 mm). Six local regions are binary-labeled for fracture/wrinkle. Models: logistic regression, kNN, decision tree, random forest, MLP. 20 ram-position samples per stroke from 140°–170°. Random 80/20 split gives 32 training and 8 test strokes; Bayesian optimization with 10 iterations and 5-fold CV on training. kNN reaches best mean test accuracy 83.33% using VS5; four regions have selected configurations reaching 100%, while W2 tops out at 75%. These are small-sample, single-tool, single-trial-press results; test contains only eight stroke-level examples and no independent press/tool/coil/batch holdout. Random stroke split can leak shared tool, material, press and sensor calibration signatures. The abstract's blanket “100% defect classification” must not be read as aggregate test accuracy.

Data availability: authors state data are sensitive and available only from corresponding author on reasonable request. Thus no public raw data, no fixed downloadable version, no redistribution permission. Article CC BY 4.0 does not license the underlying measurements. Candidate only; no P/D identifier.

## Circular lithium-ion battery production digital-twin dataset — data descriptor only

Paper: Khezri et al., *Digital Twin–Based Benchmark Dataset for Predicting Material and Performance Outcomes in a Circular Lithium-Ion Battery Production*, Scientific Data, DOI 10.1038/s41597-026-08539-8; published 2026-12-11. Publisher: https://www.nature.com/articles/s41597-026-08539-8

The descriptor reports 10,000 distinct FlexSim scenarios with material reuse/waste, cell reject/repair/scrap and production-performance outputs. The article itself is a data descriptor, not a demonstrated AI experiment; no verified model training/test benchmark was found in the paper evidence reviewed. Its article CC BY-NC-ND 4.0 is not automatically a dataset license. Candidate for future applied AI work, not eligible for the main list yet.
