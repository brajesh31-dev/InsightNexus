# Proposed InsightNexus v0.1.0 preview

Draft only; no tag or release has been created. The independently authored project is MIT-licensed; see [LICENSE](../LICENSE) and [NOTICE](../NOTICE.md).

Maintained by Brajesh Kumar.

## Scope

An independently implemented static analytics studio using seeded fictional observations of climate, appointment attendance and retail. All examples are illustrative. No archive-derived code, original notebooks or datasets, patient/customer identifiers, personal records or real-data derivatives are included.

- Climate: monthly Celsius means with explicit missing-month gaps and no historical imputation.
- Appointment attendance: pooled valid-record denominators, explicit malformed-date and negative-wait rejection; no clinical inference or individual risk advice.
- Retail: unscaled decimal sales totals in unspecified sales units.
- Browser: domain/group/year filters, SVG charts, exact monthly values, data-quality summaries, responsive layout, keyboard navigation and synthetic aggregate CSV export.
- Static publication: ten-file build allowlist (including license and notices) and exact-SHA deployment verification.

## Verified checkpoint

Commit 8597163cf429ba5b1be4fa7189ec4c3c0a765f3a passed [CI](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822450242), [CodeQL](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822450134) and [security](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822450155). Staged Chromium checks passed at 1440×900 and 390×844. CodeQL found zero findings in three language analyses; redacted history scan detected no leaks across 39 reachable commits; the test-package audit reported no known vulnerabilities. These are historical results, not a guarantee for later commits or a native security-dashboard review.

## Dependency review

PR #1 upgraded actions/upload-pages-artifact v3 to v5. The reviewed head was 9a91711a0dba7bbd6cff821827bcfece33573c01; [CI](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822636998), [CodeQL](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822637057) and [security](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822637047) passed. The release notes describe updated artifact upload and hidden-file handling. The eight-file allowlist at the time of the PR review had no hidden paths; the current ten-file allowlist likewise has none. Merged at 11513cb66a9de9905211fbec46f1a4b224f3760d.

PR #2 upgraded actions/deploy-pages v4 to v5. The reviewed head was d0d8a494602dca401ff3cfa2abec2a8c860887bc; [CI](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822650219), [CodeQL](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822650396) and [security](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48822650148) passed. The upstream notes describe Node 24 and dependency updates. The workflow uses GitHub-hosted Ubuntu, not a self-hosted runner. Merged at 7f0e0b77477d3f025decd9c68c7d6eade08e63dd. Both changes were limited to the Pages workflow. Actual upload and deploy execution remain gated by live deployment; PR CI does not run deployment actions.

## Publication checklist

The About description and all 15 topics were confirmed applied. Pages is enabled; confirm GitHub Actions is the publishing source and the exact final main commit must pass all required push checks. Then dispatch the existing workflow, verify build/deploy/live checks and set the homepage. See [deployment](DEPLOYMENT.md).

The candidate tree consists of newly authored source, tests, documentation, branding and configuration; generated aggregates are synthetic and are built at publication time. Neither original archive nor its content is tracked. GitHub automatic source archives would include the complete tagged source tree rather than the ten-file Pages artifact. Review the exact tree, rights and applicable notices before authorizing that broader distribution. MIT applies to the independently authored repository material only; no rights to the supplied archive or separately distributed tools are claimed. No release is published.

Physical mobile hardware, screen readers, other browser engines, real-data validity and predictive performance are outside verified scope. See [release gates](RELEASE_GATES.md).
