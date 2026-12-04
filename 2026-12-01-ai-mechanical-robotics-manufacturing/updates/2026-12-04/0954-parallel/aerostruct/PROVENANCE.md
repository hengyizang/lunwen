# Provenance — Transonic Wing Aerostructural Dataset

## Identity and dates

- Authors: **Pavankumar Koratikere, Abhijnan Dikshit, and Leifur Leifsson**.
- Paper: **“High-Fidelity Aerostructural Dataset of Transonic Wings in Cruise Conditions.”**
- Paper record: <https://arxiv.org/abs/2610.36442>, arXiv:2610.36442 v1, first submitted **2026-10-27**. The arXiv-issued DOI is <https://doi.org/10.48550/arXiv.2610.36442>; no publisher DOI was found as of 2026-12-04.
- Official data record: <https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset>.
- Fixed data revision: `9dc72537d3886f0afad68e2750ca88ab456cc518`; created **2026-10-22T01:47:33Z**, last modified **2026-10-28T00:59:31Z**.
- License source: the official data card YAML and API tag both state **CC BY 4.0**. The record is public and ungated.

## Data scale and units

- The fixed API reports **14,848 files**, **7,191,047,361 logical bytes**, and `usedStorage` **3,337,126,999 bytes**. The difference is content-addressed storage/deduplication, so both byte measures are retained.
- There are **2,471 in-distribution cases** plus **3 deliberately constructed OOD cases**. Every case has six original files: `parameters.json`, `scalar_outputs.json`, `structural_solution.vtk`, `surface_outputs.hdf5`, `surface_solution.vtu`, and `wing_model.stl`.
- Inputs comprise Mach number; angle of attack, sweep, dihedral and tip twist in degrees; altitude, span and tip chord in metres; 12 dimensionless CST airfoil coefficients; and dimensionless structural load factor.
- Each HDF5 surface field has **6,175 points**. Each structural VTK has **3,378 nodes and 3,600 elements**. The S2 mesh is the production structural mesh.
- Dataset generation began with a 2,500-point optimized Latin-hypercube design; 29 cases failed mesh-warp/convergence, leaving 2,471. Coupled ADFlow RANS and TACS FEM were run through FUNtoFEM.

## Verifiable AI experiment

- Task: predict aerodynamic pressure/friction surface fields and integrated coefficients with **MHA-Net** and **UQAeroNet**; predict wingbox failure distributions with an **autoencoder NIROM** and **POD-NIROM**.
- Evaluation: randomized approximately **80/10/10 case split**; ten neural-network-initialization seeds; three OOD cases used for visualization only, not for numerical OOD metrics.
- Median test metrics reported in Table 6 / Section 5:
  - MHA-Net: Cp NRMSE/R2 `0.0213/0.9984`, Cf `0.0307/0.9967`, CD `0.0107/0.9975`, CL `0.0087/0.9975`.
  - UQAeroNet: Cp `0.0212/0.9984`, Cf `0.0309/0.9968`, CD `0.0109/0.9974`, CL `0.0084/0.9977`.
  - Structural autoencoder NIROM: failure NRMSE/R2 `0.1138/0.8339`; POD-NIROM `0.1189/0.7641`.
- The paper links MIT-licensed training/evaluation code. The data record itself contains no split column, fixed split file, or split seed; exact train/validation/test membership therefore is not part of the immutable dataset revision.

## Leakage and validity audit

- The random split evaluates interpolation inside one LHS parameter family, common baseline mesh and one simplified aluminium wingbox; it is not a material-, topology-, or aircraft-family holdout.
- OOD conclusions are qualitative because no OOD metric is reported.
- Appendix A uses the coarsest A2/S2 meshes. Maximum failure changes `0.652 → 0.557 → 0.497` from A0/S0 to A2/S2, while the convergence statement is based on drag. Structural failure labels can therefore retain mesh-resolution bias.
- Raw ADFlow volume/surface CGNS files are not included in the public package and remain request-only.

## Files retained here

- `hf_api_fixed.json`: full official API response with file blobs and sizes at the fixed revision.
- `README_upstream_fixed.md`: official CC BY 4.0 data card.
- `archive_inventory.csv`: all 14,848 paths, byte counts, blob IDs and LFS SHA-256 values.
- `dataset_metadata.parquet` / `ood_metadata.parquet`: complete official 2,471×30 and 3×30 metadata tables.
- `representative_original/`: one complete in-distribution case and one complete OOD case, including all six original files per case.
- `download_representative.py` and `representative_manifest.csv`: deterministic re-download and verification receipt.

