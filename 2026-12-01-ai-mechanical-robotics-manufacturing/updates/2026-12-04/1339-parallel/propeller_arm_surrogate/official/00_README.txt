DATA FOR: PROPELLER-ARM INSTALLATION LOSSES ACROSS BLADE TWIST AND CHORD:
EXPERIMENTS, TRANSIENT CFD AND PHASE-RESOLVED SURROGATE PREDICTIONS

Authors: Mustafa Alperen Hündür, Serkan Demir, İbrahim Başar Aka
Department of Mechatronics Engineering, İstanbul Bilgi University, İstanbul, Türkiye


DESCRIPTION

Measurements, CFD results and surrogate-model files used in the article.

Seventeen 3D-printed propellers with different twist slopes and chord scales were tested on
an arm-mounted force rig. Eleven of them were also simulated with transient sliding-mesh CFD
of the propeller-arm assembly. Armless CFD runs in the same domain separate the arm's effect
on rotor thrust from the download on the arm. A POD/Gaussian-process surrogate trained on
steady CFD, with a learned transient correction, predicts loads and phase-resolved fields
from twist slope and chord scale.


FOLDERS

01_experiment: rig measurements, calibration records, Table 1 data, acquisition code
02_geometry: case table, blade sections, propeller generator code, STEP files
03_cfd_steady: steady CFD journals, mesh reports, monitor files, results, grid study
04_cfd_transient: transient CFD monitor files, results, time-step study, arm-load oscillation
05_cfd_armless: CFD without the arm (steady and transient)
06_symmetry_test: symmetry-plane test of cases 018 and 025 (Supplementary Section S4)
07_surrogate: surrogate code, frozen model, training data, evaluation results
08_figures: figure and table scripts, their input data, figure images

MANIFEST.csv: every file with its size and SHA-256
TABLE_FIGURE_MAP.csv: which files feed each table and figure of the article

Each folder has its own README.txt.


DEFINITIONS

T: rotor thrust, positive upward
D: arm axial force (pressure + viscous), positive downward. In the Fluent monitor files it is
   arm_force_axial_total_n with the opposite sign: D = -arm_force_axial_total_n
T_net: T - D, the quantity compared with the rig measurement
D/T: arm download ratio
Rotational speed: 5829 rpm in the article; 5828.6 rpm (610.369564690449 rad/s) in the solver
   files, rotor axis (0, 0, 1)
Twist slope, chord scale: multipliers relative to the nominal 9x4.7 propeller (article
   Section 2.1); both are 1.00 for the nominal geometry
Cases: case_001 to case_043 (02_geometry/cases_43.csv); case_CP is the commercial 9x4.7
   propeller, which has no CFD case


SOFTWARE

CFD: ANSYS Fluent and Fluent Meshing 2025 R2
Acquisition: LabJackPython, numpy, matplotlib, PyYAML and the LabJack UD driver
   (01_experiment/scripts/acquisition/requirements.txt)
Propeller generator: cadquery 2.6.1, numpy, vtk 9.3.1, PySide6 6.8.3, PyYAML, scipy
   (02_geometry/generator/requirements.txt)
Surrogate: numpy 2.4.6, scipy 1.17.1, scikit-learn 1.9.1, joblib 1.5.2, h5py 3.16.0
   (07_surrogate/code/requirements_transfer.txt)
Figure scripts: numpy, scipy, matplotlib


NOTES

The project was originally documented in Turkish. All names, headers, keys, comments and
documents were translated into English; no numerical value was changed. Fluent zone names
stored in the meshes (for example stationary-3d1u1d--cisim) were kept as they are.

Some scripts, journals and logs contain absolute paths of the computers the work was done on.
They are kept as records; the scripts that can be re-run from this dataset (08_figures/scripts)
find their input files by themselves.

SHA-256 values written inside the surrogate records (07_surrogate) were computed before the
translation. MANIFEST.csv gives the SHA-256 of the files as published.


NOT INCLUDED

Fluent case, data and mesh files (.cas, .dat, .h5, .msh) because of their size; available
   from the corresponding author on request
Fluent transcripts, console logs and interpolation (.ip) files
Transient monitor files of cases 004 and 016 (their loads can be checked; see
   08_figures/README.txt)
Rig sessions recorded without the arm; they are not used in the article
Scripts of Figs. 3, 7, 10, 11, 12 and S1-S3; Figs. 11, 12, S2 and S3 are given as published
Raw files of the arm-tip calibration (the values are in 01_experiment/calibration/config.yaml)
An earlier surrogate release and internal working notes that feed no table or figure
The manuscript and its LaTeX project
