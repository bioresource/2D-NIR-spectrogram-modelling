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

## Computational Workflow

```mermaid
flowchart TD
    A[NIR absorbance spectra] --> B[Spectral binning]
    B --> C[Spectral preprocessing]
    C --> D[One-dimensional spectra]
    C --> E[Two-dimensional representations]
    D --> F[PLS, SVR, MLP and 1D-CNN]
    E --> G[Recurrence plot]
    E --> H[Gramian angular summation field]
    G --> I[2D-CNN, AlexNet and ResNet50]
    H --> I
    F --> J[Prediction performance evaluation]
    I --> J
    J --> K[Model interpretation using SHAP]
```

## Spectral Configuration

| Parameter | Configuration |
|---|---|
| Spectral measurement mode | Absorbance |
| Investigated wavelength range | 1000–2500 nm |
| Original spectral interval | 1 nm |
| Original spectral variables | 1501 |
| Spectral binning factor | 5 |
| Binning strategy | Non-overlapping averaging |
| Endpoint handling | Exclusion of the remaining channel at 2500 nm |
| Final spectral variables | 300 |
| Representative wavelength range | 1002–2497 nm |
| Effective spectral interval | 5 nm |

## Spectral Preprocessing

The following spectral preprocessing configurations were investigated:

- Raw spectra (Raw)
- Standard normal variate (SNV)
- Detrending (DT)
- Combined SNV and detrending (SNV+DT)

## Two-Dimensional Spectral Representations

The one-dimensional NIR spectra were transformed into two-dimensional numerical matrices using the following approaches:

### Recurrence Plot (RP)

RP representations were constructed by calculating pairwise Euclidean distances between embedded spectral vectors along the wavelength-channel indices.

- Embedding dimension: 3
- Index delay: 1
- Matrix dimensions: 298 × 298
- Number of input channels: 1
- Thresholding: None

### Gramian Angular Summation Field (GASF)

GASF representations encode spectral information through angular relationships between pairs of wavelength-channel indices.

- Input spectral variables: 300
- Matrix dimensions: 300 × 300
- Number of input channels: 1

Both representations were directly supplied to the deep-learning models as single-channel numerical matrices without pseudocolour conversion or image resizing.

## Investigated Modelling Approaches

### Moisture Adsorption Kinetics

- Peleg's model

### Exploratory Analysis

- Principal component analysis (PCA)

### Classification

- Moisture content classification using chemometric and machine-learning approaches

### One-Dimensional Regression

- Partial least squares regression (PLSR)
- Support vector regression (SVR)
- Multilayer perceptron (MLP)
- One-dimensional convolutional neural network (1D-CNN)

### Two-Dimensional Regression

- Two-dimensional convolutional neural network (2D-CNN)
- AlexNet
- ResNet50

### Model Interpretability

- SHapley Additive exPlanations (SHAP)
- Identification of influential spectral variables
- Interpretation of one-dimensional and two-dimensional model predictions

## Repository Structure

```text
2D-NIR-spectrogram-modelling/
│
├── src/
│
├── 00_Kinetic_analysis.ipynb
├── 00_Moisture_classification.ipynb
├── 00_PCA.ipynb
│
├── 01_PLS_Regressors.ipynb
├── 01_SVM_Regressors.ipynb
├── 01_MLP_Regressors.ipynb
├── 01_1D_CNN_Regressor.ipynb
│
├── 01_2DCNN_NIR_RP.ipynb
├── 01_2DCNN_NIR_GASF.ipynb
├── 01_AlexNet_NIR_RP.ipynb
├── 01_AlexNet_NIR_GASF.ipynb
├── 01_ResNet_NIR_RP.ipynb
├── 01_ResNet_NIR_GASF.ipynb
│
├── 02_SHAP_1D_Analysis.ipynb
├── 02_SHAP_1D_VisualOnly.ipynb
├── 02_SHAP_2D_Analysis.ipynb
│
├── requirements.txt
└── README.md
```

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

## Summary of Prediction Performance

The following table summarises the highest observed prediction performance for each spectral representation in the revised analysis.

| Spectral representation | Model | Preprocessing | R²p | RMSEP (% w.b.) | RPD |
|---|---|---|---:|---:|---:|
| One-dimensional | PLS | SNV | **0.910** | **0.714** | **3.335** |
| RP | AlexNet | Raw | 0.898 | 0.762 | 3.127 |
| GASF | AlexNet | Raw | 0.899 | 0.756 | 3.150 |

Although two-dimensional spectral representations provided competitive prediction performance, conventional PLS combined with SNV preprocessing achieved the highest observed predictive performance among the investigated configurations.

These results suggest that increasing modelling complexity does not necessarily translate into improved predictive accuracy.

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

## Usage

The notebooks are organised according to the major computational stages of the study.

1. Perform moisture adsorption kinetic analysis and exploratory spectral analysis using the notebooks beginning with `00_`.
2. Perform conventional chemometric, machine-learning, and deep-learning regression analyses using the notebooks beginning with `01_`.
3. Perform model interpretation and visualisation using the notebooks beginning with `02_`.

Before executing the notebooks, users should verify that the required datasets, file paths, and any model weights referenced by the notebooks are available in their local environment.

## Reproducibility

The repository provides the computational implementations associated with the study, including spectral preprocessing, spectral transformations, model construction, training procedures, performance evaluation, and model interpretation.

Minor numerical differences may occur when reproducing the analyses due to differences in hardware configurations, software versions, random initialisation, and non-deterministic deep-learning operations.

Independent experimental batches are recommended for further assessment of model reproducibility, robustness, and generalisation capability.

## Data Availability

Please refer to the Data Availability Statement in the associated manuscript for information regarding access to the experimental datasets.

## Associated Publication

The bibliographic information and DOI of the associated research article will be provided following publication.

## Citation

If you use or adapt the computational implementations provided in this repository, please cite the associated research article once published.

Repository URL:

https://github.com/bioresource/2D-NIR-spectrogram-modelling

## Contact and Support

For questions regarding the computational procedures, model implementations, or reproducibility of the analyses, please open an issue in this repository.

## Acknowledgements

The authors acknowledge the contributions of all collaborators involved in the experimental investigation, data acquisition, computational analyses, and preparation of the associated research manuscript.
