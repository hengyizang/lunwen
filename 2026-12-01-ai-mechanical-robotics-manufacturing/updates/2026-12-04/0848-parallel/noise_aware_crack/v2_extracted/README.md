# Data and code for "A noise-aware criterion for neural network surrogates of corrosion-induced crack paths in the concrete cover"

Version 2 (revision). Plane-strain AT2 phase-field solver (hybrid split, Q4 elements, radial rim displacement, staggered scheme), the labels of the crack height z(x) at 25 abscissae for the 198 equal-height cases (family A) and the 175 staggered cases (family B), the solutions used for the replicate perturbation floor, the whole-cell control, the mesh refinement and the material sensitivity (Section 3.5 of the paper), the ensemble and nested cross-validation predictions, and the scripts that reproduce the tables and figures.

Note on version 1: in the first deposit the files DA_xxx/DB_xxx of the replicate pairs were the h = 0.5 mm solutions and were paired with the shifted h = 0.25 mm solutions. In this version the original solution of each pair is HA_xxx (family A) or HB_xxx (family B), both at h = 0.25 mm. Please use this version.

## Folders

- `data/`
  - `dataset_A_h025.csv`, `dataset_B_h025.csv`: labels used in the paper (h = 0.25 mm). Columns: name, D, c_top, s (and dz for family B), t_bridge, ok, top, z00 to z24. z00 to z24 are the crack heights in mm at 25 equally spaced abscissae from x = 4 to 96 mm (`np.linspace(4, 96, 25)`), empty where no crack exists (mask), and z = 100 mm is the top face. The extraction rule is in `code/tools/extract_zx.py`.
  - `dataset_A.csv`, `dataset_B.csv`: labels of the same cases at h = 0.5 mm (used for the mesh comparison of Section 3.5).
  - `doe_A.csv`, `doe_B.csv`: design tables (D, c_top, s, dz) of all cases.
  - `ensA_25x25.npy`, `ensB_25x25.npy`: out-of-fold predictions of the ten-network ensemble with two layers of 25 neurons. `nestedA.npy`, `nestedB.npy`: predictions of the nested cross-validation.
  - `replicate_cases.txt`: the 40 replicate cases of each family and the 20 cases of the whole-cell control.
- `fields/` (each solution is a `.json` with the loading history and a `.npz` with the damage field `phase`, the field `dk`, the bar centres `rebars` and the mesh size `h`)
  - `replicates_h025/`: for each replicate case, `HA_`/`HB_` (original solution) and `HS_`/`HT_` (bars shifted by +0.125 mm in z, half a cell).
  - `whole_cell/`: `FS_`/`FT_`, bars shifted by +0.25 mm (one whole cell) for the first 20 replicate cases of each family.
  - `mesh_h0125/`: `DQ_` (family A, six cases) and `QB_` (family B, three cases) at h = 0.125 mm, with the h = 0.25 mm (`HA_`/`HB_`) and h = 0.5 mm (`DA_`/`DB_`) solutions of the same cases.
  - `material/`: `MG_` (Gc = 0.01 N/mm), `ML_` (l = 1.0 mm) and `MN_` (nu = 0.2) for five family A cases, with the reference `HA_` solutions.
- `logs/`: outputs of the nested cross-validation, of the criterion and of the checks behind the numbers in the paper.
- `code/fem2d.py`: the solver. `code/tools/`: simulation drivers (`run_*`), label extraction, training, criterion, baselines, nested cross-validation and figure scripts.

## Reproduction

Python 3.12 with numpy, scipy, pandas, scikit-learn 1.8.0, matplotlib and pypardiso. The scripts expect the layout of the original working folder: create `Results/` and `logs/` next to `fem2d.py`, copy `data/*.csv` and all files of `fields/*/` into `Results/`, copy `data/ensA_25x25.npy` and `data/ensB_25x25.npy` to `Results/_ensA_25x25.npy` and `Results/_ensB_25x25.npy`, and `data/nestedA.npy`, `data/nestedB.npy` to `Results/_nestedA.npy`, `Results/_nestedB.npy`. The scripts skip a solution unless `logs/<name>.done` exists, so create these markers with `for f in Results/*.npz; do touch logs/$(basename $f .npz).done; done`. The damage fields of all 198 + 175 cases (about 2 GB) are not part of this deposit, so `extract_zx.py` cannot be rerun from this archive; the labels it produced are in `data/` and the other scripts start from them. Run from that folder:

1. `python tools/revision_floor.py` : half-cell perturbation floor on the shared points.
2. `python tools/criterion_AB.py` : ratio to the floor, bootstrap intervals and one-sided bounds (Tables 2 and 4).
3. `python tools/baselines_AB.py` : closest-geometry and cubic ridge baselines.
4. `python tools/revision_checks.py` : whole-cell control, mesh refinement, material sensitivity and point sets.
5. `python tools/nested_cv.py fit A` (and `B`), then `eval` : nested cross-validation (long: several hours on 4 cores).
6. `python tools/paper_figs.py`, `python tools/methods_figs.py` : figures.

New solutions are generated with `python tools/run_revision.py` (replicates, whole-cell, mesh and material cases) after the first datasets with `tools/run_doe_A.py`, `run_doe_B.py` and `run_h025_all.py`.

## Licence and contact

Data: CC BY 4.0. Code: MIT. Authors: Xuan Ba Ho and Tien The Nguyen (corresponding author).
