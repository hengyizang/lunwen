# 3D-CNN Biphasic Composite

This project organizes the 3D CNN training assets, trained model, prediction
script, and final prediction results for SED and Stress.

## Project Structure

```text
3D-CNN_Biphasic_Composite/
|-- training/
|   |-- 3dcnn_biphasic_composite_analysis.py
|   `-- training_dataset/
|       |-- input_microstructure.txt
|       `-- output_SED_Stress.txt
|-- trained_model/
|   `-- my_model.h5
|-- prediction/
|   `-- predict_sed_stress.py
|-- prediction_outputs/
|   `-- Results/
|       |-- 96%_stiff_units/
|       |   |-- label.txt
|       |   |-- SED_predictions-allper.txt
|       |   `-- Stress_predictions-allper.txt
|       |-- 92%_stiff_units/
|       `-- ...
|-- model_card
|-- README.md
|-- requirements.txt
`-- .gitignore
```

## Training Dataset

The training dataset is stored in `training/training_dataset/`.

| File | Meaning |
| --- | --- |
| `input_microstructure.txt` | Flattened 15 x 15 x 15 voxel microstructures |
| `output_SED_Stress.txt` | Training targets |

`output_SED_Stress.txt` has two columns:

1. `SED`
2. `Stress`

The row order of `input_microstructure.txt` and `output_SED_Stress.txt` must
match.

## 3D CNN Structure

The model architecture and training workflow are in:

```text
training/3dcnn_biphasic_composite_analysis.py
```

The script reads the training files from:

```text
training/training_dataset/input_microstructure.txt
training/training_dataset/output_SED_Stress.txt
```

## Trained Model

The trained model is stored in:

```text
trained_model/my_model.h5
```

The model input shape is:

```text
(15, 15, 15, 1)
```

The prediction script exports the two manuscript targets:

```text
SED=prediction[0]
Stress=prediction[1]*10
```

## Prediction Outputs

The organized prediction results are stored in:

```text
prediction_outputs/Results/
```

Each folder is named by stiff-unit percentage:

```text
YY%_stiff_units
```

where:

```text
YY = 100 - XX
```

For example, the original `4per` soft-unit folder is now:

```text
96%_stiff_units
```

Each stiff-unit folder contains:

| File | Meaning |
| --- | --- |
| `label.txt` | Prediction input microstructures |
| `SED_predictions-allper.txt` | SED prediction results |
| `Stress_predictions-allper.txt` | Stress prediction results |

The old names `toughness_predictions-allper.txt` and
`strength_predictions-allper.txt` are not used in this organized project.

## Environment

Python 3.10 is recommended.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On Linux or macOS:

```bash
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Training

```bash
python training/3dcnn_biphasic_composite_analysis.py
```

## Regenerate Predictions

The organized prediction outputs are already included in
`prediction_outputs/Results/`. To regenerate SED and Stress from
`trained_model/my_model.h5`, run:

```bash
python prediction/predict_sed_stress.py --overwrite
```

By default this reads from:

```text
prediction_outputs/Results/
```

and writes regenerated files to:

```text
prediction_outputs/Regenerated_from_model/
```

To process one stiff-unit folder:

```bash
python prediction/predict_sed_stress.py --folder "96%_stiff_units" --overwrite
```
