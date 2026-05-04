"""
model_evaluation.py
-------------------
Metrics computation, model comparison, and visualisation.

Outputs
-------
* Console / log: tabular model comparison
* outputs/model_comparison.csv
* outputs/model_performance.png   — R² bar chart for all models
* outputs/actual_vs_predicted.png — scatter for best model
"""

from typing import Dict, Tuple

import matplotlib
matplotlib.use("Agg")  # non-interactive backend

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from src.config import (
    ACT_VS_PRED_PLOT_PATH,
    MODEL_COMPARISON_PATH,
    PERFORMANCE_PLOT_PATH,
)
from src.utils import ensure_directories, get_logger

logger = get_logger(__name__)

# ── Colour palette ────────────────────────────────────────────────────────────
PALETTE = ["#2D6A4F", "#40916C", "#52B788", "#B7E4C7"]


# ── Metrics ───────────────────────────────────────────────────────────────────

def compute_metrics(
    model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> Dict[str, float]:
    """
    Compute R², MAE, and MSE for a fitted model on the test set.

    Parameters
    ----------
    model : fitted sklearn estimator
    X_test : pd.DataFrame
    y_test : pd.Series

    Returns
    -------
    dict with keys: r2, mae, mse
    """
    y_pred = model.predict(X_test)
    return {
        "r2":  round(r2_score(y_test, y_pred), 4),
        "mae": round(mean_absolute_error(y_test, y_pred), 4),
        "mse": round(mean_squared_error(y_test, y_pred), 4),
    }


def evaluate_all_models(
    models: Dict[str, object],
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> pd.DataFrame:
    """
    Evaluate every model and return a comparison DataFrame.

    Parameters
    ----------
    models : dict  {name: fitted estimator}
    X_test : pd.DataFrame
    y_test : pd.Series

    Returns
    -------
    pd.DataFrame
        Columns: Model, R2, MAE, MSE — sorted by R2 descending.
    """
    rows = []
    for name, model in models.items():
        m = compute_metrics(model, X_test, y_test)
        rows.append({"Model": name, "R2": m["r2"], "MAE": m["mae"], "MSE": m["mse"]})
        logger.info("%-25s R²=%.4f  MAE=%.4f  MSE=%.4f", name, m["r2"], m["mae"], m["mse"])

    df = pd.DataFrame(rows).sort_values("R2", ascending=False).reset_index(drop=True)
    return df


def select_best_model(
    results_df: pd.DataFrame,
    models: Dict[str, object],
) -> Tuple[str, object]:
    """
    Return the name and estimator of the best model (highest R²).

    Parameters
    ----------
    results_df : pd.DataFrame   output of evaluate_all_models()
    models : dict               {name: estimator}

    Returns
    -------
    (best_name, best_estimator)
    """
    best_name = results_df.iloc[0]["Model"]
    logger.info("Best model: %s (R²=%.4f)", best_name, results_df.iloc[0]["R2"])
    return best_name, models[best_name]


# ── Visualisation ─────────────────────────────────────────────────────────────

def plot_model_comparison(results_df: pd.DataFrame) -> None:
    """
    Bar chart comparing R² scores of all models.

    Saved to PERFORMANCE_PLOT_PATH.

    Parameters
    ----------
    results_df : pd.DataFrame
    """
    ensure_directories("outputs")
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(
        results_df["Model"],
        results_df["R2"],
        color=PALETTE[: len(results_df)],
        edgecolor="white",
        height=0.55,
    )
    ax.bar_label(bars, fmt="%.4f", padding=4, fontsize=10)
    ax.set_xlabel("R² Score", fontsize=12)
    ax.set_title("Model Comparison — R² on Test Set", fontsize=14, fontweight="bold")
    ax.set_xlim(0, 1.05)
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.savefig(PERFORMANCE_PLOT_PATH, dpi=150)
    plt.close()
    logger.info("Model performance chart saved → %s", PERFORMANCE_PLOT_PATH)


def plot_actual_vs_predicted(
    best_model,
    X_test: pd.DataFrame,
    y_test: pd.Series,
    model_name: str,
) -> None:
    """
    Scatter plot of actual versus predicted prices for the best model.

    Saved to ACT_VS_PRED_PLOT_PATH.

    Parameters
    ----------
    best_model : fitted estimator
    X_test : pd.DataFrame
    y_test : pd.Series
    model_name : str
    """
    ensure_directories("outputs")
    y_pred = best_model.predict(X_test)

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.scatter(y_test, y_pred, alpha=0.45, color=PALETTE[1], edgecolors="white", s=50)

    # Perfect-prediction line
    lims = [min(y_test.min(), y_pred.min()), max(y_test.max(), y_pred.max())]
    ax.plot(lims, lims, "r--", linewidth=1.5, label="Perfect prediction")

    ax.set_xlabel("Actual Price (Lakhs)", fontsize=12)
    ax.set_ylabel("Predicted Price (Lakhs)", fontsize=12)
    ax.set_title(f"Actual vs Predicted — {model_name}", fontsize=14, fontweight="bold")
    ax.legend(fontsize=10)
    ax.grid(alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    plt.savefig(ACT_VS_PRED_PLOT_PATH, dpi=150)
    plt.close()
    logger.info("Actual vs Predicted chart saved → %s", ACT_VS_PRED_PLOT_PATH)


def save_comparison_csv(results_df: pd.DataFrame) -> None:
    """
    Persist the model comparison table to a CSV file.

    Parameters
    ----------
    results_df : pd.DataFrame
    """
    ensure_directories("outputs")
    results_df.to_csv(MODEL_COMPARISON_PATH, index=False)
    logger.info("Model comparison CSV saved → %s", MODEL_COMPARISON_PATH)


def print_summary_table(results_df: pd.DataFrame) -> None:
    """
    Print a neatly formatted summary table to stdout.

    Parameters
    ----------
    results_df : pd.DataFrame
    """
    separator = "=" * 60
    header = f"{'Model':<28} {'R²':>8} {'MAE':>10} {'MSE':>10}"
    logger.info(f"\n{separator}")
    logger.info("  MODEL EVALUATION SUMMARY")
    logger.info(separator)
    logger.info(header)
    logger.info("-" * 60)
    for _, row in results_df.iterrows():
        logger.info(
            f"{row['Model']:<28} {row['R2']:>8.4f} {row['MAE']:>10.4f} {row['MSE']:>10.4f}"
        )
    logger.info(separator)
    logger.info(f"  Best model: {results_df.iloc[0]['Model']}")
    logger.info(f"{separator}\n")