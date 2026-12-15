<div align="center">

<img src="assets/banner.svg" alt="InsightNexus — Three domains. One transparent view." width="100%">

# InsightNexus

**A reproducible, synthetic multi-domain analytics and visualization studio**

[![CI](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/ci.yml)
[![CodeQL](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/codeql.yml)
[![Security](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/security.yml/badge.svg?branch=main)](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/security.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-2dd4bf.svg)](LICENSE)
![Python 3.11–3.12](https://img.shields.io/badge/Python-3.11%20%7C%203.12-38bdf8)
![Data: synthetic](https://img.shields.io/badge/Data-Synthetic%20only-818cf8)

[**Explore documentation**](docs/index.md) · [**Quick start**](#quick-start) · [**Analytics methods**](docs/METHODS.md) · [**Deployment**](docs/DEPLOYMENT.md)

Maintained by **Brajesh Kumar**

</div>

---

## 🧭 Contents

1. [Overview](#overview) and [project at a glance](#project-at-a-glance)
2. [Analytics workspace](#analytics-workspace) and [data validation](#data-validation-and-analytical-integrity)
3. [Engineering architecture](#engineering-architecture)
4. [Quick start](#quick-start) and [worked selection walkthrough](docs/VERIFY-A-SELECTION.md)
5. [Performance](#measured-performance) and [testing and security](#testing-and-security)
6. [GitHub Pages](#github-pages) and [repository map](#repository-map)
7. [Documentation hub](#documentation-hub), [roadmap](#roadmap-and-release-status), and [license](#license-attribution-and-community)

## Overview

InsightNexus combines three independent descriptive analytics pipelines with an interactive browser workspace. It is designed to make units, observation counts, missing data and validation decisions visible rather than hiding them behind attractive charts.

The application is deliberately synthetic-only. Its independently generated fictional observations are reproducible, require no dataset download and are not estimates of actual climate, healthcare performance or commercial outcomes. No individual risk or clinical advice is provided.

<img src="assets/overview.svg" width="100%" alt="Illustration of climate, appointment attendance and retail inputs flowing through validation and aggregation to an interactive dashboard">

*Original architecture illustration; not a screenshot or real-data analysis.*

## Project at a glance

| Three domains | Reproducible data | Lightweight stack | Privacy boundary |
| :--- | :--- | :--- | :--- |
| Climate, appointment attendance, retail | Seed 7312026, 36 monthly slots per group | Python standard library, native HTML/CSS/JS and SVG | No original datasets, patient identifiers or upload feature |
| 9 fictional groups | 6,053 generated observations | No runtime package installation | Aggregate-only JSON and CSV |

## Analytics workspace

| Module | Calculation | Visualization and quality |
|---|---|---|
| Climate intelligence | Count-weighted mean observed temperature (°C) | Fictional region and year filters; gaps remain null, no standardization or interpolation |
| Appointment attendance | Attended / accepted appointments × 100 (%) | Pooled denominators, valid appointment counts and negative-wait rejection |
| Retail intelligence | Decimal sum of accepted sales (sales units) | Category/year selection, raw units retained, no currency assumption |

### Dashboard capabilities

- Domain, group and year selectors; automatic chart and summary updates.
- Explicit metric units, observation counts, missing-month counts and domain-wide quality counters.
- Native SVG plots and an exact-value table for nonvisual inspection.
- Synthetic aggregate CSV export; blank values represent missing months.
- Responsive desktop/mobile layout, skip link, keyboard focus and reduced-motion support.
- Local-only data fetching from the static publication artifact; no external chart runtime.

Follow the [worked selection walkthrough](docs/VERIFY-A-SELECTION.md) to reproduce a pooled attendance rate and inspect a deliberately missing month. See the [user guide](docs/USER_GUIDE.md) for interaction details and [limitations](docs/LIMITATIONS.md) for features not implemented or verified.

## Data validation and analytical integrity

| Domain | Synthetic input | Accepted | Rejected |
|---|---:|---:|---:|
| Climate | 109 | 107 | 2 |
| Appointment attendance | 3,242 | 3,240 | 2 |
| Retail | 2,702 | 2,700 | 2 |
| **Total** | **6,053** | **6,047** | **6** |

These deterministic fixture counts are tested, not results from the original archive. The Central Plains climate series deliberately has a missing July 2024 observation. Invalid dates, missing values, nonfinite numbers, negative waits and malformed sales are handled explicitly. A rejected row receives its first failure reason, and accepted plus rejected equals input.

The three domain metrics retain Celsius, percentage and raw sales units respectively. Monthly rounding, weighted summaries and the meaning of null values are defined in [methods](docs/METHODS.md), [data dictionary](docs/DATA_DICTIONARY.md) and [quality rules](docs/DATA_QUALITY.md).

## Engineering architecture

```mermaid
flowchart LR
    A[Seeded fictional fixtures] --> B[Strict validation]
    B --> C[Climate / attendance / retail aggregates]
    C --> D[Deterministic JSON]
    D --> E[Static dashboard]
    E --> F[Interactive charts and exact values]
    E --> G[Aggregate CSV export]
    B --> H[Quality counters]
    H --> E
```

| Layer | Implementation |
|---|---|
| Generation | Fixed-seed Python random generator and controlled fictional groups |
| Validation | Standard-library calendar parsing, finite numeric validation and explicit rejection reasons |
| Aggregation | Statistics, decimal arithmetic and count-based summaries |
| Presentation | Native DOM, SVG, responsive CSS and accessible HTML |
| Build | Strict ten-file allowlist, generated report, commit identity and license notices |
| Verification | unittest, Playwright Chromium, CodeQL, pip-audit and Gitleaks |
| Hosting target | GitHub Pages project subpath; no backend |

For details see [architecture](docs/ARCHITECTURE.md), [API reference](docs/API_REFERENCE.md) and [configuration](docs/CONFIGURATION.md).

## Quick start

**Prerequisites:** Git, Python 3.11 or 3.12, and a modern browser.

```bash
git clone https://github.com/brajesh31-dev/InsightNexus.git
cd InsightNexus
python scripts/build_site.py dist/InsightNexus
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open **http://localhost:8000/InsightNexus/**. Select a domain, group and year, inspect the chart and quality panel, and export selected aggregate values. Build into a fresh destination each time. There is no need to download a dataset, API key or Python runtime dependency.

### Developer setup

```bash
python -m venv .venv
# Activate the environment for your operating system.
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python -m unittest discover -s tests -v
python scripts/check_scope.py
python scripts/check_docs.py
python scripts/check_browser.py
```

See [installation](docs/INSTALLATION.md) for platform-specific activation and [troubleshooting](docs/TROUBLESHOOTING.md).

## Measured performance

Baseline: [CI run 48825493099](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48825493099), source commit `7afc77d973a4a508300035bc4f15e0376e2b2084`.

| Python | Median report generation (7 runs) | Peak traced Python allocation | JSON size |
|---|---:|---:|---:|
| 3.11.18 | 22.738 ms | 2,179,932 bytes | 46,681 bytes |
| 3.12.16 | 24.189 ms | 2,115,657 bytes | 46,681 bytes |

Both baseline jobs generated byte-identical reports with the same SHA-256. These timings describe a small synthetic workload on CI runners, not production throughput, browser rendering, real-data scale or a comparison with the original archive. See [performance evidence](docs/PERFORMANCE.md).

```bash
python scripts/benchmark.py
```

## Testing and security

The earlier source checkpoint passed all three required workflows: [CI](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48825493099), [CodeQL](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48825492988) and [security](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48825493047). The CI checks include:

| Check | Coverage |
|---|---|
| Python regression | Nine analytical cases on Python 3.11 and 3.12 |
| Reproducibility | Fixed fixture counts, report equality and deterministic hash |
| Publication scope | Exact tracked path allowlist and aggregate schema |
| Browser | Chromium desktop 1440×900 and mobile 390×844, filters, units, gaps, CSV, focus, overflow and outbound requests |
| CodeQL | Python, JavaScript/TypeScript and GitHub Actions |
| Security | Resolved test dependency advisories and redacted reachable-history scan |

The badges show actual workflow state; consult the exact latest SHA before release. This is not a guarantee of security, physical mobile compatibility or complete accessibility conformance. Read [testing](docs/TESTING.md), [security model](docs/SECURITY_MODEL.md), [accessibility](docs/ACCESSIBILITY.md) and [workflow documentation](docs/WORKFLOWS.md).

## GitHub Pages

The intended project URL is **https://brajesh31-dev.github.io/InsightNexus/**. Pages is enabled, but the new licensed artifact requires exact-SHA deployment and live browser verification. The manually dispatched [Publish synthetic dashboard](https://github.com/brajesh31-dev/InsightNexus/actions/workflows/pages.yml) workflow requires successful push CI, CodeQL and security checks before uploading only the ten-file artifact. It then verifies the live commit and report.

No repository root, original dataset, notebook or private source is deployed. Read [deployment](docs/DEPLOYMENT.md), [SEO](docs/SEO.md) and [release process](docs/RELEASE_PROCESS.md).

## Repository map

```text
InsightNexus/
├── insightnexus/          # validation, fixtures, domain analytics, report
├── site/                  # first-party static dashboard and SEO
├── scripts/               # build, checks, browser tests and benchmark
├── tests/                 # deterministic analytical regressions
├── assets/                # original vector branding and illustration
├── docs/                  # complete technical and operations guides
├── .github/               # Actions, Dependabot, issue and PR templates
├── LICENSE                # MIT terms for independent implementation
├── NOTICE.md              # provenance, attribution and exclusions
├── requirements-dev.txt   # optional development tools
└── README.md              # project overview
```

## Documentation hub

| Start here | Engineering | Quality and operations |
|---|---|---|
| [Installation](docs/INSTALLATION.md) | [Architecture](docs/ARCHITECTURE.md) | [Testing](docs/TESTING.md) |
| [User guide](docs/USER_GUIDE.md) | [API reference](docs/API_REFERENCE.md) | [Accessibility](docs/ACCESSIBILITY.md) |
| [Configuration](docs/CONFIGURATION.md) | [Data dictionary](docs/DATA_DICTIONARY.md) | [Security model](docs/SECURITY_MODEL.md) |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | [Methods](docs/METHODS.md) | [Workflows](docs/WORKFLOWS.md) |
| [Limitations](docs/LIMITATIONS.md) | [Data quality](docs/DATA_QUALITY.md) | [Deployment](docs/DEPLOYMENT.md) |
| [Privacy](docs/PRIVACY.md) | [Performance](docs/PERFORMANCE.md) | [Release gates](docs/RELEASE_GATES.md) |

[Browse the complete documentation index](docs/index.md).

## Roadmap and release status

The independent implementation, synthetic analytics, static dashboard, tests and documentation are present. The proposed v0.1.0 preview remains unpublished until exact-SHA deployment, rights/notice review and publication authorization. There is no live real-data ingestion, clinical prediction, forecasting or backend service.

[Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) · [Draft preview notes](docs/RELEASE_NOTES.md)

## License, attribution and community

The independently authored project is licensed under the **MIT License**, copyright © 2026 Brajesh Kumar. The original supplied archive, notebooks, CSVs, personal records and uncleared derivatives are excluded; their rights are not granted by this license. External tools retain their own terms. See [LICENSE](LICENSE), [NOTICE](NOTICE.md) and [source review](docs/SOURCE_REVIEW.md).

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Governance](GOVERNANCE.md) · [Support](SUPPORT.md) · [Security](SECURITY.md)

---

<div align="center">

**InsightNexus — Three domains. One transparent view.**

[Repository](https://github.com/brajesh31-dev/InsightNexus) · [Documentation](docs/index.md) · [Actions](https://github.com/brajesh31-dev/InsightNexus/actions)

</div>
