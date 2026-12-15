# Analytics methods

All displayed values come exclusively from deterministic fictional fixtures (seed 7312026). They are not estimates of the original datasets or of real populations. The analysis period is January 2023 through December 2025; all groups and distributions are invented independently. No real data is read by the generator.

## Climate

Group valid observations by fictional region and calendar month. The monthly value is the arithmetic mean of the observed Celsius temperatures; the selection summary weights monthly means by observation count. Values are not standardized or rescaled. An unobserved month is null, count zero; the chart breaks its line rather than drawing through it. The fixture deliberately skips Central Plains in July 2024. No spatial or temporal interpolation is used. This is a descriptive demonstration, not climate inference, a forecast or an estimate of global temperature.

## Appointment attendance

Use fictional clinic, appointment date, scheduled date and a Boolean attended flag. Reject malformed dates, appointments outside the analysis period, negative waiting times and non-Boolean attendance flags. Waiting time is calendar days between scheduling and appointment, not elapsed hours. Attendance rate = 100 × attended / valid appointments. A selection uses pooled counts, not an unweighted average of percentages. Missing groups/months are null. Monthly mean waiting days is available in the aggregate report, not a displayed clinical prediction. No patient IDs, demographic fields, diagnoses or individual risk estimates exist in the fixture.

## Retail

Use fictional categories, calendar date and nonnegative sales values with at most two decimal places. Sum monetary-style decimal amounts without normalization. Units are deliberately unspecified sales units, not dollars or another currency. Missing months are null; an actual zero sale is zero. No customer records, margin estimates or investment advice. Negative amounts are excluded rather than interpreted as returns; the fixture does not model returns.

## Quality

Strict ISO YYYY-MM-DD date parsing; unknown labels, missing and nonfinite numbers, invalid attendance or negative waiting/sales are rejected. Each rejected row receives its first failing validation reason; accepted + excluded = input. No automatic deduplication or imputation; rows are fictional observations. Each group contains 36 explicit month slots. Domain-wide quality counts are distinct from the filtered observation count. Report schema 1 contains aggregate values and counts only. Monthly temperatures and rates are rounded to three decimals; the climate selection summary uses those rounded means. Retail uses two-decimal totals. Statistical confidence, causal effects and predictive models are not claimed.

See [source boundaries](SOURCE_REVIEW.md), [testing](TESTING.md) and [privacy](PRIVACY.md).


## Observed zero and decimal precision

Retail input is checked against the original decimal value before any
floating-point conversion can hide extra fractional digits. Sub-cent input
and negative amounts are counted as exclusions. A reported zero is valid
data, contributes to the observation count, and appears on a chart with a
nonnegative sales axis. A month without observations remains a gap, with a
blank value in CSV, rather than being treated as a zero-sale month.
