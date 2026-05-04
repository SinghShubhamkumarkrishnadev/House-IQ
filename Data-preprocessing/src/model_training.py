"""
model_training.py
-----------------
Model definition, hyperparameter tuning (GridSearchCV), and training logic.

Models trained
--------------
* Linear Regression
* Decision Tree Regressor
* Random Forest Regressor  (with GridSearchCV)
* Gradient Boosting Regressor (with GridSearchCV)
"""

from typing import Dict, Tuple

import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.tree import DecisionTreeRegressor

from src.config import (
    GB_PARAM_GRID,
    GRIDSEARCH_CV,
    GRIDSEARCH_JOBS,
    GRIDSEARCH_SCORING,
    RANDOM_STATE,
    RF_PARAM_GRID,
    TARGET_COLUMN,
    TEST_SIZE,
)
from src.utils import get_logger

logger = get_logger(__name__)


# ── Data splitting ────────────────────────────────────────────────────────────

def split_features_target(
    df: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.Series]:
    """
    Separate feature matrix X from target vector y.

    Parameters
    ----------
    df : pd.DataFrame
        Fully encoded dataframe.

    Returns
    -------
    X : pd.DataFrame
    y : pd.Series
    """
    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]
    return X, y


def split_train_test(
    X: pd.DataFrame, y: pd.Series
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.Series, pd.Series]:
    """
    Stratify-free train/test split.

    Parameters
    ----------
    X : pd.DataFrame
    y : pd.Series

    Returns
    -------
    X_train, X_test, y_train, y_test
    """
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )
    logger.info(
        "Train size: %d | Test size: %d", len(X_train), len(X_test)
    )
    return X_train, X_test, y_train, y_test


# ── Tuning helpers ────────────────────────────────────────────────────────────

def _tune_with_gridsearch(
    estimator,
    param_grid: dict,
    X_train: pd.DataFrame,
    y_train: pd.Series,
    label: str,
) :
    """
    Run GridSearchCV and return the best estimator.

    Parameters
    ----------
    estimator : sklearn estimator
    param_grid : dict
    X_train : pd.DataFrame
    y_train : pd.Series
    label : str
        Human-readable model name for logging.

    Returns
    -------
    Best fitted estimator.
    """
    logger.info("Running GridSearchCV for %s ...", label)
    gs = GridSearchCV(
        estimator,
        param_grid,
        cv=GRIDSEARCH_CV,
        scoring=GRIDSEARCH_SCORING,
        n_jobs=GRIDSEARCH_JOBS,
        verbose=0,
    )
    gs.fit(X_train, y_train)
    logger.info("%s best params: %s  |  CV R²=%.4f", label, gs.best_params_, gs.best_score_)
    return gs.best_estimator_


# ── Model builders ────────────────────────────────────────────────────────────

def _build_linear_regression() -> LinearRegression:
    return LinearRegression()


def _build_decision_tree() -> DecisionTreeRegressor:
    return DecisionTreeRegressor(random_state=RANDOM_STATE)


def _build_random_forest(
    X_train: pd.DataFrame, y_train: pd.Series
) -> RandomForestRegressor:
    base = RandomForestRegressor(random_state=RANDOM_STATE)
    return _tune_with_gridsearch(base, RF_PARAM_GRID, X_train, y_train, "RandomForest")


def _build_gradient_boosting(
    X_train: pd.DataFrame, y_train: pd.Series
) -> GradientBoostingRegressor:
    base = GradientBoostingRegressor(random_state=RANDOM_STATE)
    return _tune_with_gridsearch(base, GB_PARAM_GRID, X_train, y_train, "GradientBoosting")


# ── Public API ────────────────────────────────────────────────────────────────

def train_all_models(
    X_train: pd.DataFrame, y_train: pd.Series
) -> Dict[str, object]:
    """
    Instantiate, tune (where applicable), and fit all models.

    Parameters
    ----------
    X_train : pd.DataFrame
    y_train : pd.Series

    Returns
    -------
    Dict[str, fitted estimator]
        Keys are human-readable model names.
    """
    trained = {}

    logger.info("Training LinearRegression ...")
    lr = _build_linear_regression()
    lr.fit(X_train, y_train)
    trained["LinearRegression"] = lr

    logger.info("Training DecisionTree ...")
    dt = _build_decision_tree()
    dt.fit(X_train, y_train)
    trained["DecisionTree"] = dt

    rf = _build_random_forest(X_train, y_train)
    rf.fit(X_train, y_train)
    trained["RandomForest"] = rf

    gb = _build_gradient_boosting(X_train, y_train)
    gb.fit(X_train, y_train)
    trained["GradientBoosting"] = gb

    logger.info("All models trained successfully.")
    return trained