# Candidate audit — adaptive digital twin for coupled multi-machine electric drives

Audit date: 2026-12-26 (Asia/Shanghai)
Status: candidate paper / experiment audit only; no permanent P/D identifier.

## Primary publication
Somayeh Soroush, Samir Abood, Annamalai Annamalai, Mohamed Chouikha, Turki Nejress, “Experimentally Validated Adaptive Digital Twin for AI-Driven Fault Diagnosis and Predictive Health Monitoring of Multi-Machine Electric Drive Systems,” *Machines* 14(10), 1126 (published 2026-10-01), DOI: 10.3390/machines14101126.
Publisher: https://www.mdpi.com/2075-1702/14/10/1126

## Physical platform and evidence
- Lucas-Nülle coupled SM1–SG–SM2 electromechanical bench: two synchronous motors and one synchronous generator.
- Experimental healthy-state validation is reported across five resistive load conditions (R1–R5, 50–1000 Ω); inverter output-frequency range 0–18 Hz.
- Reported mean tracking RMSE: torque 0.0391 N·m, motor current 0.1079 A, motor voltage 0.4555 V; overall mean NRMSE 4.16%.
- The article describes the physical-to-digital tracking experiment, then evaluates fault detection/classification using model-based injected deviations: +20% current-sensor, +15% voltage-sensor, and −20% torque degradation. These are NOT physically induced faults.
- Classifiers on an eight-dimensional residual/health/operating-point vector: SVM, ANN and an Ensemble. Reported stratified 70/30 holdout test accuracy: Ensemble 98.61%, ANN 98.15%, SVM 97.69%; Ensemble macro-F1 0.9718.
- Prognostic indicator threshold crossings are reported at 1.26%, 12.44%, and 17.37% simulated severity for voltage-sensor deviation, torque degradation and current-sensor deviation. The paper explicitly says this is not a direct RUL estimate.

## Data access, date, scale, licence
- Paper publication date: 2026-10-01; DOI above.
- No independent raw-data repository, immutable dataset version, row/sample count, or downloadable measurement archive was identified in the paper's Data Availability Statement. It says original contributions are included in the article and further inquiries should be directed to the corresponding author.
- The paper is open access; article licence does not create a separate dataset release or establish rights to redistribute unprovided raw instrument logs.
- Consequently, no data archive was downloaded, extracted, mirrored or hashed. The reported five load conditions are operating conditions, not a dataset-size count.

## Reproducibility and leakage/validity audit
- The article gives MATLAB 2026a implementation context and identifies the eight classifier inputs.
- It reports a stratified 70/30 holdout and training-data standardization, but does not provide a public row-level dataset, exact sample count, immutable split manifest, or code sufficient to reconstruct the split.
- The physical test campaign validates healthy-state twin tracking; fault labels for AI diagnosis arise from model-based fault injection rather than independently measured physical fault runs.
- The stratified random holdout may place points from the same operating trajectory/condition in both partitions. No trajectory-, load-condition-, machine-identity-, or acquisition-session-held-out test is documented for the classifier. Treat 98.61% as within-generated-scenario discrimination, not transfer to new machines, sessions, or real faults.
- The title says multi-machine, but the article's detailed experimental results identify SM1 as the monitored motor for the principal tables; avoid assuming a fully independent three-machine fault dataset.

## Disposition
High-interest AI × mechatronics / digital-twin candidate because it connects an experimentally tracked electromechanical bench to residual-based ML. Not a qualifying downloadable dataset entry yet: raw data access, licence, exact sample count and split reproducibility remain unavailable. No P/D identifier and no core-index edit.
