# 2D-NIR-spectrogram-modelling

![Python](https://img.shields.io/badge/Python-3.12.10-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.20.0-orange)
![Keras](https://img.shields.io/badge/Keras-3.13.0-red)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.8.0-green)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange)

## Overview

This repository provides Python code to reproduce the computational procedures employed for predicting moisture content in paddy rice using near-infrared (NIR) spectroscopy coupled with conventional chemometric, machine-learning, and deep-learning approaches.

The study investigates the applicability of one-dimensional NIR spectra and two-dimensional spectral representations for non-destructive moisture content prediction. In addition, moisture adsorption kinetics, exploratory spectral analysis, moisture content classification, and model interpretability are investigated.

This repository is intended to facilitate methodological transparency, computational reproducibility, and further development of spectroscopy-based approaches for agricultural product quality assessment.

## Research Objectives

- Investigate moisture adsorption kinetics in paddy rice during storage under controlled relative humidity.
- Explore spectral variations associated with moisture content and paddy rice varieties.
- Classify paddy rice samples according to a moisture content threshold of 14% wet basis.
- Develop quantitative prediction models using one-dimensional NIR spectra.
- Investigate recurrence plot (RP) and Gramian angular summation field (GASF) transformations for two-dimensional spectral modelling.
- Compare conventional chemometric, machine-learning, and deep-learning approaches.
- Investigate model interpretability using SHapley Additive exPlanations (SHAP).

## Notebook Descriptions

### Preliminary and Exploratory Analyses

| Notebook | Description |
|---|---|
| [00_Kinetic_analysis.ipynb](00_Kinetic_analysis.ipynb) | Moisture adsorption kinetics |
| [00_Moisture_classification.ipynb](00_Moisture_classification.ipynb) | Moisture content classification |
| [00_PCA.ipynb](00_PCA.ipynb) | Exploratory spectral analysis using PCA |

### One-Dimensional Regression Modelling

| Notebook | Description |
|---|---|
| [01_PLS_Regressors.ipynb](01_PLS_Regressors.ipynb) | Partial least squares regression |
| [01_SVM_Regressors.ipynb](01_SVM_Regressors.ipynb) | Support vector regression |
| [01_MLP_Regressors.ipynb](01_MLP_Regressors.ipynb) | Multilayer perceptron regression |
| [01_1D_CNN_Regressor.ipynb](01_1D_CNN_Regressor.ipynb) | One-dimensional CNN regression |

### Two-Dimensional Regression Modelling

| Notebook | Description |
|---|---|
| [01_2DCNN_NIR_RP.ipynb](01_2DCNN_NIR_RP.ipynb) | 2D-CNN using RP representations |
| [01_2DCNN_NIR_GASF.ipynb](01_2DCNN_NIR_GASF.ipynb) | 2D-CNN using GASF representations |
| [01_AlexNet_NIR_RP.ipynb](01_AlexNet_NIR_RP.ipynb) | AlexNet using RP representations |
| [01_AlexNet_NIR_GASF.ipynb](01_AlexNet_NIR_GASF.ipynb) | AlexNet using GASF representations |
| [01_ResNet_NIR_RP.ipynb](01_ResNet_NIR_RP.ipynb) | ResNet50 using RP representations |
| [01_ResNet_NIR_GASF.ipynb](01_ResNet_NIR_GASF.ipynb) | ResNet50 using GASF representations |

### Model Interpretability

| Notebook | Description |
|---|---|
| [02_SHAP_1D_Analysis.ipynb](02_SHAP_1D_Analysis.ipynb) | SHAP analysis of one-dimensional models |
| [02_SHAP_1D_VisualOnly.ipynb](02_SHAP_1D_VisualOnly.ipynb) | Visualisation of one-dimensional SHAP results |
| [02_SHAP_2D_Analysis.ipynb](02_SHAP_2D_Analysis.ipynb) | SHAP analysis of two-dimensional models |

## Model Performance Evaluation

The quantitative prediction models were evaluated using the following statistical metrics:

- Coefficient of determination (R²)
- Root mean square error of calibration (RMSEC)
- Root mean square error of cross-validation (RMSECV)
- Root mean square error of prediction (RMSEP)
- Mean absolute error (MAE)
- Slope and intercept
- Bias
- Ratio of performance to deviation (RPD)

## Computational Environment

The original computational analyses were performed using the following hardware and software configurations:

| Component | Specification |
|---|---|
| Programming language | Python 3.12.10 |
| Development environment | Visual Studio Code 1.150.0 |
| Interactive environment | Jupyter Notebook |
| Operating system | Windows 11 Pro (64-bit) |
| Processor | Intel Core Ultra 7 265K (3.90 GHz) |
| Graphics processing unit | NVIDIA GeForce RTX 3080 Ti |

## Software Dependencies

The principal Python packages and their versions are listed below.

| Package | Version |
|---|---|
| NumPy | 2.3.5 |
| pandas | 2.3.3 |
| SciPy | 1.16.3 |
| scikit-learn | 1.8.0 |
| TensorFlow | 2.20.0 |
| Keras | 3.13.0 |
| Matplotlib | 3.10.8 |
| seaborn | 0.13.2 |
| SHAP | 0.52.0 |
| scikit-image | 0.26.0 |
| h5py | 3.15.1 |

The software dependency versions are also provided in
[requirements.txt](requirements.txt).

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/bioresource/2D-NIR-spectrogram-modelling.git
cd 2D-NIR-spectrogram-modelling
```

### 2. Create a virtual environment

Python 3.12 is recommended to reproduce the original computational environment.

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```bash
.venv\Scripts\activate
```

Alternatively, on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install the required dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Install Jupyter Notebook

```bash
python -m pip install notebook ipykernel
```

### 5. Launch Jupyter Notebook

```bash
jupyter notebook
```

Alternatively, the notebooks can be opened directly using Visual Studio Code with the Python and Jupyter extensions installed.


## Contact and Support

For questions regarding the computational procedures, model implementations, or reproducibility of the analyses, please open an issue in this repository.

## Acknowledgements

This research is funded by the Indonesian Endowment Fund for Education (LPDP) on behalf of the Indonesian Ministry of Higher Education, Science and Technology and managed under the EQUITY Program (Contract Number: 4301/B3/DT.03.08/2025 and 10107/UN1.P/Dit.Keu/HK.08.00/2025)
