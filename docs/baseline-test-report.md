# Baseline Test Report

## Notebooks Analyzed
- `pandas_data_cleaning_exercise.ipynb` — executed successfully (all cells)

## Golden Dataset Scenarios Captured

| Scenario | File | Rules | Status |
|---|---|---|---|
| Happy path — valid records | `happy_path_valid_records.json` | RULE-001 to RULE-010 | captured |
| Negative input — all invalid | `negative_input_all_invalid.json` | RULE-003, RULE-004 | captured |
| Happy path — median imputation | `happy_path_median_imputation.json` | RULE-006, RULE-007 | captured |
| Negative input — comma decimal | `negative_input_comma_decimal.json` | RULE-005, RULE-006 | captured |

## Test Counts
- Unit tests: 27 (3 per rule x 9 rules)
- Integration tests: 6 (API endpoint tests)
- Golden dataset tests: 3 (behavioral non-regression)
- PII log tests: 2

## Coverage
- All rules with `status: verificada` have at least one happy-path and one negative-input test
- All endpoints have at least one positive and one negative test
