"""
schemas.py
----------
Pydantic models for request validation and response serialisation.

All validation rules are declared here so that FastAPI can enforce
them automatically and return structured 422 errors on bad input.
"""

from pydantic import BaseModel, Field, field_validator


class HouseFeatures(BaseModel):
    """
    Input schema for the /predict endpoint.

    All fields are required and validated for sensible numeric ranges.
    """

    location: str = Field(
        ...,
        description="Neighbourhood / locality in Bangalore.",
        examples=["Whitefield", "Koramangala", "HSR Layout"],
    )
    total_sqft: float = Field(
        ...,
        gt=0,
        description="Total carpet / built-up area in square feet.",
        examples=[1200.0],
    )
    bhk: int = Field(
        ...,
        ge=1,
        le=20,
        description="Number of bedrooms (BHK).",
        examples=[2],
    )
    bath: float = Field(
        ...,
        ge=1,
        le=20,
        description="Number of bathrooms.",
        examples=[2.0],
    )
    balcony: float = Field(
        ...,
        ge=0,
        le=10,
        description="Number of balconies.",
        examples=[1.0],
    )

    @field_validator("location")
    @classmethod
    def location_not_empty(cls, v: str) -> str:
        """Reject blank or whitespace-only location strings."""
        stripped = v.strip()
        if not stripped:
            raise ValueError("location must not be empty.")
        return stripped

    model_config = {
        "json_schema_extra": {
            "example": {
                "location": "Whitefield",
                "total_sqft": 1200.0,
                "bhk": 2,
                "bath": 2.0,
                "balcony": 1.0,
            }
        }
    }


class PredictionResponse(BaseModel):
    """
    Successful prediction response.
    """

    predicted_price: float = Field(
        ...,
        description="Estimated property price in Indian Rupees (Lakhs).",
        examples=[75.23],
    )
    location_matched: bool = Field(
        ...,
        description=(
            "True if the supplied location was found in training data. "
            "False means it was treated as 'other'."
        ),
    )

    model_config = {
        "json_schema_extra": {
            "example": {
                "predicted_price": 75.23,
                "location_matched": True,
            }
        }
    }


class HealthResponse(BaseModel):
    """Response for the root health-check endpoint."""

    status: str
    message: str
    version: str
    model_loaded: bool


class LocationsResponse(BaseModel):
    """Response for the GET /locations endpoint."""

    locations: list[str] = Field(
        ...,
        description="Sorted list of all known locations from training data.",
        examples=[["Bellandur", "HSR Layout", "Whitefield"]],
    )
    count: int = Field(
        ...,
        description="Total number of available locations.",
    )