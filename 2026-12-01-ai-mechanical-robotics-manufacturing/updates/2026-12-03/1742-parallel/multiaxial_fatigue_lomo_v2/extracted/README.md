# Audited leave-one-material-out benchmark for multiaxial fatigue life prediction

**Version 2.** To cite all versions, use **[10.5281/zenodo.22973712](https://doi.org/10.5281/zenodo.22973712)**.
This DOI always resolves to the latest version. Version 1
([10.5281/zenodo.22973713](https://doi.org/10.5281/zenodo.22973713)) holds the analysis of the
submitted manuscript and is kept unchanged.

Code, per-test predictions and uncertainty intervals supporting:

> H. Kuleyin, M. Babu, P. Shekhar, E. C. Ozkat, *Multiaxial fatigue life prediction for untested
> alloys: a leave-one-material-out machine-learning benchmark*, International Journal of Fatigue,
> revised manuscript.

The study asks how much of the accuracy reported for machine-learning models of multiaxial fatigue
life survives when no fatigue test of the target alloy is available. Models are evaluated under a
leave-one-material-out (LOMO) protocol over 41 material-condition domains of 40 materials. The
held-out alloy is described only by its monotonic properties and by control-mode and
elevated-temperature indicators.

---

## 1. Changes from version 1

Version 2 holds the analysis of the revised manuscript.

- **Audited training data.** Fifteen defective records are removed from training and scoring in
  every fold. These are the 12 records flagged in version 1 and three SNCM630 strain records stored
  in percent. Every model was retrained on the remaining 1152 tests.
- **Corrected properties.** The Poisson's ratios of 304 stainless steel, mild steel and Haynes 188
  were traced to their sources and corrected. The Young's modulus of Haynes 188 was corrected too.
  `data/audit/audit_manifest.csv` lists every removal and correction with its reason and source.
- **Robustness checks.** Nested per-fold tuning, an elastic subset, plasticity-corrected
  critical-plane features and loading frequency were added. A 3000-epoch training check tests
  whether the deep models were under-trained.
- **Further analyses.** Leave-one-source-out (LOSO) now covers the deep models. A partial Spearman
  analysis relates per-domain error to property isolation. Distance-normalised and Mondrian
  intervals are compared with the standard intervals.
- **Baselines.** A classical estimate that uses no fatigue test of the target alloy was added. The
  published GRU result is decomposed one protocol factor at a time.
- **External validation.** 328 published tests of five alloys outside the dataset were predicted by
  models trained on the 40 dataset alloys only.
- **Run set-up.** The deep models were retrained on a GPU, one job per network. The tree models and
  all analyses ran in the version 1 environment. `results/gates/` holds the checks of the new runs
  against version 1.

## 2. Third-party data are not redistributed

### 2.1 The dataset of Chen et al.

The underlying fatigue measurements are those of Chen et al., Materials Cloud Archive,
**doi:10.24435/materialscloud:ad-xk**. They are not included here. To reproduce the study:

1. Download the source dataset from the DOI above.
2. Check the download against `SOURCE_CHECKSUMS.sha256`. It lists the SHA-256 of all 1170 source
   files used here.
3. Run `code/pipeline/00_build_dataset.py` on the download to regenerate the modelling tables.

As in version 1, the per-test prediction files carry the measured `log10(Nf)` of each test, so that
every score can be recomputed.

### 2.2 The five external alloys

The external tests come from the published sources below. Their measured lives, properties and
loading data are not included. The prediction files in `results/external/` hold our predictions
only, keyed by a test identifier. The per-alloy error summaries are included.

| Alloy | Tests | Source |
|---|---|---|
| 42CrMo4 +QT steel | 79 | FABEST database, Zenodo, doi:10.5281/zenodo.23603840 |
| 18Ni300 maraging steel, laser powder-bed fusion | 117 | Karolczuk et al., Int. J. Fatigue 184 (2024) 108319, doi:10.1016/j.ijfatigue.2024.108319; data: Mendeley Data, doi:10.17632/jrz7jcfbr8.1 |
| AM30 magnesium alloy | 52 | Roostaei, PhD thesis, University of Waterloo (2017), hdl:10012/12136 |
| AZ80 magnesium alloy | 44 | Gryguc, PhD thesis, University of Waterloo (2019), hdl:10012/15160 |
| 30CrNiMo8HH steel | 36 | Noban et al., Int. J. Fatigue 37 (2012) 123-133, doi:10.1016/j.ijfatigue.2011.10.009; properties: Ibrahim, MASc thesis, University of Waterloo (2013), hdl:10012/7216 |

`code/external/E9_PROTOCOL.md` lists the tables used, the test selection and the decision rule. The
rule was fixed before any prediction. `code/revision/e9_build.py` builds the test set from these
sources.

## 3. What is here

```
code/
  pipeline/              version 1 pipeline scripts, run unchanged in each data arm
  revision/              revision runs: data arms, network jobs, tree models, analyses, figures
  external/              external-alloy extraction scripts and protocol
data/
  audit/                 removed records, the flagged record and the property corrections
  domain_map/            40 materials mapped onto 41 material-condition domains
  jobs/                  one line per trained network: arm, model, fold, member, seed, settings
results/
  arms/                  per-test predictions and downstream outputs of each data arm
  post/                  revision analyses: robustness, LOSO, intervals, classical estimate, GRU steps
  nested_trees/          nested per-fold tuning of the tree models, one file per outer fold
  frequency/             loading-frequency map and sensitivity
  external/              external-alloy predictions (no measured lives) and error summaries
  gates/                 reproduction checks against version 1
figures/                 manuscript figures, vector PDF
SOURCE_CHECKSUMS.sha256  SHA-256 of the 1170 source files of Chen et al.
MANIFEST.sha256          SHA-256 of every file in this archive
```

The separate archive `zenodo_fatigue_LOMO_v2.0.0_network_jobs.zip` holds the output of every trained
network: 4159 networks, each with a per-test prediction file and a run record.

### Data arms

| Folder in `results/arms/` | Training data | Properties and features | Role |
|---|---|---|---|
| `A1_propcorr` | audited, 1152 tests | corrected | **headline arm of the revised manuscript** |
| `A0_released` | as released, 1167 tests | as released | link to version 1 |
| `A1_audited` | audited | as released | effect of the record removal |
| `A1_nucorr` | audited | Poisson's ratios set to 0.30 only | intermediate correction step |
| `A1_plastic` | audited | plasticity-corrected critical-plane features | plasticity sensitivity |
| `A1_tuned` | audited | as released, nested per-fold tuning | tuning sensitivity |

## 4. Key files

| File | What it is |
|---|---|
| `data/audit/audit_manifest.csv` | The 15 removed records, the one flagged and retained record, and the four property corrections, each with reason and source. |
| `results/arms/A1_propcorr/lomo_pred_tab.csv` | Per-test LOMO predictions of XGBoost, the random forest and Ridge, with the measured `log10(Nf)`. |
| `results/arms/A1_propcorr/lomo_pred_hybrid-ens3_all.csv` | Per-test LOMO predictions of the physics-guided hybrid, three-network ensemble. |
| `results/arms/A1_propcorr/lomo_pred_cnnbigru-ens3_all.csv` | Per-test LOMO predictions of the CNN-BiGRU, three-network ensemble. |
| `results/arms/A1_propcorr/results_final.csv` | Random-split and LOMO scores of every model. |
| `results/post/conformal_variants_per_domain_propcorr.csv` | Empirical coverage of every model on every domain, for three interval methods. |
| `results/post/e2_nested.csv` | Global against nested per-fold tuning. |
| `results/post/e3a_rescore_propcorr.csv` | Error on the elastic and the yielded tests. |
| `results/post/e7_gru_steps.csv` | The published GRU result, one protocol factor at a time. |
| `results/post/loso_deep_propcorr.csv` | Leave-one-source-out for the deep models. |
| `results/post/seed_spread.csv` | Single networks against three-network ensembles. |
| `results/external/primary/metrics_per_alloy.csv` | Error of every model on each external alloy. |
| `results/external/primary/decision.csv` | The pre-set decision rule applied to the external error. |

## 5. Reproducing the analysis

Two environments were used:

- **Tree models and all analyses:** Python 3.7.3, NumPy 1.21.6, pandas 0.24.2, SciPy 1.7.3,
  scikit-learn 1.0.2, XGBoost 1.6.2, PyTorch 1.13.1 (CPU), Matplotlib 3.5.3.
- **Deep models:** Python 3.12.10, PyTorch 2.6.0 with CUDA 12.4, NumPy 2.5.4, pandas 3.1.0,
  scikit-learn 1.9.1, on an NVIDIA GeForce GTX 1660 SUPER.

Run order:

1. `code/pipeline/00_build_dataset.py` builds the released dataset from the source download.
2. `code/revision/make_variants.py`, `make_propcorr.py` and `make_plastic.py` build the data arms.
3. `make_jobs.py` and `make_propcorr_jobs.py` write the network manifests in `data/jobs/`.
4. `lane_gpu.py` starts `gpu_worker.py` processes, which train one network per job.
5. `lane_cpu.py` and `cpu_propcorr.py` run the tree models.
6. `assemble.py` collects the network outputs into prediction files.
7. `run_downstream.py` runs the version 1 pipeline scripts in each arm folder.
8. `post_propcorr.py` runs every later step of the headline arm in order.

The other `post_*.py`, `tab_*.py` and `e*_*.py` scripts produce the remaining analyses.
`v5common.py` reads the run folder from the environment variables `IJF_ROOT` and `IJF_DATA`.
Several scripts carry absolute paths of the original working tree, which must be edited before
running.

## 6. Caveats worth knowing before you reuse this

- The critical-plane features rest on elastic stress estimates. 579 of the 911 strain-controlled
  tests reach the yield strain. The elastic-subset and plasticity-corrected runs test this.
- Loading frequency is reported per source, not per test. It is not a feature of the headline models.
- LOMO removes the fatigue tests of the target alloy, but not necessarily laboratory signatures.
  Only three sources contribute more than one domain, which limits the LOSO check.
- The mild-steel source could not be obtained, so its Poisson's ratio is set to the handbook value
  of 0.30.
- Single networks vary from seed to seed. The headline uses three-network ensembles, and
  `results/post/seed_spread.csv` gives the spread.
- The GPU retraining of the released-data networks differs from version 1 within seed noise. Gate
  G3 in `results/gates/` records this.

## 7. Licence

- `code/`: MIT, see `LICENSE-CODE.txt`.
- `data/`, `results/`, `figures/`: CC BY 4.0, see `LICENSE-DATA.txt`.
- Third-party data remain under the licences of their sources.

## 8. Citation

See `CITATION.cff`. Please cite both the article and this archive. The concept DOI
10.5281/zenodo.22973712 cites all versions.
