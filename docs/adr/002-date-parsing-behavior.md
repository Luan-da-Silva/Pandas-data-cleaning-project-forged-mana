# ADR-002: Preserve Notebook Date Parsing Behavior

## Status
Accepted

## Context
The notebook uses `pd.to_datetime(df["Date"], errors="coerce")` with default settings. This causes some non-ISO date formats (e.g., `01/02/2024` as DD/MM/YYYY, `2024/01/03`) to be coerced to NaT and dropped. The README shows 4 rows in the "cleaned" output, but the actual committed output has only 2 rows — indicating the README was not updated after the pipeline was run.

## Decision
Preserve the exact notebook behavior: use `pd.to_datetime(..., errors="coerce")` with default settings. Do not add `dayfirst=True` or explicit format strings, even though this causes silent data loss for valid non-ISO dates. The notebook is the single source of truth.

## Consequences
- Behavioral fidelity with the notebook is maintained
- Some valid dates in non-ISO formats will be dropped
- The golden dataset reflects the actual notebook output (2 rows), not the README description (4 rows)
