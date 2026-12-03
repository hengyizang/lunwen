# A Deep Learning and TOPSIS Framework for Predictive Maintenance Scheduling in Smart Manufacturing: An Industry 4.0 Approach

**Authors:** Md Mohsin Uddin Fahim, Amit J. Lopes (University of Texas at El Paso)
**Manuscript:** Submitted to *The International Journal of Advanced Manufacturing Technology* (IJAMT); this archive supports the major-revision resubmission.

This repository accompanies the manuscript and provides the code, data, and results needed to reproduce every quantitative claim made in the paper and in its major-revision response to reviewers.

## What this archive contains

There are two independent components. Please read the distinction below carefully before using either.

### 1. `reference_implementation/`

A general, standalone reference implementation of the LSTM–TOPSIS framework described in the paper (`lstm_topsis_framework.py`): the preprocessing pipeline, the LSTM architecture, sigmoid failure-probability calibration, and the TOPSIS scheduling logic, all as reusable classes/functions.

**Important:** this script's own `__main__` block runs a short synthetic-data smoke test (a few epochs on randomly generated data) whose only purpose is to demonstrate that the pipeline executes end-to-end without errors. It is **not** intended to reproduce the paper's reported results and should not be used to check any number in the manuscript. Use it to understand or adapt the method's implementation.

### 2. `major_revision_analysis/`

The real-data code, raw data, and results produced for the major-revision response to reviewers. Everything here uses the actual NASA C‑MAPSS FD001 turbofan degradation dataset (Saxena & Goebel, 2008), not synthetic data. See `major_revision_analysis/README.md` for details on each script and which reviewer comment it addresses.

This component retrains the documented LSTM architecture (same layer sizes, loss, optimizer, and 5-seed ensembling protocol described in the manuscript) in a fresh environment, because the exact trained model instance behind the manuscript's originally reported Table 2 figures was produced in an earlier environment that could not be carried forward unchanged. The retrained ensemble (RMSE ≈ 14.6, R² ≈ 0.88, averaged over 5 seeds) is consistent with, but not byte-identical to, the originally published numbers, and this honest distinction is preserved throughout — it does not affect any of the new major-revision analyses (criteria correlation, 4-criteria ablation, extended sensitivity, noise-robustness, computational-cost measurement), which are self-contained and were computed entirely from this retrained ensemble.

## Reproducing the results

```bash
cd major_revision_analysis
pip install -r ../requirements.txt
python pipeline.py           # retrains the 5-seed LSTM ensemble on C-MAPSS FD001; writes results/rul_predictions.npz
python post_analysis.py      # correlation, ablation, sensitivity, and noise-robustness analyses; writes results/post_analysis_results.json
```

Expect `pipeline.py` to take roughly 40–60 minutes on CPU (no GPU required). `post_analysis.py` additionally retrains one representative model instance for the noise-robustness experiment and takes a further 10–15 minutes.

## Data source and license

The C-MAPSS Turbofan Engine Degradation Simulation dataset is a public-domain NASA dataset:

> A. Saxena and K. Goebel (2008). "Turbofan Engine Degradation Simulation Data Set", NASA Ames Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA.

Code in this archive is released for academic reproducibility purposes; please cite the manuscript (full citation to be added once the DOI/volume is assigned) if you use it.

## Contact

Md Mohsin Uddin Fahim — mohsinfahim010@gmail.com
