![InsightNexus original vector banner](assets/banner.svg)

# InsightNexus

**Three domains. One transparent view.**

Maintained by **Brajesh Kumar**. An independently implemented synthetic data analytics studio for climate, appointment attendance and retail, with reproducible Python aggregation and a static browser dashboard.

[Documentation](docs/index.md) · [Methods](docs/METHODS.md) · [Testing](docs/TESTING.md) · [Privacy](docs/PRIVACY.md) · [Actions](https://github.com/brajesh31-dev/InsightNexus/actions)

## Analytics

| Domain | Metric | Unit | Handling |
|---|---|---|---|
| Climate | Mean observed temperature | °C | Preserve original synthetic Celsius values; null gaps |
| Appointment attendance | Attended / valid appointments × 100 | % | Reject malformed dates, negative waits and invalid flags |
| Retail | Sum of valid sales | Sales units | Decimal arithmetic; no normalization or assumed currency |

All data is independently generated with seed 7312026, for fictional groups and months in 2023–2025. Charts are illustrative, not measurements of real climate, hospital performance or retail sales. There are no patient or customer identifiers, real-data rows or individual risk predictions.

## Local preview

Requires Python 3.11 or later; the analytics core uses only the standard library.

```sh
git clone https://github.com/brajesh31-dev/InsightNexus.git
cd InsightNexus
python scripts/build_site.py dist/InsightNexus
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://localhost:8000/InsightNexus/. Choose a domain, group and year; inspect the chart and exact-value table, view quality counts, and export a synthetic aggregate CSV. Build to a fresh output directory. No server-side analytics, dataset download, external chart library or camera is needed.

## Architecture

```text
Fictional generator -> validators -> domain aggregation
                    -> synthetic JSON report -> static dashboard
                    -> allowlisted GitHub Pages artifact
```

| Directory | Role |
|---|---|
| [insightnexus/](insightnexus/) | Fixture generation, validation and domain calculations |
| [site/](site/) | First-party dashboard, style, SVG and SEO |
| [scripts/](scripts/) | Artifact builder, scope and browser tests |
| [tests/](tests/) | Deterministic analytical regression cases |
| [docs/](docs/) | Methods, setup, governance and deployment |
| [assets/](assets/) | Original branding |

## Verification

Run `python -m unittest discover -s tests -v`, `python scripts/check_scope.py`, and `python scripts/check_docs.py`. For Chromium tests, follow [testing](docs/TESTING.md). CI covers Python 3.11/3.12 and desktop/mobile emulation; CodeQL analyzes Python, JavaScript and Actions; security jobs scan reachable Git history and audit resolved test dependencies. The initial implementation passed all three required workflows on [8597163](https://github.com/brajesh31-dev/InsightNexus/commit/8597163cf429ba5b1be4fa7189ec4c3c0a765f3a), including staged Chromium checks at 1440×900 and 390×844. Consult actual final-SHA workflow results for subsequent changes. Run `python scripts/benchmark.py` for synthetic report-generation measurements. The dashboard has no third-party runtime library.

GitHub Pages is the intended hosting target, not yet a verified live deployment. The manual workflow checks exact-SHA CI, CodeQL and security results, deploys only the eight-file synthetic artifact and verifies the live SHA. See [deployment](docs/DEPLOYMENT.md) and [SEO](docs/SEO.md). About and 15 topics have been applied; the homepage awaits live verification.

## Source rights and privacy

The supplied archive, original notebooks, original CSVs, personal identifiers and real-data derivatives are not included. The original materials' provenance and redistribution rights remain unresolved. No claim of original archive authorship or redistribution license is made. The new implementation is independently developed, with original vector branding. No repository license or release has been published. See [source review](docs/SOURCE_REVIEW.md), [privacy](docs/PRIVACY.md) and [release gates](docs/RELEASE_GATES.md).

[Draft preview notes](docs/RELEASE_NOTES.md) · [Contribution guide](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [Changelog](CHANGELOG.md) · [Roadmap](ROADMAP.md)
