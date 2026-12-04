# A Practical Framework for Developing and Evaluating In-Situ Defect Detection Systems in Laser Powder Bed Fusion

## Overview

This repository contains the Jupyter Notebooks, supporting datasets, trained machine learning models and associated results for the development and evaluation of in-situ defective region detection systems in laser powder bed fusion (L-PBF) using optical tomography (OT).

The investigated machine learning models include a convolutional neural network (CNN), referred to as NoCTUS, a support vector machine (SVM) and a random forest (RF). Three variants of the CNN are investigated using different loss functions: BCE, wBCE and BIoU.

## Repository Contents

| Notebook | Description |
|---|---|
| CNN Development.ipynb | CNN dataset preparation, architecture, loss functions, hyperparameter optimisation and model selection. |
| SVM and RF Development.ipynb | Statistical feature extraction, hyperparameter optimisation, model selection and verification of the fitted SVM and RF classifiers. |
| Model Calibration and Evaluation.ipynb | Model calibration, conventional classification metrics, probability of detection (POD), false call analysis (FCA) and sensitivity to the nominal false positive rate (FPR). |
| NoCTUS Generalisation.ipynb | Investigation of the generalisation capabilities of the selected CNN-wBCE model using additional defective region geometries, defect-seeding mechanisms, a recoater streak and a geometrically complex turbine blade. |

The `Notebook Data` directory contains the datasets, trained models, hyperparameter optimisation results and supporting files required by the notebooks.

## Software Requirements

The notebooks were developed and executed using Python 3.12.2. The relevant Python packages and their versions are provided in `requirements.txt`.

## Installation and Execution

1. Download and extract the repository ZIP archive.
2. Create a Python environment, preferably using Python 3.12.2.
3. Install the required packages using:

   `pip install -r requirements.txt`

4. Launch JupyterLab from the extracted repository directory using:

   `jupyter lab`

5. Open the desired notebook.

The relative directory structure must be maintained, with all four notebooks located alongside the `Notebook Data` directory.

## Recommended Notebook Order

1. CNN Development
2. SVM and RF Development
3. Model Calibration and Evaluation
4. NoCTUS Generalisation

The original trained models and hyperparameter optimisation results are provided to facilitate reproducibility without requiring model retraining. Hyperparameter optimisation and model fitting are disabled by default.

## Hardware

The original model development and evaluation were performed using the following hardware:

- GPU: NVIDIA GeForce RTX 4070
- CPU: Intel Core i7-12700F
- RAM: 64 GB

Equivalent hardware is not necessarily required. However, execution times and memory requirements vary depending on the computational resources available. GPU acceleration is recommended for computationally intensive CNN operations.

## Reproducibility

A random seed of 42 is used throughout the notebooks. Previously generated datasets, trained models and associated results are provided to facilitate reproduction of the presented findings.

Minor numerical differences may occur when using different hardware or software environments.

## Citation

If you use the code, datasets or trained models provided in this repository, please cite the associated publication and this Zenodo record.