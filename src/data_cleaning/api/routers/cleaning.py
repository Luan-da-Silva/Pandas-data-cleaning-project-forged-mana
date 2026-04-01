"""Cleaning endpoints — data cleaning API routes."""

__all__ = ["cleaning_router"]

import pandas as pd
import structlog
from fastapi import APIRouter, Depends

from data_cleaning.api.dependencies import get_cleaning_pipeline
from data_cleaning.core.pipeline import CleaningPipeline
from data_cleaning.models.request import CleaningRequest
from data_cleaning.models.response import CleanedRecord, CleaningResponse

cleaning_router = APIRouter(tags=["cleaning"])

logger: structlog.stdlib.BoundLogger = structlog.get_logger(__name__)


@cleaning_router.post(
    "/clean",
    response_model=CleaningResponse,
    summary="Clean rainfall data",
)
def clean_data(
    payload: CleaningRequest,
    pipeline: CleaningPipeline = Depends(get_cleaning_pipeline),
) -> CleaningResponse:
    """Apply the full cleaning pipeline to the submitted rainfall records.

    Args:
        payload: The cleaning request containing raw data records.
        pipeline: The injected cleaning pipeline instance.

    Returns:
        CleaningResponse: The cleaned records and metadata.
    """
    logger.info("clean_request_received", record_count=len(payload.records))

    rows = [record.model_dump(by_alias=True) for record in payload.records]
    df = pd.DataFrame(rows)

    result_df = pipeline.run(data=df)

    records_out = [
        CleanedRecord(
            date=str(row["Date"]),
            region=str(row["Region"]),
            rainfall_mm=float(row["Rainfall(mm)"]),
        )
        for _, row in result_df.iterrows()
    ]

    logger.info(
        "clean_request_completed",
        input_count=len(payload.records),
        output_count=len(records_out),
    )

    return CleaningResponse(
        records=records_out,
        input_count=len(payload.records),
        output_count=len(records_out),
    )
