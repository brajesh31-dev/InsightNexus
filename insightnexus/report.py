"""Generate public aggregate data only."""
import json
from .fixtures import generate, SEED, START, END
from .analytics import climate, attendance, retail

def report(seed=SEED):
    fixture=generate(seed)
    return {"schema":1,"provenance":"seeded synthetic fixtures; no original data",
        "seed":seed,"start":START.isoformat(),"end":END.isoformat(),
        "domains":{"climate":climate(fixture["climate"]),
                   "attendance":attendance(fixture["attendance"]),
                   "retail":retail(fixture["retail"])}}

def encode():
    return json.dumps(report(),ensure_ascii=False,allow_nan=False,sort_keys=True,indent=2)+"\n"
