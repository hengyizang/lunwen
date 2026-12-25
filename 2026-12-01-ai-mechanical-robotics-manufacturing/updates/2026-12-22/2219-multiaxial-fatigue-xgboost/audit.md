# Audit notes

## Evidence hierarchy
1. Publisher full text for publication date, model protocol, reported metrics and data availability.
2. Materials Cloud record for original dataset version, raw scale, files and lineage.
3. Cross-check against the separately released LOMO audit artifact and other fatigue studies.

## Main discrepancy to preserve
The Materials Cloud v2 landing page reports 1,195 data points from 40 materials and 48 loading paths. The 2026 article reports a sequence of filters and ends with 589 rows from 25 materials. These are different counting stages, not conflicting totals: 814 valid multiaxial paths were initially loaded, 353 invalid/uniaxial tests removed, 16 missing-data cases removed (798), sinusoidal filtering left 642, and material groups with fewer than 10 tests were then excluded (589). The paper's wording “589 experiments” is the final model table size, not the full archive size.

## Model experiment
- Models: LSBoost, XGBoost, Deep Forest.
- Inputs: 36 physics-informed features derived from eight base feature groups, including stress/strain invariants, energy measures, axial-shear phase difference and material properties.
- Target: log10(cycles to failure).
- Bayesian optimization: 100 iterations per model; internal repeated three-fold CV, 10 repetitions, stratified by material × loading type.
- Held-out test: 20%, 118 samples, from a stratified 80/20 split; feature selection performed on training subset only.
- Reported XGBoost: R² 0.9357, RMSE 0.2351 log10 cycles, MAE 0.1725. These are sample-level random holdout results, not unseen-material results.

## Leakage / generalization review
The joint stratification preserves material and loading-type proportions across train and test, which necessarily permits the same material categories on both sides. The model also uses material properties and material-type encoding. Consequently, the test estimates interpolation among represented material identities. A material-disjoint split is required for a claim of unseen-alloy generalization. A source-study-disjoint split is also advisable because the pooled archive aggregates historical fatigue campaigns from many papers and theses.

## Data rights
Materials Cloud v2 (published 2024-08-07) is marked Dataset Open and exposes a 1.7 MiB ZIP, but its visible “Licenses” section is empty. Open access is not equivalent to CC0/CC BY. No mirroring, extraction or redistribution was performed.

## Other candidates screened
- Chen et al., hybrid symbolic regression + physics-guided NN for fatigue crack growth across 24 geometries (DOI 10.1016/j.engfracmech.2026.112653; Epub 2026-09-29; issue metadata 2026-12-02). Inputs derive from validated phase-field + linear-elastic FE simulations; simulation-domain cross-validation. No independent raw data package/redistribution license verified. Candidate only.
- Ghadar & Fatemi, critical-plane ANN for multiaxial and fretting fatigue (DOI 10.1016/j.ijfatigue.2026.110113; Epub 2026-12-01; issue date listed 2027-04-01). Selected alloys excluded for independent alloy assessment. Full text/data release not verified; do not mistake future issue date for first online date.
- BAM 316L LPBF low-cycle fatigue dataset, Zenodo DOI 10.5281/zenodo.23694926, v1.0 published 2026-10-28, CC BY 4.0. Valuable new experimental dataset, but no qualifying AI experiment on this dataset verified in this run; dataset-only candidate.
- FABEST database v4, Zenodo DOI 10.5281/zenodo.23603840, published 2026-10-23, CC BY 4.0. Version update corrected CSV curve columns for FAB074 and FAB075; it is a real update but no new AI experiment was verified in this run.
- FABEST HCF participant package v2.1.2, Zenodo DOI 10.5281/zenodo.23532147, published 2026-10-21. Blind prediction benchmark package, but AI result not verified.
- D-STANDART v2, Zenodo DOI 10.5281/zenodo.18292837, published 2026-01-23, CC BY 4.0, 2.5 TB current-version data volume; useful raw composite test data but no matching qualifying AI experiment verified here.

## No data processing
No source archive was downloaded. No extracted subset, cleaned data, local checksum, or redistribution artifact is claimed.
