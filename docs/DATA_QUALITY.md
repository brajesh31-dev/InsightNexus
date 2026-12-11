# Data quality and reconciliation

The validator separates observation validity from interpretation. A valid row is accepted by a limited field contract, not proven clinically or scientifically accurate. Public fixtures intentionally include malformed cases to test rejection.

| Check | Policy |
|---|---|
| Date | Require canonical ISO calendar date; reject impossible or malformed dates |
| Period | Observation or appointment date must be inside 2023–2025 |
| Group | Require exact known fictional label |
| Number | Reject missing, Boolean, malformed and nonfinite values |
| Scheduling | Reject scheduled day after appointment |
| Attendance | Require literal Boolean, not string or integer flags |
| Sales | Reject negative sales and unsupported decimal precision |
| Gaps | Represent missing month as null with count zero |

Each invalid row receives one first-failure reason. The domain counters reconcile input = valid + excluded; sum of reason frequencies = excluded. Accepted rows are aggregated once; the sum of month counts equals valid. There is no automatic deduplication, interpolation, normalization, outlier removal or causal adjustment.

## Default fixture expectations

| Domain | Input | Valid | Excluded |
|---|---:|---:|---:|
| Climate | 109 | 107 | 2 |
| Attendance | 3,242 | 3,240 | 2 |
| Retail | 2,702 | 2,700 | 2 |
| Total | 6,053 | 6,047 | 6 |

The Central Plains July 2024 climate slot deliberately has no observation. Other malformed inputs are injected independently, including an impossible calendar date, missing temperature, negative wait and malformed sales. The counts are reproducibility checks, not measurements of any real dataset.

Regression tests verify exact cases and reconciliation. The scope check verifies aggregate fields and controlled group labels. See [testing](TESTING.md). Changes must update both tests and methodological documentation.
