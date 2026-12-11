# Internal API reference

InsightNexus is a static application and exposes no HTTP analytics API. Python functions are reusable internal interfaces for the fictional data scope.

| Module | Function | Contract |
|---|---|---|
| quality.py | parse_date(value) | Strict ISO calendar date or ValueError invalid_date |
| quality.py | number(value, field) | Finite numeric conversion; missing/invalid reason |
| quality.py | label(value, field, allowed) | Exact allowed label or rejection |
| quality.py | quality(total, valid, rejected) | Counts plus first-failure reason frequencies |
| quality.py | month_key(d), months(first,last) | YYYY-MM keys and inclusive sequence |
| fixtures.py | generate(seed=SEED) | Independent fictional domain row lists |
| analytics.py | climate(rows) | Monthly means in Celsius and quality counts |
| analytics.py | attendance(rows) | Monthly pooled attendance, counts and mean wait days |
| analytics.py | retail(rows) | Monthly nonnegative decimal sales totals |
| report.py | report(seed=SEED) | Combined schema-1 aggregate object |
| report.py | encode() | Canonical pretty JSON for the default seed, no NaN |
| scripts/build_site.py | build(output) | Fresh allowlisted directory; returns source SHA |

The analytics functions expect lists of dictionaries matching the domain contracts in [data dictionary](DATA_DICTIONARY.md). They reject field-level malformed values with first-failure reasons; they are not a generic untrusted-upload API.

## Minimal reproducible call

```python
from insightnexus.report import report
result = report()
assert result["domains"]["climate"]["unit"] == "°C"
assert result["provenance"] == "seeded synthetic fixtures; no original data"
```

The generated JSON is available at aggregates.json under the built site. Its top-level fields are schema, provenance, seed, start, end and domains. Each domain has unit, metric, groups and quality. Every group contains 36 month slots; a null value and n=0 mean no valid observations. Attendance points also contain attended and mean_wait_days. Build-info.json separately identifies commit and scope. Schema changes require coordinated Python, frontend, scope and regression-test updates.
