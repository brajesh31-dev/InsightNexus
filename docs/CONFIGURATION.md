# Configuration

The current application has no environment secrets, account settings, external endpoint or runtime data-upload configuration.

| Setting | Location | Default / behavior |
|---|---|---|
| Random seed | insightnexus/fixtures.py | 7312026 |
| Analysis interval | fixtures.py | 2023-01-01 through 2025-12-31 |
| Domain labels | fixtures.py | Three invented groups per domain |
| Schema | report.py | 1 |
| Build destination | scripts/build_site.py positional argument | Required fresh directory |
| Local HTTP server | Python http.server CLI | Suggested port 8000, loopback |
| Dashboard filter | Native selects | Climate, first group, all years |
| Live verifier | scripts/check_browser.py | Fixed GitHub Pages URL, required expected SHA for live mode |

Changing the seed via the internal report function is for fictional development tests; the public builder always calls the default deterministic encode function. Changing periods or labels requires updating report schema tests, selector options, fixture assertions and documentation. Do not repurpose the generator to ingest private rows.

The Pages workflow is manually dispatched on main, checks successful exact-SHA required push runs and deploys an explicit artifact. See [deployment](DEPLOYMENT.md). Use relative paths so assets resolve under the repository subpath.
