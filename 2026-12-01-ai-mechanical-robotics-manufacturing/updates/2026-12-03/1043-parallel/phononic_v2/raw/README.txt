================================================================================
DATASET: Bandgaps of 2D phononic crystals with circular inclusions
Version 2 (supersedes version 1)
Files documented: grid_12005_labels.csv, offgrid_1100_labels.csv,
                  offgrid_independent_1000_labels.csv
================================================================================

This record contains the three CSV files supporting the manuscript:

  "Machine learning prediction of the bandgap spectrum of two-dimensional
  phononic crystals: sequence models versus gradient boosting"
  M. Belkaid, C. Ferrari, H. M. Imran, R. Zito, M. Ricci, D.L. Carni,
  A. Tagarelli, S. Laureti
  Manuscript under review.

  DIMES Dept., University of Calabria (Italy); DIET Dept., Sapienza
  University of Rome (Italy); School of Engineering, University of Warwick
  (UK).

  Corresponding author: Stefano Laureti (stefano.laureti@unical.it)

  An earlier, four-page account of part of this work, based on a smaller
  dataset, appeared as:
  M. Belkaid, C. Ferrari, M. Ricci, A. Tagarelli, S. Laureti, "Inverse
  Design of Phononic Crystals: A Benchmarking of Traditional and
  Sequence-Based Machine Learning Methods", 2025 IEEE International
  Ultrasonics Symposium (IUS), Utrecht, Netherlands.
  doi:10.1109/IUS62464.2025.11201251

--------------------------------------------------------------------------------
0. WHAT CHANGED IN VERSION 2
--------------------------------------------------------------------------------

Version 2 corrects the bandgap labels of version 1 and adds a third dataset.
The design parameters (R, E1, E2, Rho1, Rho2) of every configuration are
unchanged; only the bandgap columns differ.

- Corrected labels. Part of the bandgap labels of version 1 had not been
  obtained with the identification rule described in Section 2 below. All
  labels were recomputed with that rule, with the validity threshold and
  the class boundaries unchanged. Intervals with an ambiguous assignment
  of the stored eigenfrequencies to the dispersion branches were checked
  by recomputing the lowest branches of the configuration. Widths and
  central frequencies are now stored at full numerical precision.

- File names. The version 1 files are replaced as follows:
    dataset.csv                 -> grid_12005_labels.csv
    dataset_generalisation.csv  -> offgrid_1100_labels.csv

- Effect of the correction:

                                   Version 1        Version 2
    grid_12005_labels.csv
      configurations with a gap    1630 (13.6%)     1542 (12.8%)
      total number of gaps         2317             2195
      rows whose gap counts change            527 of 12005
    offgrid_1100_labels.csv
      configurations with a gap     414 (37.6%)      680 (61.8%)
      total number of gaps          430              886
      rows whose gap counts change            569 of 1100

- New file: offgrid_independent_1000_labels.csv, a second off-grid set of
  1000 configurations with independent sampling of the parameters
  (Section 6.3).

Version 1 should no longer be used. Results computed on version 1 labels
are not comparable with those of the manuscript.

--------------------------------------------------------------------------------
1. WHAT THESE DATASETS ARE
--------------------------------------------------------------------------------

All three files contain the bandgap analysis of the elastic-wave dispersion
diagram of two-dimensional phononic crystals (PnCs). Each configuration
consists of a single circular inclusion embedded in a square host matrix,
arranged on an infinite square lattice. Every row is one finite element
method (FEM) simulation. The three files share the same 17 columns
(Section 4) and the same physical setup, and differ in how the 5 design
parameters were sampled:

  grid_12005_labels.csv
      12,005 simulations on a full FACTORIAL GRID: every combination of 5
      inclusion radii and 7 values of each Young's modulus and density
      (Section 6.1). Used to train and evaluate the models of the
      manuscript.

  offgrid_1100_labels.csv
      1,100 simulations, continuously sampled within the grid bounds but
      CONCENTRATED on the regime in which bandgaps form (Section 6.2).
      Used only for evaluation.

  offgrid_independent_1000_labels.csv
      1,000 simulations, continuously and INDEPENDENTLY sampled within the
      grid bounds (Section 6.3). Used only for evaluation.

No value of the two off-grid files was used for training, validation,
hyper-parameter selection or preprocessing.

Each configuration is fully specified by 5 design parameters:

  - inclusion radius, r
  - Young's modulus of the inclusion, E_incl
  - Young's modulus of the host matrix, E_host
  - mass density of the inclusion, rho_incl
  - mass density of the host matrix, rho_host

Two further quantities were held fixed for every simulation, in all
files, and are therefore NOT columns:

  - lattice constant / unit cell side length: Lambda = 5 mm
  - Poisson's ratio of both host and inclusion: nu = 0.33

--------------------------------------------------------------------------------
2. BANDGAP IDENTIFICATION AND CLASSIFICATION
--------------------------------------------------------------------------------

Dispersion diagrams were computed with COMSOL Multiphysics 6.2 at 37
wave-vector points along the path Gamma - X - M - Gamma of the irreducible
Brillouin zone, retaining at each point the 20 eigenfrequencies closest to
300 kHz.

For each pair of consecutive dispersion branches, the lower edge of a
candidate gap is the maximum of the lower branch and the upper edge is the
minimum of the upper branch over the wave-vector points of the path. The
width BG_W is the difference between the two edges and the central
frequency BG_fc is their mean.

A gap is retained only when BG_W exceeds 10% of BG_fc. Each retained gap
is assigned to a size class according to gamma = BG_W / BG_fc:

  small  bandgap : 0.1 < gamma <= 0.2
  medium bandgap : 0.2 < gamma <= 0.4
  large  bandgap : gamma > 0.4

IMPORTANT: the gaps are identified along the boundary of the irreducible
Brillouin zone only (path-based gaps). They were not verified over the
interior of the zone.

A configuration can exhibit zero, one, or several bandgaps, possibly of
the same class. Maximum observed per configuration:

                              small  medium  large  total
  grid_12005_labels.csv         4      2       1      5
  offgrid_1100_labels.csv       3      2       1      4
  offgrid_independent_1000      2      2       1      3

--------------------------------------------------------------------------------
3. FILE STRUCTURE AND SUMMARY
--------------------------------------------------------------------------------

All files: 17 columns, comma-separated, UTF-8, "." as decimal separator,
one header row, identical column names and units (Section 4).

                                 rows   with gap         small medium large total gaps
  grid_12005_labels.csv         12005   1542 (12.8%)      1272   415   508   2195
  offgrid_1100_labels.csv        1100    680 (61.8%)       444   175   267    886
  offgrid_independent_1000       1000     99  (9.9%)        59    33    31    123

Number of configurations by total number of gaps:

                                   0      1     2     3    4    5
  grid_12005_labels.csv        10463   1079   317   107   34    5
  offgrid_1100_labels.csv        420    510   142    20    8    -
  offgrid_independent_1000       901     78    18     3    -    -

--------------------------------------------------------------------------------
4. COLUMN-BY-COLUMN DESCRIPTION
--------------------------------------------------------------------------------

Simulation
    Integer identifier of the simulation, from 1 to the number of rows of
    the file. Unique within each file. Not a physical quantity.

R
    Inclusion radius, r. Units: mm. Range [0.50, 2.25] in all files.
    Grid: 5 discrete values, 0.50, 1.10, 1.50, 1.85, 2.25.

E1
    Young's modulus of the INCLUSION, E_incl. Units: GPa. Range [1, 1000].
    Grid: 7 discrete values, 1, 3, 10, 30, 100, 300, 1000.

E2
    Young's modulus of the HOST matrix, E_host. Units: GPa.
    Same range and grid values as E1.

Rho1
    Mass density of the INCLUSION, rho_incl. Units: kg/m^3.
    Range [500, 24000]. Grid: 7 discrete values, 500, 1000, 2000, 4000,
    8000, 16000, 24000.

Rho2
    Mass density of the HOST matrix, rho_host. Units: kg/m^3.
    Same range and grid values as Rho1.

    Convention: index 1 = inclusion, index 2 = host, in all files.

Bandgap
    Binary flag: 1 if the configuration exhibits at least one bandgap of
    any class, 0 otherwise. Equal to (Bandgap_count > 0).

Small_Bandgap
    Number of SMALL bandgaps (0.1 < gamma <= 0.2) in the configuration.

S_Bandgap_vector
    Width(s) BG_W of the small bandgap(s), in Hz.
    - Empty (read as NaN by pandas) if Small_Bandgap = 0.
    - A single number if Small_Bandgap = 1.
    - A comma-separated list of that many numbers if Small_Bandgap > 1,
      one value per gap, in the SAME ORDER as S_Central_frequency.
    The field is quoted in the CSV when it contains a list. Because the
    column mixes single numbers and lists, pandas loads it as text
    ("object" dtype): split on "," and convert to float to use it.

S_Central_frequency
    Central frequency/ies BG_fc of the small bandgap(s), in Hz. Same
    encoding, length and gap order as S_Bandgap_vector.

Medium_Bandgap
    Number of MEDIUM bandgaps (0.2 < gamma <= 0.4).

M_Bandgap_vector, M_Central_frequency
    Width(s) and central frequency/ies of the medium bandgap(s), in Hz.
    Same encoding as the small-gap columns.

Large_Bandgap
    Number of LARGE bandgaps (gamma > 0.4). Always 0 or 1 in all files.

L_Bandgap_vector, L_Central_frequency
    Width and central frequency of the large bandgap, in Hz, if
    Large_Bandgap = 1, empty (NaN) otherwise. Plain numeric columns.

Bandgap_count
    Total number of bandgaps of any class:
    Bandgap_count = Small_Bandgap + Medium_Bandgap + Large_Bandgap.

--------------------------------------------------------------------------------
5. WORKED EXAMPLES
--------------------------------------------------------------------------------

From grid_12005_labels.csv:

Example A - no bandgap (Simulation 1):
  R=0.50, E1=1, E2=1, Rho1=500, Rho2=500 (inclusion = host: no contrast).
  All counts are 0 and all width/frequency fields are empty.

Example B - one small bandgap (Simulation 455):
  R=0.50, E1=3, E2=10, Rho1=1000, Rho2=24000
  S_Bandgap_vector    = 12147.07     (width, Hz)
  S_Central_frequency = 101561.70    (central frequency, Hz)
  gamma = 12147.07 / 101561.70 = 0.120, in (0.1, 0.2]: "small".

Example C - four small bandgaps (Simulation 7700):
  R=1.85, E1=3, E2=30, Rho1=500, Rho2=24000
  S_Bandgap_vector    = 18928.61, 36466.48, 25257.09, 47389.78
  S_Central_frequency = 166018.35, 200553.62, 239862.67, 329321.00
  The i-th width belongs to the gap with the i-th central frequency.
  (Values rounded here; the file stores full precision.)

From offgrid_1100_labels.csv:

Example D - two small bandgaps (Simulation 27):
  R=1.3436, E1=691.24, E2=13.486, Rho1=2517.7, Rho2=21630.2
  S_Bandgap_vector    = 41858.0, 44565.0
  S_Central_frequency = 239013.0, 338923.5

From offgrid_independent_1000_labels.csv:

Example E - one medium bandgap (Simulation 6):
  R=1.5703, E1=2.963, E2=52.698, Rho1=1023.19, Rho2=2482.75
  M_Bandgap_vector    = 42491.92
  M_Central_frequency = 205407.48

--------------------------------------------------------------------------------
6. HOW THE DATASETS WERE GENERATED
--------------------------------------------------------------------------------

Common to all files:
- Software: COMSOL Multiphysics 6.2, Solid Mechanics interface, 2D
  plane-strain elasticity, Bloch-Floquet periodic boundary conditions on
  the unit cell, free triangular mesh with second-order Lagrange elements.
- Geometry: one circular inclusion centred in a square unit cell of side
  Lambda = 5 mm, on an infinite square lattice.
- Material model: isotropic linear elastic host and inclusion, Poisson's
  ratio nu = 0.33 for both (fixed).
- Dispersion computation and bandgap extraction: as in Section 2.
- Generating the 12,005-run grid required approximately 200 hours of
  computation.

6.1 grid_12005_labels.csv (training and evaluation set)
- Sampling: full factorial grid (5 radii x 7 x 7 Young's moduli x 7 x 7
  densities = 12,005 configurations).
- Used for model training, validation and the held-out test splits
  (random and grouped) reported in the manuscript.

6.2 offgrid_1100_labels.csv (first off-grid set, concentrated)
- Sampling: continuous random sampling within the grid bounds. Values are
  continuous, with no repeated configuration and none on a grid node.
- The sampling is NOT uniform. It is concentrated on soft, light
  inclusions in stiff, dense hosts (E_incl < E_host in 75% of rows,
  rho_incl < rho_host in 86%; median E_incl about 15 GPa, median E_host
  about 142 GPa), the regime in which gaps form. For 62% of the
  configurations the nearest grid configuration has at least one gap,
  against 12.8% for the grid as a whole. The gap prevalence is 61.8%.
- Purpose: evaluate the frozen models on configurations between the grid
  points, under a combined shift in parameter distribution and gap
  prevalence.

6.3 offgrid_independent_1000_labels.csv (second off-grid set, independent)
- Sampling: the five parameters were drawn independently within the grid
  bounds, the radius uniformly and the Young's moduli and densities
  log-uniformly. No configuration lies on a grid node.
- The gap prevalence (9.9%) is close to that of the grid (12.8%).
- Purpose: evaluate the frozen models off the grid with a parameter
  distribution closer to that of the grid.

--------------------------------------------------------------------------------
7. SUGGESTED CITATION
--------------------------------------------------------------------------------

If you use these datasets, please cite the associated manuscript (full
reference in the header of this file) and this Zenodo record via its DOI.
Please cite version 2 or later.

--------------------------------------------------------------------------------
8. FUNDING
--------------------------------------------------------------------------------

This work has received funding from the European Union's Horizon Europe
research and innovation programme under the Marie Sklodowska-Curie Doctoral
Networks grant agreement No. 101119738 "MetacMed" (www.metacmed.eu).
Views and opinions expressed are those of the author(s) only and do not
necessarily reflect those of the European Union. Neither the European Union
nor the granting authority can be held responsible for them.

--------------------------------------------------------------------------------
9. CONTACT
--------------------------------------------------------------------------------

Stefano Laureti (corresponding author)
DIMES Dept., University of Calabria, Italy
stefano.laureti@unical.it

--------------------------------------------------------------------------------
10. LICENSE
--------------------------------------------------------------------------------

CC-BY 4.0

================================================================================
End of file.
================================================================================
