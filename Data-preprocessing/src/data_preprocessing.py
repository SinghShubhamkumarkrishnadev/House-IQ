"""
data_preprocessing.py
---------------------
Raw data ingestion and cleaning pipeline for the Bangalore Housing dataset.

Steps
-----
1. Load CSV
2. Drop irrelevant columns
3. Handle missing values
4. Parse 'size' → integer 'bhk'
5. Clean 'total_sqft' (ranges, non-numeric) → float
"""

import re
from typing import Tuple

import numpy as np
import pandas as pd

from src.config import COLUMNS_TO_DROP, TARGET_COLUMN
from src.utils import get_logger

logger = get_logger(__name__)


# ── Public API ────────────────────────────────────────────────────────────────

def load_data(path: str) -> pd.DataFrame:
    """
    Load raw CSV data from disk.

    Parameters
    ----------
    path : str
        Absolute or relative path to the CSV file.

    Returns
    -------
    pd.DataFrame
        Raw dataframe exactly as stored on disk.
    """
    logger.info("Loading raw data from: %s", path)
    df = pd.read_csv(path)
    logger.info("Raw shape: %s", df.shape)
    return df


def drop_irrelevant_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drop columns that carry no predictive value for price estimation.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
        DataFrame without the dropped columns.
    """
    cols = [c for c in COLUMNS_TO_DROP if c in df.columns]
    logger.info("Dropping columns: %s", cols)
    return df.drop(columns=cols)


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove or impute missing values.

    Strategy
    --------
    - Drop rows where 'location', 'size', or 'bath' is null.
    - Fill missing 'balcony' values with the column median.

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    before = len(df)
    df = df.dropna(subset=["location", "size", "bath"])
    logger.info("Dropped %d rows with nulls in location/size/bath", before - len(df))

    if "balcony" in df.columns:
        median_bal = df["balcony"].median()
        df["balcony"] = df["balcony"].fillna(median_bal)
        logger.info("Filled balcony NaNs with median=%.1f", median_bal)

    return df


def parse_bhk(df: pd.DataFrame) -> pd.DataFrame:
    """
    Extract bedroom count (BHK) from the 'size' column.

    Examples: '2 BHK' → 2, '4 Bedroom' → 4

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
        With new integer column 'bhk' and original 'size' dropped.
    """
    def _extract(val: str) -> float:
        try:
            return float(str(val).split()[0])
        except (ValueError, IndexError):
            return np.nan

    df = df.copy()
    df["bhk"] = df["size"].apply(_extract)
    before = len(df)
    df = df.dropna(subset=["bhk"])
    df["bhk"] = df["bhk"].astype(int)
    df = df.drop(columns=["size"])
    logger.info(
        "Parsed BHK (dropped %d unparseable rows); range %d–%d",
        before - len(df), df["bhk"].min(), df["bhk"].max(),
    )
    return df


def clean_total_sqft(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalise 'total_sqft' to a single float value.

    Handles
    -------
    - Range strings like '1200-1500' → 1350.0 (midpoint)
    - Plain numeric strings → float
    - Non-convertible values → dropped

    Parameters
    ----------
    df : pd.DataFrame

    Returns
    -------
    pd.DataFrame
    """
    def _convert(val) -> float:
        val = str(val).strip()
        # Range: "1200 - 1500"
        if re.match(r"^\d+\.?\d*\s*-\s*\d+\.?\d*$", val):
            parts = [float(x) for x in val.split("-")]
            return sum(parts) / len(parts)
        try:
            return float(val)
        except ValueError:
            return np.nan

    df = df.copy()
    df["total_sqft"] = df["total_sqft"].apply(_convert)
    before = len(df)
    df = df.dropna(subset=["total_sqft"])
    df = df[df["total_sqft"] > 0]
    logger.info(
        "Cleaned total_sqft (dropped %d invalid rows)", before - len(df)
    )
    return df


def preprocess(raw_df: pd.DataFrame) -> pd.DataFrame:
    """
    Full preprocessing pipeline: drop columns → handle nulls → parse BHK → clean sqft.

    Parameters
    ----------
    raw_df : pd.DataFrame
        Raw dataframe loaded from CSV.

    Returns
    -------
    pd.DataFrame
        Clean dataframe ready for feature engineering.
    """
    df = drop_irrelevant_columns(raw_df)
    df = handle_missing_values(df)
    df = parse_bhk(df)
    df = clean_total_sqft(df)
    logger.info("Preprocessing complete. Final shape: %s", df.shape)
    return df