# Automated workflows

| Workflow | Trigger | Purpose |
|---|---|---|
| ci.yml | main push/PR, manual | Python 3.11/3.12 regressions, scope, SEO, benchmark, Chromium |
| codeql.yml | main push/PR, manual, weekly | Python, JavaScript/TypeScript and Actions analysis |
| security.yml | main push/PR, manual, weekly | Resolved test-package advisory audit and redacted reachable history scan |
| pages.yml | Manual, main only | Gate, build, staged browser test, upload, deploy, live verification |
| dependabot.yml | Weekly | GitHub Actions dependency proposals |

Checkout uses v7 and does not persist credentials. Workflow default permission is contents read. CodeQL analysis grants security-events write and actions read for its job; the Pages build reads Actions status; only the deployment job receives pages write and id-token write. Pages upload and deploy actions are v5 after the reviewed PRs.

CI verifies the exact tracked path allowlist and synthetic aggregate schema. CodeQL checks local SARIF results, failing on missing analysis runs or findings. Security audits resolved Playwright test packages, not every external action or every future version. Gitleaks scans reachable history with redaction. Native GitHub alert status requires separate review; zero current SARIF findings is not proof of zero historical alerts.

Pages dispatch queries the exact push workflow results before building. The live verifier requires the candidate commit in build-info.json. A successful staged test cannot substitute for deployment. See [release process](RELEASE_PROCESS.md).
