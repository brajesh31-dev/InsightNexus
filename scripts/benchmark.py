"""Measure local synthetic report generation; no timing-based pass threshold."""
import hashlib
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter
import tracemalloc

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from insightnexus.report import encode

def main():
    expected = encode().encode("utf-8")
    times = []
    for _ in range(7):
        start = perf_counter()
        result = encode().encode("utf-8")
        times.append((perf_counter() - start) * 1000)
        assert result == expected
    tracemalloc.start()
    result = encode().encode("utf-8")
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert result == expected
    report = json.loads(result)
    count = sum(d["quality"]["input"] for d in report["domains"].values())
    print("BENCHMARK " + json.dumps({
        "fixture_rows": count,
        "repeats": len(times),
        "median_ms": round(median(times), 3),
        "peak_traced_bytes": peak,
        "report_bytes": len(result),
        "sha256": hashlib.sha256(result).hexdigest(),
        "python": sys.version.split()[0],
    }, sort_keys=True))

if __name__ == "__main__":
    main()
