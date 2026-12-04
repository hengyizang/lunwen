FIGURE DATA

Plot-ready data of the surrogate results. Each CSV has a _meta.json file next to it that
describes its columns, settings and source files.

s3_parity_scalar.csv: predicted vs CFD loads (T, Q, D, T_net) for the 10 LOGO cases and blind
   case 004 (route B2)
s6_field_slice_004.csv: time-mean velocity and pressure of case 004 on a horizontal slice
   (1650 cells): prediction, CFD and error; data of Supplementary Fig. S1
s7_arm_map_004.csv: time-mean arm pressure of case 004 on the 4230 arm faces
s7_arm_strip_summary_004.csv: the same summarised in 12 strips along the arm
s8_phase_per_error.csv: field error at each of the 36 rotor phases; phase rows of Table 13
s9_scalar_abs.csv: predicted and CFD loads of each case and their absolute errors
data_1_5.py, data_6_7.py: the scripts that wrote these files
