# Maintenance

Keep changes focused and reviewable. Check main and open PRs before editing; concurrent work may have changed the baseline. Review exact PR heads and changed files rather than relying on old CI badges. Rebase when necessary, require successful checks and test changes that affect deployment itself. Do not delete branches with unique unmerged work.

Review the fixture schema and deterministic report hash after analytics changes. Confirm the exact build allowlist and check all documentation links when adding files. Update methods, data dictionary, quality rules and regression tests together. Do not add original data, archive-derived outputs or new external assets without documented rights and privacy review.

For dependency maintenance, review advisories and the actual resolved test environment, plus native GitHub alerts where available. A passing scanner does not establish universal safety. For release changes follow [release process](RELEASE_PROCESS.md). For operational errors follow [troubleshooting](TROUBLESHOOTING.md). Preserve MIT copyright and applicable notices.
