# 🏠 Bangalore House Price Prediction

A production-grade, modular Machine Learning pipeline that predicts residential
property prices in Bangalore using the public Bangalore Housing dataset.

---

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [How to Run](#how-to-run)
- [Output Explanation](#output-explanation)
- [Model Summary](#model-summary)

---

## Project Overview

This system implements a full ML pipeline:

| Stage | Description |
|---|---|
| **Preprocessing** | Drop irrelevant columns, impute/drop missing values, parse BHK, clean sqft |
| **Feature Engineering** | Create price_per_sqft, remove outliers, normalise locations, OHE |
| **Training** | Linear Regression, Decision Tree, Random Forest, Gradient Boosting |
| **Tuning** | GridSearchCV on Random Forest and Gradient Boosting |
| **Evaluation** | R², MAE, MSE on a held-out 20 % test set |
| **Persistence** | Best model saved as `models/trained_model.pkl` |

---

## Project Structure

```
house_price_project/
│
├── data/
│   └── bengaluru_house_data.csv        ← Raw dataset (place here)
│
├── notebooks/
│   └── EDA.ipynb                       ← Optional exploratory analysis
│
├── src/
│   ├── config.py                       ← All paths & hyperparameters
│   ├── utils.py                        ← Logging, I/O helpers
│   ├── data_preprocessing.py           ← Cleaning pipeline
│   ├── feature_engineering.py          ← Outlier removal, encoding
│   ├── model_training.py               ← Model definitions + GridSearchCV
│   └── model_evaluation.py             ← Metrics + visualisations
│
├── models/
│   └── trained_model.pkl               ← Best model (auto-generated)
│
├── outputs/
│   ├── model_comparison.csv            ← R², MAE, MSE for all models
│   ├── model_performance.png           ← Bar chart: R² by model
│   └── actual_vs_predicted.png         ← Scatter: best model predictions
│
├── main.py                             ← Pipeline entry point
├── requirements.txt
└── README.md
```

---

## Setup Instructions

### 1. Clone / download the project
```bash
git clone <repo-url>
cd house_price_project
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add the dataset
Download `bengaluru_house_data.csv` from
[Kaggle – Bangalore House Price Data](https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data)
and place it inside `data/`:
```
data/bengaluru_house_data.csv
```

---

## How to Run

```bash
python main.py
```

The pipeline will log each step to the console and write all outputs
automatically.

---

## Output Explanation

| File | Description |
|---|---|
| `outputs/model_comparison.csv` | R², MAE, MSE for every trained model, sorted by R² |
| `outputs/model_performance.png` | Horizontal bar chart comparing R² scores |
| `outputs/actual_vs_predicted.png` | Scatter plot — actual vs. predicted prices for the best model |
| `models/trained_model.pkl` | Serialised best estimator, ready for inference |

---

## Model Summary

| Model | Tuned? |
|---|---|
| Linear Regression | ✗ |
| Decision Tree | ✗ |
| Random Forest | ✅ GridSearchCV |
| Gradient Boosting | ✅ GridSearchCV |

The best model (highest test-set R²) is automatically selected and saved.

---

## Loading the Model for Inference

```python
from src.utils import load_model

model = load_model("models/trained_model.pkl")
prediction = model.predict(X_new)   # X_new must match training columns
```

---

## Tech Stack

- **Python 3.8+**
- pandas · numpy · scikit-learn · matplotlib · seaborn · joblib