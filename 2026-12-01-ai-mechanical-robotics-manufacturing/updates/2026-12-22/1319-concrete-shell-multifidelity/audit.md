# Audit — ConcreteShellFEA and multi-fidelity thin-shell surrogates

Date: 2026-12-22 (Asia/Shanghai). Scope: AI × mechanical engineering — structural mechanics / FE surrogate modelling.

## Accepted records
- P266 / D477 / D478: Pollet, Shepherd & Hawkins, “Multi-Fidelity deep learning for predicting the nonlinear buckling behaviour of concrete thin-shells”, Engineering Applications of Artificial Intelligence 174 (2026), 114490, DOI 10.1016/j.engappai.2026.114490. First online 2026-03-21; issue publication 2026-06-15.
- P267 / D477 / D479: Pollet et al., “Fast structural analysis of concrete thin-shells using deep learning”, Computers & Structures 320 (2026), 108042, DOI 10.1016/j.compstruc.2025.108042. First online 2025-11-20; formal issue publication 2026-01-31.

## Actual AI experiments
These are computational mechanics experiments, not physical test-rig experiments. ANSYS 2021 R1 generated the finite-element response data.
- D477: 20,000 perfect-shell linear-FEA cases; 20,000 imperfect-shell linear-FEA cases; 25,000 perfect-shell nonlinear-FEA collection entries, explicitly comprising 20,000 linear and 5,000 nonlinear solutions.
- P267 compares MLP, CNN and GNN for buckling-factor and stress-field prediction; the University repository reports errors below 0.31% for buckling and below 0.51% for peak stress.
- P266 uses 20,000 low-fidelity linear-eigenvalue FE cases and 5,000 high-fidelity nonlinear FE cases. Sequential and transfer-learning multi-fidelity MLPs are compared with a single-fidelity baseline. Reported nonlinear-buckling MAE is consistently below 0.65%; inference is reported as more than 97,000 times faster than average nonlinear FE analysis.

## Data and licenses
- D477: Bath Research Data Archive DOI 10.15125/BATH-01519, version 1, published 2026-02-09, CC BY 4.0. 28 ZIP parts (roughly 4–13 GB each) and Python loaders. Formats include HDF5, CSV, PyTorch graph files and image arrays.
- D478: Bath DOI 10.15125/BATH-01533, version 1, published 2026-03-21. Models 832 MB, predictions 164 kB; data/results CC BY 4.0; Python scripts MIT.
- D479: Bath DOI 10.15125/BATH-01504, version 1, published 2026-02-09. Models 213 MB, predictions 3 GB; data/results CC BY 4.0; Python scripts MIT.

## Reproducibility and leakage audit
- Bath README documents ANSYS 2021 R1 and directory layout. Model archives include loaders, model classes, metrics, training/evaluation scripts and requirements.
- Public metadata does not expose a stable sample-ID train/validation/test manifest. Scripts are available for inspection, but this run did not execute them.
- All tabular/image/graph representations derived from one shell geometry must remain in the same split. For multi-fidelity work, related low- and high-fidelity simulations of the same geometry must be grouped together; otherwise geometry leakage can inflate test performance.
- Results are within the generated simulation design space, not validation against independently manufactured concrete shells or field measurements. Extrapolation to unseen geometric families, imperfection distributions, boundary conditions and material models remains unproven.
- Do not count 65,000 as 65,000 nonlinear runs: only 5,000 are nonlinear FE solutions. The 20,000 + 5,000 multi-fidelity pair is not an additional set of physical experiments.

## Data handling
No binary archive was downloaded, extracted, redistributed or mirrored. The source archives are multi-GB per part; no local SHA-256 was generated. Official links are retained. No independent model execution is claimed.

## Decision
Accepted as high-quality simulation-data plus actual AI surrogate experiments. The multi-fidelity paper is the primary new record; the earlier fast-structural-analysis paper is separately indexed because it has its own benchmark tasks and trained model/results archive. Related geometric-imperfection thesis package Bath DOI 10.15125/BATH-01532 was reviewed but not separately indexed in this batch.
