"""
config.py
---------
Centralised application configuration.
All tunable constants and path definitions live here.
No other module should hardcode paths or settings.
"""

import os

# ── Base directories ──────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")

# ── Model artifacts ───────────────────────────────────────────────────────────
MODEL_PATH   = os.path.join(MODELS_DIR, "trained_model.pkl")
COLUMNS_PATH = os.path.join(MODELS_DIR, "columns.pkl")

# ── API metadata ──────────────────────────────────────────────────────────────
APP_TITLE       = "House Price Prediction API"
APP_DESCRIPTION = (
    "Production-grade REST API for predicting Bangalore residential "
    "property prices using a trained Gradient Boosting model."
)
APP_VERSION = "1.0.0"

# ── CORS origins (extend for production) ─────────────────────────────────────
ALLOWED_ORIGINS = [
    "http://localhost:3000",   # React dev server
    "http://localhost:5173",   # Vite dev server
    "http://127.0.0.1:3000",
    "*",                       # Remove in production, add real domain
]

# ── Logging ───────────────────────────────────────────────────────────────────
LOG_LEVEL  = "INFO"
LOG_FORMAT = "[%(asctime)s] %(levelname)-8s %(name)s — %(message)s"
LOG_DATE   = "%Y-%m-%d %H:%M:%S"

# ── Fallback location label (must match training encoding) ────────────────────
LOCATION_OTHER_LABEL = "other"