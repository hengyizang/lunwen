# RANS check of the range ranking

| design | n_angles | range_pipeline_km | range_rans_km | LD_pipeline | LD_rans_used | LD_ratio | CL_pipeline | CL_rans_a0 | CD_rans_a0 | SM_lattice | SM_euler_7mm | SM_rans |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| top_turbo | 2 | 403.0214 | 355.8657 | 17.8773 | 15.7856 | 0.883 | 0.264 | 0.2728 | 0.0171 | 0.1587 | 0.1937 | 0.1698 |
| top_AL | 2 | 397.4195 | 350.0457 | 17.6542 | 15.5497 | 0.8808 | 0.2614 | 0.267 | 0.017 | 0.1995 | 0.2268 | 0.2161 |
| top_adapt10 | 2 | 386.424 | 348.4277 | 17.1805 | 15.4912 | 0.9017 | 0.2589 | 0.2727 | 0.0173 | 0.1904 | 0.2234 | 0.1975 |
| top_local10 | 2 | 373.1049 | 341.2508 | 16.6624 | 15.2398 | 0.9146 | 0.2453 | 0.2593 | 0.0166 | 0.2385 | 0.2708 | 0.2453 |
| top_local5 | 2 | 368.4503 | 335.8932 | 16.3887 | 14.9406 | 0.9116 | 0.2351 | 0.2509 | 0.0163 | 0.2152 | 0.2439 | 0.224 |

Ranking agreement over 5 designs: Spearman rho = 1.000, Kendall tau = 1.000.

## Setup
OpenFOAM v2606 simpleFoam, k-omega SST, fully turbulent, Spalding wall function; half model (wing and winglets, no nacelle), symmetry plane at y = 0, domain 17 x 5 x 10 m.
snappyHexMesh level 7 on a 0.25 m background (1.95 mm surface cells), 4 prism layers from 0.3 mm (expansion 1.25), 93 to 95% coverage, 1.8 to 1.95 M cells.
Freestream rotated by alpha; forces about the pipeline centre of gravity with the half reference area and c_ref. 1200 iterations; forces averaged over the last 100 (Cl std <= 0.0006).
Each design at the lattice cruise angle and +2 deg; L/D interpolated to the pipeline cruise CL.

## Mesh check (cruise angle, 1.95 mm vs 1.56 mm surface cells, 1.8 M vs 2.8 M cells)
| design | CL 1.95 / 1.56 | CD 1.95 / 1.56 | L/D 1.95 / 1.56 |
|---|---|---|---|
| top_turbo | 0.2728 / 0.2870 (+5.2%) | 0.01707 / 0.01708 | 15.98 / 16.81 |
| top_AL | 0.2670 / 0.2828 (+5.9%) | 0.01703 / 0.01712 | 15.68 / 16.52 |
Drag is mesh-independent to 0.5%; lift moves by 5 to 6% and by the same amount on both designs, so the ordering is unchanged. The coarser 3.9 mm mesh gave CL 0.286 for top_AL, so lift is not monotone in the mesh and its uncertainty is about +-3%. The Euler lift (0.266 to 0.274) lies inside that band.

## Reading
- Ranking: identical to the pipeline for all five designs at matched lift (Spearman 1.0, Kendall 1.0).
- Level: RANS L/D 9 to 12% below the pipeline (fully turbulent, so a lower bound on L/D); range spread 403 to 368 km (pipeline) becomes 356 to 336 km.
- Gaps: TuRBO - AL 5.6 km (pipeline) vs 5.8 km (RANS); AL - adaptive 11.0 vs 1.6 km; adaptive - local10 13.3 vs 7.2 km; local10 - local5 4.7 vs 5.4 km.
- Static margin, RANS minus lattice: +0.011, +0.017, +0.007, +0.007, +0.009 (mean 0.010), against 0.035 in the paper's 7 mm Euler calibration. Consistent with the Euler mesh study (offset 0.016 to 0.021 at 3.5 mm).
