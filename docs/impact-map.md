# Impact Map

## Entry Points

### POST /api/v1/clean
- **Method**: POST
- **Payload**: JSON body with `records` array of `RainfallRecord` objects
- **Rules**: RULE-001 through RULE-010 (full pipeline)
- **Input schema**:
  - `Date`: string (any date format)
  - `Rainfall(mm)`: string (may contain commas, spaces, non-numeric)
  - `Region`: string (case-insensitive)
  - `Note`: string (optional, discarded during cleaning)
- **Output schema**:
  - `date`: string (ISO format)
  - `region`: string (title-cased)
  - `rainfall_mm`: float

---

## Data Contracts

### Input: CleaningRequest
| Field | Type | Required | Description |
|---|---|---|---|
| records | List[RainfallRecord] | Yes | Non-empty list of raw records |

### RainfallRecord
| Field | Type | Required | Description |
|---|---|---|---|
| Date | str | Yes | Date string in any format |
| Rainfall(mm) | str | Yes | Rainfall measurement string |
| Region | str | Yes | Geographic region name |
| Note | str | No | Optional note (discarded) |

### Output: CleaningResponse
| Field | Type | Description |
|---|---|---|
| records | List[CleanedRecord] | Cleaned output records |
| input_count | int | Number of input records |
| output_count | int | Number of output records |

---

## Dependencies

| Library | Version | py39_compatible |
|---|---|---|
| pandas | 2.2.3 | true |
| numpy | 2.0.2 | true |
| fastapi | 0.115.12 | true |
| uvicorn | 0.34.2 | true |
| pydantic | 2.11.1 | true |
| pydantic-settings | 2.9.1 | true |
| structlog | 25.1.0 | true |

Note: `matplotlib` from the original notebook is NOT included — visualization is not part of the API scope.

---

## PII Fields

**None identified.** The dataset is entirely synthetic meteorological data with no personal information.

---

## Risk Areas

### Low Severity
- **Date format ambiguity**: `pd.to_datetime` with default settings may drop valid non-ISO dates (e.g., `01/02/2024` as DD/MM/YYYY). This matches the notebook behavior and is preserved as-is.
- **Median imputation timing**: Median is computed after date filtering, not on all raw data. This matches notebook behavior.

### Medium Severity
- **Silent data loss**: Rows with unparseable dates are silently dropped. The API returns `input_count` and `output_count` to make this visible.
