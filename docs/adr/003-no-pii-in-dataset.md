# ADR-003: No PII Treatment Required

## Status
Accepted

## Context
LGPD compliance requires explicit treatment of PII fields. The Skill 1 analysis identified zero PII fields in the dataset — all data is synthetic meteorological (dates, rainfall measurements, geographic region labels, operational notes).

## Decision
No PII masking or anonymization logic is implemented, as there is no PII to mask. PII log tests are included as infrastructure verification, checking that no PII patterns (CPF, email, phone) appear in log output.

## Consequences
- No LGPD halt condition is triggered
- PII infrastructure tests serve as guardrails for future additions of PII-containing datasets
- If PII fields are added in the future, explicit masking must be implemented before the data flows through the pipeline
