"""
main.py
-------
FastAPI application factory and route registration.

Responsibilities
----------------
* Create the FastAPI app with metadata and CORS middleware.
* Register all routes (health check + prediction).
* Delegate ALL business logic to predictor.py and model_loader.py.
* Provide a clean lifespan hook for startup/shutdown logging.

Running the server
------------------
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import (
    ALLOWED_ORIGINS,
    APP_DESCRIPTION,
    APP_TITLE,
    APP_VERSION,
)
from app.model_loader import get_locations, is_model_loaded
from app.predictor import predict_price
from app.schemas import HealthResponse, HouseFeatures, LocationsResponse, PredictionResponse
from app.utils import get_logger

logger = get_logger(__name__)


# ── Lifespan ──────────────────────────────────────────────────────────────────

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator:
    """Log startup and shutdown events."""
    logger.info("=" * 55)
    logger.info("  %s  v%s", APP_TITLE, APP_VERSION)
    logger.info("  Model loaded: %s", is_model_loaded())
    logger.info("=" * 55)
    yield
    logger.info("Server shutting down. Goodbye.")


# ── App factory ───────────────────────────────────────────────────────────────

app = FastAPI(
    title=APP_TITLE,
    description=APP_DESCRIPTION,
    version=APP_VERSION,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS ──────────────────────────────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ── Global exception handler ──────────────────────────────────────────────────

@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    logger.exception("Unhandled exception on %s %s", request.method, request.url)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"detail": "An internal server error occurred. Please try again later."},
    )


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get(
    "/",
    response_model=HealthResponse,
    summary="Health check",
    tags=["Health"],
)
async def root() -> HealthResponse:
    """
    Health-check endpoint.

    Returns server status and whether the ML model is loaded.
    Useful for load-balancer readiness probes.
    """
    return HealthResponse(
        status="ok",
        message="House Price Prediction API is running.",
        version=APP_VERSION,
        model_loaded=is_model_loaded(),
    )


@app.get(
    "/locations",
    response_model=LocationsResponse,
    summary="Get all available locations",
    tags=["Locations"],
)
async def locations() -> LocationsResponse:
    """
    Return the full list of locations the model was trained on.

    Use this to populate a dropdown / autocomplete in your frontend.
    Any location not in this list will be treated as **'other'** during
    prediction (still works, but `location_matched` will be `false`).
    """
    locs = get_locations()
    logger.info("Locations requested — returning %d locations", len(locs))
    return LocationsResponse(locations=locs, count=len(locs))


@app.post(
    "/predict",
    response_model=PredictionResponse,
    summary="Predict house price",
    tags=["Prediction"],
    status_code=status.HTTP_200_OK,
)
async def predict(features: HouseFeatures) -> PredictionResponse:
    """
    Predict the price of a residential property in Bangalore.

    Accepts house details and returns an estimated price in Lakhs (₹).

    ### Input
    | Field        | Type  | Constraints              |
    |---|---|---|
    | location     | str   | Non-empty string         |
    | total_sqft   | float | > 0                      |
    | bhk          | int   | 1 – 20                   |
    | bath         | float | 1 – 20                   |
    | balcony      | float | 0 – 10                   |

    ### Response
    - **predicted_price**: Estimated price in Lakhs (Indian Rupees).
    - **location_matched**: Whether the location was seen during training.

    ### Error codes
    - `400` — invalid or illogical input values.
    - `422` — missing or structurally incorrect fields.
    - `503` — model not available.
    """
    if not is_model_loaded():
        logger.error("Prediction requested but model is not loaded.")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="ML model is not available. Please contact the administrator.",
        )

    try:
        price, location_matched = predict_price(features)
    except ValueError as exc:
        logger.warning("Prediction failed with ValueError: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except Exception as exc:
        logger.exception("Unexpected error during prediction: %s", exc)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Prediction failed due to an internal error.",
        ) from exc

    return PredictionResponse(
        predicted_price=price,
        location_matched=location_matched,
    )