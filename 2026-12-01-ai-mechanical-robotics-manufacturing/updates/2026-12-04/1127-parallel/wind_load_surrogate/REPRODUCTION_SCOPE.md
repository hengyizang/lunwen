# Reproduction scope of this retained subset

`audit_wind_surrogate.py` was executed with both official averaged HDF5 files. Its generated `split_audit.json`, `independent_test_metrics.csv` and `representative_rows_60.csv` are retained here.

To rerun the complete script, restore `IEA_3400 - Surrogate Training Validation Dataset_ Averaged Seeds.h5` from the fixed Zenodo ZIP into `selected/00_All_datasets_IEA_3400/`. The delivery already contains the complete 735-row independent-test HDF5, released models, scalers and exact training NPZ; the large training/validation HDF5 remains at the official DOI rather than being mirrored.
