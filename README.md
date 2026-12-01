# possum-head-length-prediction
Regression project using a Possum dataset, scikit-learn preprocessing pipelines, and Linear Regression to predict head length.
# Possum Head Length Prediction

A machine learning regression project that uses physical measurements and
other recorded attributes of possums to predict head length.

## Project Overview

This project explores a Possum dataset, prepares the data for machine
learning, and builds a Linear Regression model to predict possum head length.

The workflow includes exploratory data analysis, missing-value handling,
feature preprocessing, a train-test split, model training, evaluation,
and exporting the trained preprocessing-and-model pipeline.

## Problem Statement

Predict the possum head length (`hdlngth`) from the other available
attributes in the dataset.

## Dataset

The notebook works with a dataset containing 104 records and 13 columns.
The columns include:

- `case`
- `site`
- `Pop`
- `gender`
- `age`
- `hdlngth`
- `skullw`
- `totlngth`
- `taill`
- `footlgth`
- `earconch`
- `eye`
- `chest`
- `belly`

The target variable is `hdlngth`.

> Add the dataset's original source and attribution here before publishing.
> Do not claim a source or license unless you have verified it.

## Workflow

1. Load the dataset and inspect its structure.
2. Explore descriptive statistics and missing values.
3. Examine relationships between variables.
4. Separate the input features and target.
5. Split the data into training and test sets.
6. Preprocess numerical and categorical features.
7. Train a Linear Regression model.
8. Evaluate the model on the test set.
9. Export the fitted pipeline using Joblib.

## Preprocessing

The notebook uses a scikit-learn `ColumnTransformer` with separate
preprocessing pipelines:

- Numerical features: median imputation and standardization.
- Categorical features: most-frequent imputation and one-hot encoding.
- One-hot encoding uses `drop="first"` and `handle_unknown="ignore"`.

The preprocessing steps and Linear Regression estimator are combined
into a single scikit-learn pipeline.

## Model

**Algorithm:** Linear Regression  
**Task:** Regression  
**Target:** `hdlngth`  
**Train-test split:** 80% training, 20% testing  
**Random state:** 42

## Evaluation Results

The notebook currently reports the following test-set metrics:

| Metric | Result |
|---|---:|
| R² | 0.5271 |
| MAE | 1.5668 |
| MSE | 3.6024 |
| RMSE | 1.8980 |

These results are from the notebook's current workflow. They may change
after reviewing the feature set and preprocessing approach.

## Project Files

- `possum.ipynb` — data exploration, preprocessing, model training, and evaluation.
- `possum.csv` — dataset used by the notebook, if included.
- `Possum_Head_Length_Predictor_Pipeline.pkl` — exported fitted pipeline.
- `requirements.txt` — Python packages used by the project.

## Setup

Create and activate a Python environment, then install the dependencies:

```bash
pip install -r requirements.txt
