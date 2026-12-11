# Data dictionary

All field definitions below concern independently generated fixtures, not the supplied private datasets. Dates are calendar dates in strict YYYY-MM-DD form. Analysis period: 2023-01-01 to 2025-12-31 inclusive.

## Input contracts

| Domain | Field | Type | Meaning |
|---|---|---|---|
| Climate | date | ISO date | Observation date |
| Climate | region | controlled string | North Coast, Central Plains, Southern Ridge |
| Climate | celsius | finite number | Temperature in degrees Celsius |
| Attendance | appointment | ISO date | Appointment calendar day |
| Attendance | scheduled | ISO date | Scheduling day, no later than appointment |
| Attendance | clinic | controlled string | Clinic A, Clinic B, Clinic C |
| Attendance | attended | Boolean | True for attended, false for missed |
| Retail | date | ISO date | Fictional sale date |
| Retail | category | controlled string | Books, Home, Office |
| Retail | sales | nonnegative number | Raw unspecified sales units, at most two decimal places |

Scheduling may precede the analysis period; the appointment itself must be inside it. No identifiers, demographics, diagnoses, customer attributes or coordinates exist in the fixture.

## Output contract

| Field | Meaning |
|---|---|
| month | YYYY-MM aggregation key |
| value | Rounded domain metric, or null when no valid rows exist |
| n | Number of accepted observations in the month |
| attended | Accepted attended count, attendance domain only |
| mean_wait_days | Arithmetic mean of nonnegative calendar waiting times, attendance only |
| input | Total input row count for the domain |
| valid | Accepted row count |
| excluded | Rejected count; input minus valid |
| reasons | First-failure reason frequency map |

Temperature and attendance values are rounded to three decimal places. Sales totals are represented at two-decimal precision; JSON numbers may omit trailing zeros. Missing values are not imputed. See [methods](METHODS.md) and [quality rules](DATA_QUALITY.md).
