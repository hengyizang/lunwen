CHM–TICL study code

To reproduce the held-out performance in Section 3.3, extract the entire archive,
install pandas, numpy and pyarrow, and run:

    python Code/reproduceMetrics.py

The script reads the physical case index from Data/cases.parquet and predictions
from Tables/S4/temporal-predictions.parquet. It reports the temporal split sizes
and calculates MAE, RMSE and R squared from the 2024–2025 test predictions.
The common-context and full-training tree models have separate entries.

Study source modules in app/
  spatialPrepare.py and weatherPrepare.py: geospatial and meteorological inputs
  materials.py: material calibration and moisture endpoints
  physics.py and physicsKernel.py: physical labels and the heat–moisture solver
  activeFeatures.py and analysisModels.py: active sampling, TabICLv2,
      boosted trees, attribution, spatial analysis and sensitivity
  optimization.py, flow.py and e9*.py: design selection and detailed verification

config.json records the study settings; requirements.lock.txt specifies the
analysis package versions. The full simulation uses the external source products
listed in Table S1 and the TabICLv2 regressor checkpoint named in analysisModels.py.
The detailed airflow implementation also uses the CUDA and cuDSS software stacks.
The case library and archived prediction tables are sufficient for the example above.
