"""
utils.py
--------
Shared utility functions: logging setup, directory creation, and I/O helpers.
"""

import logging
import os
from typing import Any

import joblib


def get_logger(name: str = __name__) -> logging.Logger:
    """
    Return a module-level logger with a consistent format.

    Parameters
    ----------
    name : str
        Logger name (typically __name__ of the calling module).

    Returns
    -------
    logging.Logger
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.FileHandler(filename='LOG.log')
        fmt = logging.Formatter(
            "[%(asctime)s] %(levelname)-8s %(name)s — %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(fmt)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger


def ensure_directories(*dirs: str) -> None:
    """
    Create directories if they do not already exist.

    Parameters
    ----------
    *dirs : str
        One or more directory paths to create.
    """
    for d in dirs:
        os.makedirs(d, exist_ok=True)


def save_columns(columns: list, path: str) -> None:
    """
    Persist the ordered list of training feature column names to disk.

    This file is required by the FastAPI backend so it can reconstruct
    a zero-filled DataFrame with exactly the same columns used during training.

    Parameters
    ----------
    columns : list of str
        Feature column names in training order (TARGET column excluded).
    path : str
        Destination file path (e.g. 'models/columns.pkl').
    """
    ensure_directories(os.path.dirname(path))
    joblib.dump(columns, path)
    logger = get_logger(__name__)
    logger.info("Feature columns (%d) saved → %s", len(columns), path)


def save_model(model: Any, path: str) -> None:
    """
    Persist a trained model to disk using joblib.

    Parameters
    ----------
    model : Any
        Fitted scikit-learn estimator (or pipeline).
    path : str
        Destination file path (e.g. 'models/trained_model.pkl').
    """
    ensure_directories(os.path.dirname(path))
    joblib.dump(model, path)
    logger = get_logger(__name__)
    logger.info("Model saved → %s", path)


def load_model(path: str) -> Any:
    """
    Load a persisted model from disk.

    Parameters
    ----------
    path : str
        Path to the .pkl file.

    Returns
    -------
    Any
        The deserialized estimator.
    """
    logger = get_logger(__name__)
    logger.info("Loading model ← %s", path)
    return joblib.load(path)