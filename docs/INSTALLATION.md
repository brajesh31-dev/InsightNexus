# Installation and local setup

## Requirements

Python 3.11 or 3.12 is tested in CI. Git is required for build commit identification. A modern browser serves the static dashboard; Chromium is the automated test target. No third-party Python package is needed to generate the report. Optional browser testing and dependency auditing require development packages and network access to obtain the test tools.

## Get started

```sh
git clone https://github.com/brajesh31-dev/InsightNexus.git
cd InsightNexus
python --version
python -m unittest discover -s tests -v
python scripts/build_site.py dist/InsightNexus
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://localhost:8000/InsightNexus/. Keep the terminal running until finished; stop it with Ctrl+C. The loopback binding avoids deliberately exposing the development server to other devices. Use a fresh build path for subsequent builds: the builder refuses to overwrite an existing output directory. Do not open index.html via file:// because the browser needs to fetch the same-origin aggregate JSON.

## Optional development environment

```sh
python -m venv .venv
```

Activate with `.venv\Scripts\activate` on Windows Command Prompt, or `source .venv/bin/activate` on macOS/Linux. Then:

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
python -m playwright install chromium
python scripts/check_browser.py
```

On supported Linux runners, `python -m playwright install --with-deps chromium` can install browser system dependencies. These are test tools only; no archive files, original CSVs, models or production credentials are needed.

## Build and verify

Run the commands in [testing](TESTING.md) and [configuration](CONFIGURATION.md). For errors see [troubleshooting](TROUBLESHOOTING.md). Public deployment instructions are in [deployment](DEPLOYMENT.md).
