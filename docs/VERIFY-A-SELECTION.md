# Verify a dashboard selection from the generated report

Use this exercise to check that the chart, visible counts and CSV agree with the report. Everything in the exercise is fictional. The clinic names, attendance rates and observations describe neither actual clinics nor real people.

## 1. Build the synthetic artifact

From the repository root, generate a fresh output directory and serve it locally:

```sh
python scripts/build_site.py dist/InsightNexus
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local dashboard](http://localhost:8000/InsightNexus/). The application fetches `aggregates.json` relative to its deployed page. Do not open the HTML as a file; it needs an HTTP origin. See the [installation guide](INSTALLATION.md) for prerequisites.

## 2. Check the selection, not the entire dataset

Select **Appointment attendance → Clinic A → 2024**. The table should contain 12 months and 360 accepted observations. The generated report records 301 attended appointments in this selection, so the summary displays **83.611%**. To check this number, divide 301 by 360 and multiply by 100. Do not sum monthly percentages or average them across an arbitrary selection; the code pools accepted counts.

The quality panel describes the entire appointment domain, not Clinic A or the selected year. Its 3,242 input rows comprise 3,240 accepted and 2 excluded. That number can stay unchanged when the 360-observation selection changes.

## 3. Tell missing apart from observed zero

Switch to **Climate → Central Plains → 2024**. July is represented by a table dash and a gap with no bridge between adjacent months. There are 11 observations in the selection. Export the CSV: the July record should be `2024-07,,°C,0,synthetic`. The empty field does not mean zero degrees.

For retail, a valid observed zero would have a numeric zero in the export and a positive observation count; an absent month would have an empty value and zero observations. See [the methods' distinction between observed zero and missing](METHODS.md#observed-zero-and-decimal-precision).

## 4. Recompute from what the browser receives

```python
import json
from pathlib import Path

report = json.loads(Path("dist/InsightNexus/aggregates.json").read_text(encoding="utf-8"))
group = next(g for g in report["domains"]["attendance"]["groups"] if g["name"] == "Clinic A")
points = [p for p in group["points"] if p["month"].startswith("2024-")]
total = sum(p["n"] for p in points)
attended = sum(p["attended"] for p in points if p["n"])
assert (len(points), total, attended) == (12, 360, 301)
print(f"{100 * attended / total:.3f}%")  # 83.611%
```

| If the results disagree | What to inspect first |
| --- | --- |
| Metrics differ, but months and counts agree | Observe the distinction between a rounded monthly value and a summary computed from pooled counts. |
| Counts differ between the selection and quality panel | Confirm whether the count is filtered or domain-wide. |
| The CSV turns a dash into a blank | This is expected. Dashes are presentation; the CSV records no numeric value. |
| The live example differs from your build | Inspect the served `build-info.json` commit and compare it with your checkout before filing a defect. |

For an issue, report the commit, domain, group, year, expected value and observed value. Only include the generated aggregate rows needed for the example. Do not attach private input data. See [data quality](DATA_QUALITY.md), [browser testing](TESTING.md), and the [support guide](../SUPPORT.md).
