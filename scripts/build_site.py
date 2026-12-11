"""No archive access. Only explicit first-party assets and generated aggregates."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from insightnexus.report import encode

STATIC=("index.html","style.css","app.js","logo.svg","robots.txt","sitemap.xml")
NOTICES=("LICENSE","NOTICE.md")
ALLOWLIST=set(STATIC)|set(NOTICES)|{"aggregates.json","build-info.json"}

def build(output):
    output=Path(output)
    output.mkdir(parents=True,exist_ok=False)
    for name in STATIC:
        source=ROOT/"site"/name
        if not source.is_file() or source.is_symlink() or not source.resolve().is_relative_to(ROOT):
            raise ValueError(f"Invalid source {name}")
        shutil.copyfile(source,output/name)
    for name in NOTICES:
        source=ROOT/name
        if not source.is_file() or source.is_symlink() or not source.resolve().is_relative_to(ROOT):
            raise ValueError(f"Invalid notice {name}")
        shutil.copyfile(source,output/name)
    (output/"aggregates.json").write_text(encode(),encoding="utf-8")
    sha=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    (output/"build-info.json").write_text(json.dumps({"commit":sha,"scope":"synthetic-only"})+"\n")
    actual={p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()}
    if actual!=ALLOWLIST:raise ValueError(f"Unexpected output: {actual}")
    print("PASS synthetic-only artifact: "+", ".join(sorted(actual)))
    return sha

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("output",type=Path)
    build(parser.parse_args().output)
