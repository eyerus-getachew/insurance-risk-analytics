# Insurance Risk Analytics & Predictive Modeling

## Project Overview

This project focuses on analyzing real-world car insurance data for AlphaCare Insurance Solutions (ACIS), a South African insurance company aiming to optimize marketing strategies and improve risk-based pricing.

Using 18 months of historical insurance claim data, the project explores customer risk patterns, evaluates profitability metrics, and builds a reproducible analytics pipeline using Git, GitHub, and DVC.

---

# Business Objective

The primary objectives are:

- Identify low-risk customer segments
- Analyze insurance claim behavior
- Understand profitability drivers
- Build reproducible data pipelines
- Prepare data for predictive risk modeling

---

# Project Structure

```text
insurance-risk-analytics/

├── .github/
│   └── workflows/
│       └── ci.yml

├── data/

├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_hypothesis_testing.ipynb
│   └── 03_modeling.ipynb

├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── eda_utils.py
│   ├── hypothesis_tests.py
│   └── modeling.py

├── reports/
│   └── final_report.md

├── tests/

├── .dvc/

├── requirements.txt

├── README.md

└── dvc.yaml
```

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Git & GitHub
- DVC (Data Version Control)

---

# Task 1 — Exploratory Data Analysis (EDA)

## Objectives

- Understand insurance portfolio performance
- Analyze premiums and claims
- Detect outliers and missing values
- Explore geographic and demographic trends
- Identify profitability drivers

## Key Analyses Performed

### Data Quality Assessment

- Missing value analysis
- Data type inspection
- Handling categorical and numerical null values

### Univariate Analysis

- Histograms for numerical variables
- Bar charts for categorical variables

### Bivariate & Multivariate Analysis

- Correlation matrix
- Premium vs claim relationships
- Loss ratio analysis

### Geographic Trends

- Province-level premium comparisons
- Vehicle make distribution across provinces

### Outlier Detection

- Boxplots for:
  - TotalClaims
  - TotalPremium
  - CustomValueEstimate

---

# Key Metrics

## Loss Ratio

```text
Loss Ratio = TotalClaims / TotalPremium
```

Measures portfolio profitability.

## Margin

```text
Margin = TotalPremium - TotalClaims
```

Measures policy-level profit contribution.

---

# Task 2 — Data Version Control (DVC)

## Objective

Establish a reproducible and auditable data pipeline using DVC.

## DVC Workflow

- Raw dataset tracked using DVC
- Cleaned dataset versioned separately
- Local DVC remote storage configured

## DVC Commands Used

### Initialize DVC

```bash
dvc init
```

### Add Dataset

```bash
dvc add data/MachineLearningRating_v3.txt
```

### Push Data to Local Storage

```bash
dvc push
```

---

# Reproducing the Project

## Clone Repository

```bash
git clone <repository-url>
cd insurance-risk-analytics
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Pull DVC Data

```bash
dvc pull
```

---

# Dataset Information

The dataset contains:

- Policy information
- Client demographics
- Vehicle specifications
- Geographic information
- Claims and premium data

Period Covered:

- February 2014 – August 2015

---

# Future Work

- Hypothesis testing
- A/B testing
- Predictive modeling
- Risk-based pricing models
- Model interpretability using SHAP/LIME

---
