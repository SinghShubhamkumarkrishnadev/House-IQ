"""
feature_engineering.py
-----------------------
Feature creation, outlier removal, location normalisation,
and one-hot encoding for the Bangalore housing dataset.
"""

import numpy as np
import pandas as pd

from src.config import MIN_SQFT_PER_BHK, RARE_LOCATION_THRESHOLD, TARGET_COLUMN
from src.utils import get_logger

logger = get_logger(__name__)


# ── Helpers ───────────────────────────────────────────────────────────────────

def add_price_per_sqft(df: pd.DataFrame) -> pd.DataFrame:
    """
    Derive 'price_per_sqft' = price (lakhs) * 100_000 / total_sqft.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    df = df.copy()
    df["price_per_sqft"] = df[TARGET_COLUMN] * 1e5 / df["total_sqft"]
    logger.info("Added price_per_sqft column.")
    return df


def remove_sqft_per_bhk_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop listings where total_sqft / bhk < MIN_SQFT_PER_BHK.

    A studio of 100 sq-ft per bedroom is physically implausible.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    before = len(df)
    mask = (df["total_sqft"] / df["bhk"]) >= MIN_SQFT_PER_BHK
    df = df[mask]
    logger.info(
        "Removed %d rows with total_sqft/bhk < %d",
        before - len(df), MIN_SQFT_PER_BHK,
    )
    return df


def remove_price_per_sqft_outliers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove extreme price_per_sqft outliers per location.

    For each location retain only rows within mean ± 1 std of price_per_sqft.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    before = len(df)
    results = []

    for loc, grp in df.groupby("location"):
        mean = grp["price_per_sqft"].mean()
        std  = grp["price_per_sqft"].std()
        filtered = grp[
            (grp["price_per_sqft"] >= mean - std)
            & (grp["price_per_sqft"] <= mean + std)
        ]
        results.append(filtered)

    df = pd.concat(results, ignore_index=True)
    logger.info(
        "Removed %d price_per_sqft outliers across locations",
        before - len(df),
    )
    return df


def remove_bhk_price_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove rows where a higher-BHK flat is cheaper than a lower-BHK flat
    in the same location (comparing mean price per sqft).

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    before = len(df)
    results = []

    for loc, grp in df.groupby("location"):
        bhk_stats = grp.groupby("bhk")["price_per_sqft"].mean()
        keep = grp[grp.apply(
            lambda row: all(
                row["price_per_sqft"] > bhk_stats.get(b, 0)
                for b in range(1, row["bhk"])
            ),
            axis=1,
        )]
        results.append(keep)

    df = pd.concat(results, ignore_index=True)
    logger.info("Removed %d BHK-price anomaly rows", before - len(df))
    return df


def clean_location(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalise location strings and collapse rare locations.

    Steps
    -----
    1. Strip leading/trailing whitespace.
    2. Replace locations with ≤ RARE_LOCATION_THRESHOLD occurrences → 'other'.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    df = df.copy()
    df["location"] = df["location"].str.strip()

    counts = df["location"].value_counts()
    rare   = counts[counts <= RARE_LOCATION_THRESHOLD].index
    df["location"] = df["location"].where(~df["location"].isin(rare), other="other")

    logger.info(
        "Location cleaned: %d unique kept, %d collapsed to 'other'",
        df["location"].nunique() - 1,
        len(rare),
    )
    return df


def encode_location(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply one-hot encoding to the 'location' column.

    Drops the first dummy column to avoid multicollinearity.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    dummies = pd.get_dummies(df["location"], drop_first=True)
    df = pd.concat([df.drop(columns=["location"]), dummies], axis=1)
    logger.info("One-hot encoded location → %d new columns", dummies.shape[1])
    return df


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Full feature engineering pipeline.

    Order
    -----
    1. Clean location labels
    2. Add price_per_sqft
    3. Remove sqft-per-BHK outliers
    4. Remove price_per_sqft outliers per location
    5. Remove BHK price anomalies
    6. Drop helper column price_per_sqft
    7. One-hot encode location

    Parameters
    ----------
    df : pd.DataFrame
        Clean dataframe from preprocessing stage.

    Returns
    -------
    pd.DataFrame
        Model-ready dataframe (all numeric, encoded).
    """
    df = clean_location(df)
    df = add_price_per_sqft(df)
    df = remove_sqft_per_bhk_outliers(df)
    df = remove_price_per_sqft_outliers(df)
    df = remove_bhk_price_anomalies(df)
    df = df.drop(columns=["price_per_sqft"])
    df = encode_location(df)

    # Ensure numeric dtypes; drop any residual NaNs from encoding edge cases
    df = df.dropna()
    # Convert bool columns produced by get_dummies
    bool_cols = df.select_dtypes(include="bool").columns
    df[bool_cols] = df[bool_cols].astype(int)

    logger.info("Feature engineering complete. Shape: %s", df.shape)
    return df