# Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Output directory already exists | Builder requires a fresh destination | Choose a new output directory; do not overwrite unrelated files |
| git rev-parse fails | Not running inside a checked-out repository | Use the cloned repository with Git available |
| Dashboard says unable to load | Missing JSON, file URL or wrong subpath | Rebuild and serve the dist directory with loopback HTTP |
| Chart contains a gap | No accepted observations in that month | Inspect exact values and missing count; do not fill the gap |
| Quality count differs from selection | Quality is domain-wide | Compare selection observation count with its table |
| CSV has blank value | Null month | Preserve blank, not zero, during import |
| Browser test cannot launch | Chromium test browser not installed | Run Playwright install chromium in the same test environment |
| CI scope check rejects path | New file not explicitly allowlisted | Review provenance and add only the precise cleared path |
| Pages gate rejects SHA | Required push workflow absent or unsuccessful | Inspect exact-SHA CI, CodeQL and security runs |
| Live test sees old commit | Site deployment/propagation differs | Inspect build-info.json and the deployment run; do not claim success |

Use [installation](INSTALLATION.md) for setup, [testing](TESTING.md) for verification and [support](../SUPPORT.md) for reporting. Do not solve a local error by uploading original data or weakening privacy checks.
