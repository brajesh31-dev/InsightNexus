# GitHub Pages deployment

The [existing synthetic Pages dashboard](https://brajesh31-dev.github.io/InsightNexus/) passed live browser verification in [deployment 48832817598](https://github.com/brajesh31-dev/InsightNexus/actions/runs/48832817598) on `445b5b0009024040aa03c9a39bb4699240c291cb` (v0.1.0). Source maintenance does not by itself change the deployed commit or authorize a new distribution. Check `build-info.json` before claiming a newer revision is live.

## Local preview

From the repository root with Python 3.11+:

```sh
python scripts/build_site.py dist/InsightNexus
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://localhost:8000/InsightNexus/. Build into a fresh directory each time. No source archive, external API or real CSV is required.

## Publication allowlist

Exactly ten files: index.html, style.css, app.js, logo.svg, robots.txt, sitemap.xml, aggregates.json, build-info.json, LICENSE and NOTICE.md. The last two preserve the MIT terms and attribution. The build never copies the repository root, notebooks, raw data, tests or original archive. The artifact includes only independently authored static files and deterministic synthetic aggregates.

## Admin steps

The repository reports Pages enabled; confirm GitHub Actions is the source at https://github.com/brajesh31-dev/InsightNexus/settings/pages. Restrict the github-pages environment to main as appropriate. Open the **Publish synthetic dashboard** workflow, choose main, and run only when CI, CodeQL and security scan have succeeded on the exact SHA. The build job checks those statuses, tests the staged site, and uploads only the allowlist. Deployment has narrowly scoped Pages and OIDC permissions. The verify job checks the live project subpath and exact SHA. Do not mark deployment complete until all jobs pass. Set homepage only after live verification.

No release or tag is created by the workflow. See [release gates](RELEASE_GATES.md).
