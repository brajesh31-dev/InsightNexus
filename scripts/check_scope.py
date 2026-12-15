"""Fail on unknown tracked paths, raw data formats, and unsupported report fields."""
import json
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from insightnexus.report import report
from insightnexus.fixtures import REGIONS, CLINICS, CATEGORIES
from scripts.build_site import STATIC

def check():
    allowed={".gitignore","README.md","CHANGELOG.md","CONTRIBUTING.md","SECURITY.md","ROADMAP.md",
        ".github/dependabot.yml",".github/workflows/ci.yml",".github/workflows/codeql.yml",
        ".github/workflows/security.yml",".github/workflows/pages.yml",
        "insightnexus/__init__.py","insightnexus/quality.py","insightnexus/fixtures.py",
        "insightnexus/analytics.py","insightnexus/report.py",
        "tests/test_analytics.py","scripts/build_site.py","scripts/check_scope.py",
        "scripts/check_browser.py","scripts/check_docs.py","scripts/check_sarif.py","scripts/benchmark.py","scripts/check_source_archives.py",
        "docs/SOURCE_REVIEW.md","docs/METHODS.md","docs/ARCHITECTURE.md","docs/DEPLOYMENT.md",
        "docs/RELEASE_GATES.md","docs/RELEASE_NOTES.md","docs/SEO.md","docs/TESTING.md","docs/PRIVACY.md","docs/index.md",
        "assets/banner.svg",
        "LICENSE",
        "NOTICE.md",
        "CODE_OF_CONDUCT.md",
        "SUPPORT.md",
        "GOVERNANCE.md",
        "requirements-dev.txt",
        ".github/ISSUE_TEMPLATE/bug_report.yml",
        ".github/ISSUE_TEMPLATE/data_quality.yml",
        ".github/ISSUE_TEMPLATE/feature_request.yml",
        ".github/ISSUE_TEMPLATE/config.yml",
        ".github/pull_request_template.md",
        "docs/INSTALLATION.md",
        "docs/USER_GUIDE.md",
        "docs/VERIFY-A-SELECTION.md",
        "docs/API_REFERENCE.md",
        "docs/DATA_DICTIONARY.md",
        "docs/DATA_QUALITY.md",
        "docs/CONFIGURATION.md",
        "docs/ACCESSIBILITY.md",
        "docs/TROUBLESHOOTING.md",
        "docs/PERFORMANCE.md",
        "docs/WORKFLOWS.md",
        "docs/BRANDING.md",
        "docs/LIMITATIONS.md",
        "docs/RELEASE_PROCESS.md",
        "docs/SECURITY_MODEL.md",
        "docs/MAINTENANCE.md",
        "assets/overview.svg"}|{"site/"+p for p in STATIC}
    paths=set(subprocess.check_output(["git","ls-files","-z"],cwd=ROOT).decode().split("\0"))-{""}
    if paths-allowed:raise SystemExit("Unexpected tracked paths: "+repr(sorted(paths-allowed)))
    data=report()
    assert set(data)=={"schema","provenance","seed","start","end","domains"}
    assert data["provenance"]=="seeded synthetic fixtures; no original data"
    for name,labels in (("climate",REGIONS),("attendance",CLINICS),("retail",CATEGORIES)):
        domain=data["domains"][name]
        assert set(domain)=={"unit","metric","groups","quality"}
        assert [g["name"] for g in domain["groups"]]==list(labels)
        for group in domain["groups"]:
            assert set(group)=={"name","points"} and len(group["points"])==36
            for p in group["points"]:
                expected={"month","value","n"}|({"attended","mean_wait_days"} if name=="attendance" else set())
                assert set(p)==expected
        assert domain["quality"]["input"]==domain["quality"]["valid"]+domain["quality"]["excluded"]
    json.dumps(data,allow_nan=False)
    print(f"PASS tracked path scope ({len(paths)} files), aggregate schema and reconciliation")

if __name__=="__main__":check()
