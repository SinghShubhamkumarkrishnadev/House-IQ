"""
predictor.py
------------
Core prediction logic: feature vector construction and model inference.

This module is the single source of truth for how a raw user request is
transformed into a model-compatible numpy array.  The transformation
MUST exactly mirror the preprocessing applied during training:

Training pipeline recap
-----------------------
1.  Feature columns  = [total_sqft, bath, balcony, bhk, <location dummies>]
2.  Location was one-hot encoded via pd.get_dummies(drop_first=True)
3.  Rare locations (≤10 occurrences) were collapsed to 'other'

Transformation applied here
---------------------------
1.  Create a zero-filled DataFrame with exactly the columns from columns.pkl
2.  Set scalar features: total_sqft, bath, balcony, bhk
3.  Set location flag:
      - If the column "{location}" exists → set it to 1
      - Else → set "other" to 1 (if that column exists)
      - If neither exists → all location dummies remain 0 (graceful fallback)
"""

from typing import Tuple

import numpy as np
import pandas as pd

from app.config import LOCATION_OTHER_LABEL
from app.model_loader import get_feature_columns, get_model
from app.schemas import HouseFeatures
from app.utils import get_logger

logger = get_logger(__name__)


def _build_feature_vector(features: HouseFeatures) -> Tuple[pd.DataFrame, bool]:
    """
    Convert a HouseFeatures request into a model-ready DataFrame.

    Parameters
    ----------
    features : HouseFeatures
        Validated Pydantic input from the API layer.

    Returns
    -------
    df : pd.DataFrame
        Single-row DataFrame aligned to training columns.
    location_matched : bool
        True if the requested location column existed in training data.
    """
    columns = get_feature_columns()

    # Step 1: Zero-filled frame with all training columns
    df = pd.DataFrame(np.zeros((1, len(columns))), columns=columns)

    # Step 2: Scalar features (these column names are guaranteed to exist)
    scalar_map = {
        "total_sqft": features.total_sqft,
        "bath":       features.bath,
        "balcony":    features.balcony,
        "bhk":        features.bhk,
    }
    for col, val in scalar_map.items():
        if col in df.columns:
            df[col] = val
        else:
            logger.warning("Expected scalar column '%s' not found in feature set.", col)

    # Step 3: Location one-hot flag
    location_matched = False
    loc_col = features.location  # column name == raw location string (after OHE)

    if loc_col in df.columns:
        df[loc_col] = 1
        location_matched = True
        logger.debug("Location '%s' matched a training column.", loc_col)
    else:
        # Fall back to the 'other' bucket
        if LOCATION_OTHER_LABEL in df.columns:
            df[LOCATION_OTHER_LABEL] = 1
            logger.info(
                "Location '%s' not in training data → mapped to '%s'.",
                features.location,
                LOCATION_OTHER_LABEL,
            )
        else:
            logger.warning(
                "Location '%s' not found and '%s' column absent; "
                "all location dummies will be 0.",
                features.location,
                LOCATION_OTHER_LABEL,
            )

    return df, location_matched


def predict_price(features: HouseFeatures) -> Tuple[float, bool]:
    """
    End-to-end prediction: transform input → run inference → return price.

    Parameters
    ----------
    features : HouseFeatures
        Validated Pydantic model from the /predict endpoint.

    Returns
    -------
    predicted_price : float
        Estimated price in Lakhs (Indian Rupees × 10⁻⁵), rounded to 2 dp.
    location_matched : bool
        Whether the location was found in training feature columns.

    Raises
    ------
    ValueError
        If the model returns a non-positive or clearly invalid prediction.
    """
    logger.info(
        "Prediction request — location='%s' sqft=%.1f bhk=%d bath=%.1f balcony=%.1f",
        features.location,
        features.total_sqft,
        features.bhk,
        features.bath,
        features.balcony,
    )

    df, location_matched = _build_feature_vector(features)
    model = get_model()

    raw_prediction: np.ndarray = model.predict(df)
    price = float(round(raw_prediction[0], 2))

    if price <= 0:
        logger.error("Model returned non-positive price: %.4f", price)
        raise ValueError(
            f"Model returned an invalid prediction ({price}). "
            "Check input values and model health."
        )

    logger.info(
        "Prediction complete — price=%.2f Lakhs (location_matched=%s)",
        price,
        location_matched,
    )
    return price, location_matched