# P287 / D497 — Learning-augmented robotic automation for real-world manufacturing

Date: 2026-12-15 14:19 Asia/Shanghai

## Publication identity and dates
Yunho Kim, Van Quan Nguyen, Taewhan Kim, Young Jin Heo, Joonho Lee. “Learning-augmented robotic automation for real-world manufacturing.” Nature Communications (2026), DOI: https://doi.org/10.1038/s41467-026-79488-4.
Publisher record: received 2026-04-24; accepted 2026-10-21; published online 2026-12-12 as an Article in Press. The arXiv preprint was first submitted 2026-04-24 (arXiv:2604.22235); the 12 December date is the peer-reviewed publisher publication, not the preprint date.

## Actual AI system and experiment
A hybrid industrial automation stack combines learned task controllers (imitation learning with a success-detection mechanism and DAgger iterative improvement) and a neural 3D safety monitor. The safety stack predicts collidable regions and schedules robot speed; conventional fixed-waypoint/visual-servoing stages remain in the task scheduler. It automates deformable cable insertion and soldering on an electric-motor production line.

Reported deployment: less than 20 minutes of real-world demonstration data per task; continuous operation for 5 h 10 min; 108 motors produced; 99.4% product-level QC pass rate. The paper reports near-human takt time and reduced cycle-time variability. This is a rare real production-line evaluation, not only a simulation benchmark.

## Data access, license and limits
The publisher provides “Supplementary Data 1” (XLSX), containing source data underlying Figure 5: individual human/robot cycle-time measurements and participant-level blind Top-2 preference-test results. The article is CC BY 4.0 (third-party material may have separate terms). This is recorded as D497, a supplementary outcome-data artifact, not the model training dataset.

Critical limitation from the paper's data-availability statement: model weights and training datasets are not publicly available because they are specific to the dedicated hardware setup and have limited standalone utility without it. Reusable software modules for imitation-learning data collection, training, deployment and DAgger are released under Apache-2.0 at https://github.com/neuromeka-robotics/neuromeka-il; this software release does not make the proprietary training data or weights open.

The publisher's article page exposes the XLSX supplementary-data link, but the current execution environment could not resolve the download host. Therefore no file bytes, sheet/row counts, file size, extraction, cleaned subset or SHA-256 are claimed. The dataset entry records the exact publisher landing page and the content scope that the publisher states; it must not be represented as a fully reproducible training corpus.

## Reproducibility / evaluation unit / leakage
The physical deployment unit is the produced motor (108 products), with cycle-time measurements and participant-level preference outcomes. The abstract does not provide an independent production-batch holdout or cross-factory split. Do not infer statistical independence from the 108 motors alone. The paper's deployment demonstrates sustained system operation and quality outcomes, but because model weights and training data are unavailable, full training replication and data-leakage audit cannot be performed from the public materials.

## Redistribution decision
No supplementary workbook was mirrored: its binary could not be retrieved in this run. The paper's CC BY 4.0 notice permits reuse with attribution, subject to third-party exceptions, but redistribution is deferred until the actual XLSX and any embedded third-party restrictions can be inspected. No SHA-256 is generated.
