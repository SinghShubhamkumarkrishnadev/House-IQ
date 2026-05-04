"""
main.py
-------
End-to-end orchestration of the Bangalore House Price Prediction pipeline.

Usage
-----
    python main.py

Steps
-----
1.  Load raw dataset
2.  Preprocess (drop columns, handle nulls, parse BHK, clean sqft)
3.  Feature engineering (outlier removal, location encoding)
4.  Train/test split
5.  Train all models (with GridSearchCV for RF & GB)
6.  Evaluate models (R², MAE, MSE)
7.  Print summary comparison table
8.  Save outputs: CSV, charts
9.  Save best model to models/trained_model.pkl
"""

import sys
import os

# Make src importable from project root
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.config import (
    COLUMNS_PATH,
    MODEL_DIR,
    OUTPUT_DIR,
    RAW_DATA_PATH,
    TRAINED_MODEL_PATH,
)
from src.data_preprocessing import load_data, preprocess
from src.feature_engineering import engineer_features
from src.model_evaluation import (
    evaluate_all_models,
    plot_actual_vs_predicted,
    plot_model_comparison,
    print_summary_table,
    save_comparison_csv,
    select_best_model,
)
from src.model_training import split_features_target, split_train_test, train_all_models
from src.utils import ensure_directories, get_logger, save_columns, save_model

logger = get_logger("main")


def run_pipeline() -> None:
    """Execute the complete ML pipeline from raw data to saved model."""

    logger.info("=" * 60)
    logger.info("  Bangalore House Price Prediction Pipeline")
    logger.info("=" * 60)

    # ── 0. Ensure output directories exist ────────────────────────────────
    ensure_directories(MODEL_DIR, OUTPUT_DIR)

    # ── 1. Load ───────────────────────────────────────────────────────────
    raw_df = load_data(RAW_DATA_PATH)

    # ── 2. Preprocess ─────────────────────────────────────────────────────
    clean_df = preprocess(raw_df)

    # ── 3. Feature engineering ────────────────────────────────────────────
    model_df = engineer_features(clean_df)

    # ── 4. Split ──────────────────────────────────────────────────────────
    X, y = split_features_target(model_df)

    # ── 4a. Save feature columns for backend API ──────────────────────────
    #   Must be saved AFTER feature engineering (OHE expands location columns)
    #   and BEFORE training so the column list reflects exactly what the model
    #   will see. The FastAPI backend loads this file to reconstruct the
    #   zero-filled input DataFrame on every prediction request.
    save_columns(list(X.columns), COLUMNS_PATH)

    X_train, X_test, y_train, y_test = split_train_test(X, y)

    # ── 5. Train ──────────────────────────────────────────────────────────
    models = train_all_models(X_train, y_train)

    # ── 6. Evaluate ───────────────────────────────────────────────────────
    results_df = evaluate_all_models(models, X_test, y_test)

    # ── 7. Print summary ──────────────────────────────────────────────────
    print_summary_table(results_df)

    # ── 8. Save outputs ───────────────────────────────────────────────────
    save_comparison_csv(results_df)
    plot_model_comparison(results_df)

    best_name, best_model = select_best_model(results_df, models)
    plot_actual_vs_predicted(best_model, X_test, y_test, best_name)

    # ── 9. Persist best model ─────────────────────────────────────────────
    save_model(best_model, TRAINED_MODEL_PATH)

    logger.info("Pipeline complete. All outputs saved.")
    logger.info("Best model : %s  →  %s", best_name, TRAINED_MODEL_PATH)
    logger.info("Feature cols saved →  %s", COLUMNS_PATH)


if __name__ == "__main__":
    run_pipeline()