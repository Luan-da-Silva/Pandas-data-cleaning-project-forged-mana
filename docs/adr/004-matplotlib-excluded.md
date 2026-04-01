# ADR-004: Matplotlib Excluded from Production Dependencies

## Status
Accepted

## Context
The source notebook imports `matplotlib.pyplot` for generating a sanity-check line plot (`results/quick_plot.png`). This is a visualization step that does not belong in the API layer.

## Decision
Exclude `matplotlib` from production dependencies. The API scope is data cleaning — accepting messy data and returning cleaned data. Visualization is a separate concern that can be handled by consuming applications.

## Consequences
- Reduced dependency footprint
- The `quick_plot.png` output artifact from the notebook is not reproduced by the API
- If visualization is needed, it can be added as an optional dependency or separate service
