# Security model

The public site consists of first-party static assets and generated fictional aggregates. The browser fetches the JSON from the same origin; DOM values are inserted using textContent and SVG attributes. No real-data ingestion, account token, backend or persistent storage is implemented. Content Security Policy limits resources and connections to the same origin and disables object, form, worker and media use. A static CSP is defense in depth, not a complete sandbox.

## Threats and safeguards

| Threat | Control |
|---|---|
| Accidental publication of original material | Exact tracked path guard, explicit build allowlist, provenance review |
| Personal record exposure | Independent fictional fixture, aggregate-only schema, no original input loader |
| External script or analytics dependency | Native DOM/SVG, no CDN or tracking runtime |
| Unexpected outbound requests | Browser routing and request monitoring in staged/live tests |
| Credential exposure | No application credentials, minimal workflow permissions, redacted secret scan |
| Stale deployment | Build-info exact commit and required workflow gate |
| Dependency risk | Review updates, audit resolved test packages, CodeQL |

Residual risks include compromised hosting or build infrastructure, malicious dependencies, defects not detected by tests and incorrect future changes. Audit and provenance review remain necessary. See [security reporting](../SECURITY.md) and [privacy](PRIVACY.md).
