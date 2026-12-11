# Architecture

```text
Seeded fictional generator -> explicit validators -> domain aggregation
    -> deterministic JSON report -> allowlisted static artifact
    -> browser filters / SVG chart / accessible table / aggregate CSV
```

The Python 3.11+ core has no third-party runtime dependencies. fixtures.py contains fixed fictional labels and generation logic; quality.py validates strict dates, finite numeric values and controlled labels; analytics.py aggregates each domain; report.py serializes deterministic JSON without NaN. No file import, original-data loader, database, external API or server-side service is implemented. The browser uses native DOM and SVG, not a CDN or external visualization runtime.

The build copies six static first-party files plus LICENSE and NOTICE.md, and generates aggregates.json plus build-info.json containing the current source commit. The report schema and tracked-file allowlist are checked in CI. The browser fetches only the same-origin aggregate report and derives selected summaries. Export is an explicit in-memory CSV download of selected monthly aggregates; no raw rows are exported. No persistent storage is used.

The project-subpath deployment uses relative asset references. See [deployment](DEPLOYMENT.md), [methods](METHODS.md), [privacy](PRIVACY.md) and [release gates](RELEASE_GATES.md).
