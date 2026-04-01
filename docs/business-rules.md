# Business Rules Catalog

Extracted from: `notebooks/pandas_data_cleaning_exercise.ipynb`

---

## Rules

### RULE-001 — Strip Whitespace
- **Description**: Remove leading and trailing whitespace from all string (object-dtype) columns.
- **Input fields**: All columns with object dtype.
- **Transformation**: `.astype(str).str.strip()` applied to each object column.
- **Output**: String values with no leading/trailing whitespace.
- **Status**: verificada
- **contains_pii**: false

### RULE-002 — Normalize Region Casing
- **Description**: Convert Region column values to title case for consistent casing.
- **Input fields**: `Region`
- **Transformation**: `.str.title()` — e.g., `"south"` → `"South"`, `"EAST"` → `"East"`.
- **Output**: Region values in title case.
- **Status**: verificada
- **contains_pii**: false

### RULE-003 — Parse Dates
- **Description**: Parse the `Date` column into datetime objects, coercing unparseable values to NaT.
- **Input fields**: `Date`
- **Transformation**: `pd.to_datetime(df["Date"], errors="coerce")` → new column `Date_parsed`.
- **Output**: `Date_parsed` column with datetime or NaT values.
- **Status**: verificada
- **contains_pii**: false

### RULE-004 — Drop Invalid Dates
- **Description**: Remove rows where `Date_parsed` is NaT (date could not be parsed).
- **Input fields**: `Date_parsed`
- **Transformation**: Boolean filter on `.notna()`.
- **Output**: DataFrame with only rows having valid parsed dates.
- **Status**: verificada
- **contains_pii**: false

### RULE-005 — Normalize Numeric (Comma Decimal)
- **Description**: Replace comma decimal separators with periods in the `Rainfall(mm)` column.
- **Input fields**: `Rainfall(mm)`
- **Transformation**: `.str.replace(",", ".")` followed by `.str.strip()`.
- **Output**: Rainfall strings with standardized decimal notation.
- **Status**: verificada
- **contains_pii**: false

### RULE-006 — Convert Rainfall to Float
- **Description**: Convert normalized rainfall strings to numeric float values, coercing failures to NaN.
- **Input fields**: `Rainfall(mm)` (after RULE-005)
- **Transformation**: `pd.to_numeric(..., errors="coerce")` → new column `Rainfall_norm`.
- **Output**: Numeric float or NaN values.
- **Status**: verificada
- **contains_pii**: false

### RULE-007 — Impute Missing Rainfall with Median
- **Description**: Fill NaN values in `Rainfall_norm` with the column median.
- **Input fields**: `Rainfall_norm`
- **Transformation**: `.fillna(median_value)` where median is computed from non-null values.
- **Output**: No NaN values in rainfall column.
- **Status**: verificada
- **contains_pii**: false

### RULE-008 — Deduplicate by Composite Key
- **Description**: Remove duplicate rows based on the composite key `(Date_parsed, Region)`.
- **Input fields**: `Date_parsed`, `Region`
- **Transformation**: `.drop_duplicates(subset=["Date_parsed", "Region"])` — first occurrence wins.
- **Output**: Unique rows by composite key.
- **Status**: verificada
- **contains_pii**: false

### RULE-009 — Select and Rename Columns
- **Description**: Keep only `Date_parsed`, `Region`, and `Rainfall_norm`; rename to `Date`, `Region`, `Rainfall(mm)`.
- **Input fields**: All columns.
- **Transformation**: Column selection and rename.
- **Output**: Three-column DataFrame: `Date`, `Region`, `Rainfall(mm)`.
- **Status**: verificada
- **contains_pii**: false

### RULE-010 — Sort Output
- **Description**: Sort by `Date` then `Region` ascending, and reset index.
- **Input fields**: `Date`, `Region`
- **Transformation**: `.sort_values(["Date", "Region"]).reset_index(drop=True)`.
- **Output**: Sorted DataFrame with clean sequential index.
- **Status**: verificada
- **contains_pii**: false

---

## Riscos LGPD

**Nenhum campo PII identificado.** O dataset contém exclusivamente dados meteorológicos sintéticos:
- `Date`: datas calendário (não datas de nascimento)
- `Rainfall(mm)`: medições ambientais
- `Region`: rótulos geográficos genéricos (North, South, East, West)
- `Note`: metadados operacionais ("ok", "error", "missing")

Nenhum dado pessoal (CPF, e-mail, nome, telefone, endereço) está presente no dataset ou nos notebooks.
