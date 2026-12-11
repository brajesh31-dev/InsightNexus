# Release process

## Prepare

Review the proposed [release notes](RELEASE_NOTES.md), [release gates](RELEASE_GATES.md), [license](../LICENSE) and [notices](../NOTICE.md). Confirm every tracked file is independently authored or cleared. Do not include source archive code, original notebooks, original CSVs, personal records or uncleared derivatives.

## Verify

1. Identify the intended main commit and inspect the tracked tree.
2. Require successful push CI, CodeQL and security runs for that SHA; review native alerts where available.
3. Inspect benchmark, browser and actual GitHub source archive evidence. The main-push Python 3.12 CI job runs `python scripts/check_source_archives.py`, downloading both exact-commit archives and comparing every regular member to its Git blob without extracting files. The scope guard and archive audit must both pass. If either archive is unavailable or differs, block publication. Reinspect the tag-based source archives when the intended tag exists, before publishing the release. Do not report prior checkpoint results as current.
4. Enable Pages via GitHub Actions if needed, dispatch the approved workflow and confirm build, deployment and exact-SHA live desktop/mobile browser checks.
5. Confirm the homepage and inspect the static artifact including license and notices.
6. Review any remaining dependency proposals; preserve unique branch work.

## Publication

After explicit maintainer authorization, choose a version and create a tag only for the verified distribution scope. GitHub release source ZIP/tarball downloads include the tagged tree, not just the Pages artifact. Inspect their contents and confirm notices and rights before allowing publication. Do not assume that a path guard or MIT file clears third-party material. Attach only reviewed synthetic-only artifacts if attachments are needed. Record version, commit, check links, deployment link, license scope and limitations. Never publish a release solely because CI passed.

No release or tag is created by this document. If a gate fails, keep the previous verified deployment intact, fix the issue and reverify the new exact commit.
