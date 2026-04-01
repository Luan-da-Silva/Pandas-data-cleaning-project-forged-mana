"""Response models — Pydantic schemas for API output."""

__all__ = ["CleanedRecord", "CleaningResponse"]


from pydantic import BaseModel, Field


class CleanedRecord(BaseModel):
    """A single cleaned rainfall record.

    Attributes:
        date: Parsed and validated date string (ISO format).
        region: Title-cased region name.
        rainfall_mm: Cleaned numeric rainfall value.
    """

    date: str = Field(..., description="Parsed date in ISO format")
    region: str = Field(..., description="Normalized region name")
    rainfall_mm: float = Field(..., description="Cleaned rainfall in mm")


class CleaningResponse(BaseModel):
    """Response body from the cleaning endpoint.

    Attributes:
        records: List of cleaned rainfall records.
        input_count: Number of records received.
        output_count: Number of records after cleaning.
    """

    records: list[CleanedRecord] = Field(
        ...,
        description="Cleaned rainfall records",
    )
    input_count: int = Field(..., description="Number of input records")
    output_count: int = Field(..., description="Number of output records")
