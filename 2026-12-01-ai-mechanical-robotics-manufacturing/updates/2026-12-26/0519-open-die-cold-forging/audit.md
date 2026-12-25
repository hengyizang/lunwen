# Open-die cold forging: ML surrogate optimization audit

Audit date: 2026-12-26 05:19 Asia/Shanghai  
Status: high-value candidate; not yet promoted to the formal master dataset list.

## Primary record
- Paper: John S. Weeks, Ahmet B. Coksaygili, Aaron P. Stebner, “Machine Learning Surrogate Model-Based Optimization of Multi-Hit Sequences in Open-Die Cold Forging.”
- Publisher DOI: https://doi.org/10.1007/s40192-026-00492-z
- Data/code record: https://doi.org/10.5281/zenodo.21272165
- Zenodo version: v1, published 2026-07-20; record metadata modified 2026-12-23.
- Material/process: Al6063-T52 counterblow open-die cold forging.

## Actual AI/optimization experiment
Neural-network surrogates approximate ABAQUS finite-element forging simulations using a strain-rate-dependent elastic-plastic constitutive model. Reported mean L2 error is 3 μm for surface displacement and mean absolute error is 6 MPa for maximum principal stress. The surrogate reduces the reported computational cost by 3000× relative to FE simulation. A genetic algorithm optimizes long sequences of 100–150 hits against cross-section shape and minimum residual-stress objectives. Against short-horizon model-predictive-control sequences, optimized sequences reduce peak stress by 17–32% at similar final geometry.

These are simulation/FE-validated results, not a physical production-line trial. The benchmark unit is a simulated forging sequence/FE case, not an independently manufactured billet.

## Data and reproducibility
Zenodo lists 37.5 GB total across 37 files, including ABAQUS model, GA iteration archives, stress data, MPC data, random/structured seed data, surrogate models, scripts and README. Individual archives range from 737.3 MB to 7.1 GB. Zenodo v1 lists CC BY 4.0 and MIT licenses; preserve the file/code-specific license distinctions and inspect README before redistribution.

Zenodo file-level MD5 values are exposed on the record page. They are not SHA-256 and this audit has not independently downloaded or rehashed the archives. The download attempt for README failed in this run; no extraction, cleaning, subset creation or checksum computation is claimed.

## Validation and leakage risks
- The authors describe FE-generated datasets and optimization iterations. This is not an empirical material-test dataset.
- Before reproducing headline errors, inspect scripts/README to determine whether reported test cases are separated by forging sequence, initial billet geometry, seed family and GA iteration. Random row-level splitting could leak near-identical FE states from a common trajectory.
- Check whether GA-selected designs are evaluated only by the surrogate or re-run through high-fidelity FE; report these separately.
- Confirm boundary conditions, mesh, constitutive parameters, units and convergence criteria in the ABAQUS model.
- The public record provides executable artifacts, but a full reproduction requires a large download (37.5 GB) and compatible ABAQUS environment/licensing.

## Admission decision
Promote as a candidate research/data resource because it has a fixed v1 archive, public code/data, explicit licenses and measurable surrogate/optimization experiments. Do not yet mark as fully reproduced or as experimental physical forging data. No formal P/D identifier assigned in this audit.

## Sources
- Zenodo record and file manifest: https://zenodo.org/records/21272165
- Paper DOI: https://doi.org/10.1007/s40192-026-00492-z
- NLM Dataset Catalog mirror of repository metadata: https://datasetcatalog.nlm.nih.gov/dataset?q=0003181285
