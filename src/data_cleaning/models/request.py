"""Request models — Pydantic schemas for API input validation."""

__all__ = ["CleaningRequest", "RainfallRecord"]

from typing import Optional

from pydantic import BaseModel, Field


class RainfallRecord(BaseModel):
    """A single raw rainfall data record.

    Attributes:
        Date: Date string in any format (will be parsed by the pipeline).
        Rainfall_mm: Rainfall measurement as string (may contain commas,
            spaces, or invalid values).
        Region: Geographic region name (case-insensitive).
        Note: Optional note field (will be discarded during cleaning).
    """

    Date: str = Field(..., description="Date string in any supported format")
    Rainfall_mm: str = Field(
        ...,
        alias="Rainfall(mm)",
        description="Rainfall measurement string",
    )
    Region: str = Field(..., description="Geographic region name")
    Note: Optional[str] = Field(default=None, description="Optional note")

    model_config = {"populate_by_name": True}


class CleaningRequest(BaseModel):
    """Request body for the cleaning endpoint.

    Attributes:
        records: List of raw rainfall records to clean.
    """

    records: list[RainfallRecord] = Field(
        ...,
        min_length=1,
        description="Non-empty list of raw rainfall records",
    )
