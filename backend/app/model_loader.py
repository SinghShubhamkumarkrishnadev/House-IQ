"""
model_loader.py
---------------
Responsible for loading ML artifacts (model + feature columns) exactly
once at application startup.  All other modules import the module-level
singletons `model` and `feature_columns` — never reload them per request.

Design
------
* Uses a module-level singleton pattern: objects are initialised when the
  module is first imported and reused for every subsequent request.
* Raises a clear RuntimeError at startup if either artifact is missing,
  so the server fails fast rather than returning silent prediction errors.
"""

from typing import Any, List

import joblib

from app.config import COLUMNS_PATH, MODEL_PATH
from app.utils import get_logger

logger = get_logger(__name__)

# ── Singletons (populated at import time) ─────────────────────────────────────
_model: Any = None
_feature_columns: List[str] = []


def _load_artifacts() -> None:
    """
    Load the trained model and feature column list from disk.

    Called once when this module is first imported.
    Populates module-level singletons _model and _feature_columns.

    Raises
    ------
    RuntimeError
        If either artifact file cannot be found or loaded.
    """
    global _model, _feature_columns

    logger.info("Loading model from: %s", MODEL_PATH)
    try:
        _model = joblib.load(MODEL_PATH)
        logger.info("Model loaded successfully. Type: %s", type(_model).__name__)
    except FileNotFoundError as exc:
        raise RuntimeError(
            f"Trained model not found at '{MODEL_PATH}'. "
            "Run the training pipeline first (python main.py)."
        ) from exc

    logger.info("Loading feature columns from: %s", COLUMNS_PATH)
    try:
        _feature_columns = joblib.load(COLUMNS_PATH)
        logger.info("Feature columns loaded. Count: %d", len(_feature_columns))
    except FileNotFoundError as exc:
        raise RuntimeError(
            f"Feature columns file not found at '{COLUMNS_PATH}'. "
            "Re-run training to regenerate columns.pkl."
        ) from exc


# Trigger loading immediately on import
_load_artifacts()


# ── Public accessors ──────────────────────────────────────────────────────────

def get_model() -> Any:
    """
    Return the loaded scikit-learn estimator.

    Returns
    -------
    Any
        A fitted sklearn estimator with a .predict() method.

    Raises
    ------
    RuntimeError
        If the model failed to load during startup.
    """
    if _model is None:
        raise RuntimeError("Model is not loaded. Check startup logs.")
    return _model


def get_feature_columns() -> List[str]:
    """
    Return the ordered list of feature columns expected by the model.

    Returns
    -------
    List[str]
        Column names in the same order used during training.

    Raises
    ------
    RuntimeError
        If columns failed to load during startup.
    """
    if not _feature_columns:
        raise RuntimeError("Feature columns are not loaded. Check startup logs.")
    return _feature_columns


def is_model_loaded() -> bool:
    """Convenience check used by the health endpoint."""
    return _model is not None and bool(_feature_columns)



def get_locations() -> List[str]:
    """
    Derive the list of known location names from the feature columns.

    During training, pd.get_dummies() converted each location into a binary
    column named after the location string (e.g. 'Whitefield', 'HSR Layout').
    The scalar columns (total_sqft, bath, balcony, bhk) are excluded by
    filtering against a known fixed set.

    Returns
    -------
    List[str]
        Alphabetically sorted list of location names available for prediction.
        'other' is excluded — it is an internal fallback, not a selectable location.
    """
    SCALAR_COLS = {"total_sqft", "bath", "balcony", "bhk"}
    locations = [
        col
        for col in _feature_columns
        if col not in SCALAR_COLS and col != "other"
    ]
    return sorted(locations)