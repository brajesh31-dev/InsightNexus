import json
import sys
from pathlib import Path

def main():
    reports=list(Path(sys.argv[1]).rglob("*.sarif"))
    assert reports,"No SARIF reports"
    runs=0
    findings=[]
    for p in reports:
        for run in json.loads(p.read_text(encoding="utf-8"))["runs"]:
            runs+=1
            findings.extend(r.get("ruleId","unknown") for r in run.get("results",[]) if r.get("kind") not in ("pass","notApplicable"))
    assert runs,"No analysis runs"
    print(f"CodeQL local SARIF: {len(reports)} reports, {runs} runs, {len(findings)} findings")
    if findings:raise SystemExit("Review findings: "+", ".join(findings))
if __name__=="__main__":main()
