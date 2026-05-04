"""
config.py
---------
Centralized configuration for the Bangalore House Price Prediction project.
All paths, constants, and hyperparameter grids are defined here.
"""

import os

# ── Base paths ──────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR   = os.path.join(BASE_DIR, "data")
MODEL_DIR  = os.path.join(BASE_DIR, "models")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# ── File paths ───────────────────────────────────────────────────────────────
RAW_DATA_PATH          = os.path.join(DATA_DIR,   "bengaluru_house_data.csv")
TRAINED_MODEL_PATH     = os.path.join(MODEL_DIR,  "trained_model.pkl")
COLUMNS_PATH           = os.path.join(MODEL_DIR,  "columns.pkl")
MODEL_COMPARISON_PATH  = os.path.join(OUTPUT_DIR, "model_comparison.csv")
ACT_VS_PRED_PLOT_PATH  = os.path.join(OUTPUT_DIR, "actual_vs_predicted.png")
PERFORMANCE_PLOT_PATH  = os.path.join(OUTPUT_DIR, "model_performance.png")

# ── Preprocessing ────────────────────────────────────────────────────────────
COLUMNS_TO_DROP = ["area_type", "availability", "society"]
TARGET_COLUMN   = "price"
MIN_SQFT_PER_BHK = 300          # sq-ft per bedroom floor
RARE_LOCATION_THRESHOLD = 10    # locations with ≤ this many rows → "other"

# ── Train / test split ───────────────────────────────────────────────────────
TEST_SIZE    = 0.20
RANDOM_STATE = 42

# ── Hyperparameter grids ─────────────────────────────────────────────────────
RF_PARAM_GRID = {
    "n_estimators":      [50, 100, 200],
    "max_depth":         [None, 10, 20],
    "min_samples_split": [2, 5],
}

GB_PARAM_GRID = {
    "n_estimators":  [100, 200],
    "learning_rate": [0.05, 0.1, 0.2],
    "max_depth":     [3, 5],
}

GRIDSEARCH_CV      = 3
GRIDSEARCH_SCORING = "r2"
GRIDSEARCH_JOBS    = -1