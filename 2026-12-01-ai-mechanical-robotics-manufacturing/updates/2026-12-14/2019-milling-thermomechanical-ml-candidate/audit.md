# Candidate audit — AI-assisted multisensor milling thermomechanics

Status: candidate only; no P/D identifier.

## Primary paper
Zawada-Michałowska et al., “Artificial intelligence-assisted multi-sensor system for measuring thermomechanical interactions in milling,” Journal of Intelligent Manufacturing. Version of record published 2026-12-09. DOI: https://doi.org/10.1007/s10845-026-03043-7

Publisher full text: https://link.springer.com/article/10.1007/s10845-026-03043-7

## Verified experiment
Curved-surface milling, two- and three-flute end mills. 200 runs: 50 distinct controllable parameter combinations, each measured four times. Inputs are five controllable process parameters; targets include cutting-force components Fx/Fy and cutting-zone temperature Tc. XGBoost compared with response-surface methodology (RSM). Reported hold-out Fx: R²=0.961, MAPE=8.84%; Fy: R²=0.814, MAPE=18.3%, versus RSM R²=0.498. Temperature model R² ranges 0.62–0.76. Primary evaluation uses repeated 5-fold CV ×2; stability analysis uses 50 independent random 80/20 run-level splits. The paper explicitly says these estimate new runs at characterized parameter combinations; extrapolation to unseen combinations is a separate check.

## Data/access/rights
Publisher data statement: “Data will be made available on reasonable request.” No public raw data archive, dataset DOI, version, file manifest, or data licence was found. The article is CC BY 4.0, but this does not license the underlying raw measurements. Do not mirror article tables as raw data.

## Reproducibility and leakage cautions
- Experimental unit is a run, not an individual sensor sample; the paper's repeated measurements at the same 50 parameter combinations create dependence across runs.
- The run-level split avoids putting samples from one run in both train and test, but random splits can still place repeated runs from the same parameter combination in both sets. Treat the result as interpolation at known combinations, not independent unseen-process generalization.
- Ask authors for raw sensor traces, run/combination IDs, exact split indices, thermocouple calibration, and model scripts before promoting.
- Article's open licence covers article content only.

## Decision
High-quality recent AI × mechanical/manufacturing experiment, but fails mandatory public raw-data/access/licence gate. Candidate only; no P/D ID and no core-index change.
