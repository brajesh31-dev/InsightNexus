# Release gates

No release or tag is authorized by this document. The independent implementation is licensed under [MIT](../LICENSE) subject to [notices](../NOTICE.md); original materials remain excluded. Before publication:

1. Verify every tracked file is independently created or explicitly cleared, including original branding. Archive code, notebooks, original CSVs, patient/customer rows and identifiers and real-data derivatives are excluded. No redistribution permission for the archive is established.
2. Run the exact-SHA CI, CodeQL and secret scan, review results and native GitHub security alerts if available. Review dependencies and PRs; preserve unique work. The core uses only Python stdlib; Playwright test tooling has separate advisory checks.
3. Verify the ten-file synthetic Pages artifact locally, then deploy and run live desktop/mobile Chromium checks on the exact SHA.
4. Verify the MIT notice and distribution rights for the intended independently authored release. The absence of an original archive license does not grant rights to it. Do not include original materials in automatic GitHub source archives or release assets. Inspect the exact tagged tree and generated archives before any release.
5. Obtain explicit publication authorization and record commit, checks, demo URL, provenance, known limitations and release notes.

The public demo is illustrative. It does not measure real climate, hospital performance or sales, and does not provide clinical or real-user risk advice. Physical mobile hardware, assistive technology, other browsers, real-data accuracy and prediction are unverified or out of scope. A passing CI is not legal clearance.

Draft preview: three synthetic domains; unit-preserving metrics; explicit gaps and exclusions; interactive group/year filters, SVG charts, exact-value tables and aggregate CSV export; static project-subpath deployment. No live or published release claim until verified.
