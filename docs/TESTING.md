# Testing

Use Python 3.11 or 3.12. From the repository root:

```sh
python -m compileall -q insightnexus tests scripts
python -m unittest discover -s tests -v
python scripts/check_scope.py
python scripts/check_docs.py
```

Core tests exercise strict calendar parsing, Celsius arithmetic, negative waiting time, Boolean attendance, exact raw sales totals, zero versus null, empty inputs, allowed labels, deterministic fixture counts and reconciliation. No original file is needed.

In a dedicated test environment install Playwright and its Chromium test browser:

```sh
python -m pip install 'playwright>=1.65.3,<2'
python -m playwright install chromium
python scripts/check_browser.py
```

The browser test builds an isolated artifact under /InsightNexus/ and checks desktop 1440×900 and mobile 390×844 viewports. It validates exact source SHA and synthetic report equality, filters, units, gap counts, aggregate CSV values, keyboard focus, reduced motion, horizontal layout and unexpected outbound requests. Touch-enabled mobile emulation is not physical mobile hardware testing. No full accessibility certification or other browser engine coverage is claimed.

For live verification after deployment, use `python scripts/check_browser.py --live --expected-sha FULL_SHA`. A local test is not a live deployment. Review the exact candidate Actions runs before publishing. See [deployment](DEPLOYMENT.md) and [release gates](RELEASE_GATES.md).

## Performance benchmark

Run `python scripts/benchmark.py` to measure seven repeated synthetic report generations, report size and peak Python-traced allocation. It checks byte-for-byte determinism, and logs median generation time, Python version and report SHA-256. It does not assert a timing threshold or measure browser rendering, native process RSS, production throughput or original datasets. CI results vary by runner. See exact candidate logs for measurements.

## Automatic source archives

The main-push Python 3.12 CI job downloads the public GitHub-generated ZIP and tar.gz for its exact checkout SHA using `python scripts/check_source_archives.py`. Both archives must match the complete tracked tree byte-for-byte, retain LICENSE and NOTICE.md, and contain no unexpected files or special entries. This complements the tracked path guard; it is not independent legal clearance. A network error or mismatch fails the gate. For a release, also inspect the tag-based archive contents before publication.


## Zero-only retail validation

The unit regression distinguishes a valid zero, a missing month, a value
with precision beyond hundredths, and a tiny negative value supplied as
text. Staged Chromium serves a separate synthetic report with only observed
zeros in one retail series and verifies the chart has no negative sales
ticks. That fixture is loopback-only and never replaces the live report.
