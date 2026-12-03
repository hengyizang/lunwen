# Data and code for the machine-learning results

## Contents

- `data/`: per-indent features of all indentations (see `data/README.md`)
- `config.json`: all settings
- `indentml/`: code (data, augmentation, conventional models, PCNN)
- `train.py`: trains all models and writes `results/predictions.csv`
- `tables.py`: writes the tables of the paper to `results/tables/`
- `shap_pca.py`: writes the SHAP and hidden-layer PCA numbers to `results/tables/`

## Run

```bash
pip install -r requirements.txt
python train.py
python tables.py
python shap_pca.py
```

`train.py` trains 195 models (39 settings × 5 seeds) and takes about 5 minutes with a GPU. `shap_pca.py` retrains the models it needs.

## Tables

| File in `results/tables/` | Paper |
|---|---|
| `development.csv` | development-set performance |
| `mape_all_materials.csv` | MAPE on all materials |
| `fourth_steel.csv` | fourth steel |
| `shallow_only.csv` | shallow-only test |
| `leave_one_steel_out.csv` | leave-one-steel-out check |
| `augmentation.csv`, `augmentation_paired_differences.csv` | augmentation conditions |
| `ablation.csv` | PCNN-DI ablation |
| `nix_gao.csv` | Nix–Gao baseline |
| `per_load.csv` | per-load mean predictions |
| `shap.csv` | SHAP shares (mean over seeds) |
| `pca.csv` | variance of the first two principal components |

## License

Code: MIT (`LICENSE`). Data: CC BY 4.0 (`data/LICENSE`).

## Note

On other hardware or software versions, the PCNN results can differ slightly; this comes from float32 round-off on the GPU. The KernelExplainer SHAP values of models with 21 inputs (MLP, PCNN-FI) use random sampling and can differ by a few tenths of a percentage point.
