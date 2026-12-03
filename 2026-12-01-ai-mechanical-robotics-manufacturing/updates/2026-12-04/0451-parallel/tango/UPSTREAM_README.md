# TANGO

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23634159.svg)](https://doi.org/10.5281/zenodo.23634159)
[![Code license: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data license: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-lightgrey.svg)](LICENSE-DATA)

**TANGO** is a graph neural operator that predicts the full stress–strain curve of a polymer network from its structure. Each network is a graph: polymer strands and crosslinkers are nodes, and chemical bonds and entanglements are edges. Given a graph and any strain, TANGO predicts the stress together with its aleatoric and epistemic uncertainty. Mechanical properties (modulus, ultimate stress, work to failure, fracture strain) are then derived from the predicted curve.

This repository provides the code, the trained models and the data splits. The full dataset is archived on [Zenodo](https://doi.org/10.5281/zenodo.23634159).

> 🤖 **Using an AI coding assistant?** Point it to [`AGENTS.md`](AGENTS.md), a short guide to the codebase written for agents.

**Author:** Arman Moussavi

---

## Quick start

```bash
pip install -r requirements.txt          # Python 3.12, PyTorch 2.6, PyG 2.4 tested
bash scripts/download_data.sh            # dataset + candidate library from Zenodo (~550 MB)

python tango/inference.py \
    --input_dir  data/dataset \
    --split_json data/splits/production_split.json --split test \
    --checkpoint models/tango_production/best_model.pt \
    --output_dir outputs/test_predictions --mc_samples 30
```

Install PyTorch and PyTorch Geometric for your CUDA version first if needed. Every script also runs on CPU with `--device cpu`. Run all commands from the repository root.

The prediction writes three files to `outputs/test_predictions/`:

| file | contents |
|---|---|
| `all_curves.npz` | predicted curves on a uniform strain axis, with aleatoric and epistemic standard deviations |
| `mechanical_properties.csv` | predicted (and, when available, true) properties for each system |
| `parity_stress_strain.csv` | pointwise true vs predicted stress |

## Repository layout

```
AGENTS.md           guide for AI coding assistants (CLAUDE.md imports it)
tango/
  tango.py          model definition and training
  inference.py      predict curves and mechanical properties with a trained model
  properties.py     mechanical-property definitions shared by all models
  translate.py      convert GraphML <-> .npz, inspect .npz files
baselines/          FFNN (curve, no topology) and S2P (3 scalar properties) baselines
scripts/            entry points for every run in the paper
models/             frozen checkpoints with their configs and test metrics
data/
  splits/           train/val/test splits
  discovery/        candidate library and MD validation curves
  dataset/          training networks (downloaded from Zenodo)
```

## Getting the data

GitHub includes everything except the two large data folders, `data/dataset/` (2,000 networks, 171 MB) and `data/discovery/candidate_library/` (20,000 networks, 520 MB). `bash scripts/download_data.sh` fetches both from Zenodo. Alternatively, download `TANGO_release.zip` from the [Zenodo record](https://doi.org/10.5281/zenodo.23634159) and copy those two folders into `data/`. The zip contains the complete release.

## Reproducing the paper

| task | command |
|---|---|
| Predict the test set with TANGO, FFNN and S2P | `bash scripts/predict_test_set.sh [GPU]` |
| Screen the 20,000-network candidate library | `bash scripts/screen_candidates.sh [GPU]` |
| Train the production model | `bash scripts/train_tango.sh production [GPU]` |
| Train the topology-only discovery model | `bash scripts/train_tango.sh discovery [GPU]` |
| Train a generalization model | `bash scripts/train_tango.sh entanglement_extrap [GPU]` (any split in `data/splits/generalization/`) |
| Train the FFNN and S2P baselines | `bash scripts/train_baselines.sh [GPU]` |

Training outputs go to `runs/<name>/`. Run `python tango/tango.py --help` for all options, including the ablation switches (`--node_feat_subset`, `--zero_edge_types`, `--size_mode`).

To predict your own networks, convert them to `.npz` (`python tango/translate.py batch <graphml_dir> <npz_dir>`) and pass `--input_dir` or `--input_files` to `tango/inference.py`. Add `--target_csv target.csv` to rank all predictions by their distance to a target curve.

## Models

Checkpoints are self-contained: each stores its architecture, input feature columns and normalization statistics. Each folder also has the training `run_config.json` and the test metrics.

| model | path | input | test R² (stress) |
|---|---|---|---|
| TANGO, production | `models/tango_production/` | 7 invariant node features | 0.933 |
| TANGO, discovery | `models/tango_discovery/` | topology + chain length (4 features) | 0.919 |
| TANGO, generalization (×8) | `models/generalization/<axis>_<interp\|extrap>/` | 7 invariant node features | 0.83–0.93 |
| FFNN baseline | `models/baselines/ffnn/` | 4 averaged strand attributes | 0.778 |
| S2P baseline | `models/baselines/s2p/` | 4 averaged strand attributes | properties: G 0.88, UTS 0.90, work 0.85 |

All TANGO models use 3 GATConv layers with 2 heads, hidden width 64, mean pooling, and mean plus log-variance output heads.

## Data

**`data/dataset/`** holds 2,000 networks, 500 at each chain length N = 20, 50, 80 and 100 (`N_<N>_sys_<id>.npz`). Each has 1,221–5,890 nodes and a simulated uniaxial tensile stress–strain curve.

| key | shape | description |
|---|---|---|
| `node_features` | `[N, 10]` | per-node features (columns below) |
| `edge_index` | `[2, E]` | edges in both directions (PyG convention) |
| `edge_type` | `[E]` | 0 = chemical bond, 1 = entanglement |
| `strain`, `stress` | `[S]` | stress–strain curve (empty if unavailable) |
| `node_ids`, `box`, `n_polymer`, `n_crosslinker` | | molecule IDs, simulation box, node counts |

| col | node feature | col | node feature |
|---|---|---|---|
| 0 | crosslinker flag (1 = crosslinker) | 4–6 | center of mass x, y, z |
| 1 | chain length | 7 | chemical degree |
| 2 | contour length | 8 | entanglement degree |
| 3 | radius of gyration | 9 | fractional extension |

**`data/splits/`** contains JSON files `{"train", "val", "test"}` of system IDs:
- `production_split.json`: random 1,400 / 200 / 400 split, shared by all models.
- `generalization/<axis>_<interp|extrap>.json`: interpolation and extrapolation tests along chain length, entanglement, crosslinker degree and structural fingerprint.

**`data/discovery/`** holds the virtual-screening data:
- `candidate_library/`: 20,000 candidate networks with topology only. Columns 2–6 and 9 are NaN, so they need the discovery model.
- `md_validation/`: MD stress–strain curves of 21 screened candidates.
- `candidate_library_entanglement_reduction.csv`: entanglement value of each candidate before (`old_Z`) and after (`new_Z`) the reduction applied when the library was generated.

## Citation

> Moussavi, A. (2026). *TANGO: dataset, trained models, and code for graph neural operator prediction of polymer-network stress–strain curves* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.23634159

## License

Code is released under the [MIT License](LICENSE). Data and trained models are released under [CC BY 4.0](LICENSE-DATA).
