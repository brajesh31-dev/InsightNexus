"""Validation helpers; never impute missing or malformed observations."""
from collections import Counter
from datetime import date
import math

def parse_date(value):
    if not isinstance(value, str) or len(value) != 10:
        raise ValueError("invalid_date")
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        raise ValueError("invalid_date") from None
    if parsed.isoformat() != value:
        raise ValueError("invalid_date")
    return parsed

def number(value, field):
    if value is None or value == "":
        raise ValueError("missing_" + field)
    if isinstance(value, bool):
        raise ValueError("invalid_" + field)
    try:
        result = float(value)
    except (ValueError, TypeError, OverflowError):
        raise ValueError("invalid_" + field) from None
    if not math.isfinite(result):
        raise ValueError("invalid_" + field)
    return result

def label(value, field, allowed):
    if not isinstance(value, str) or value not in allowed:
        raise ValueError("invalid_" + field)
    return value

def quality(total, valid, rejected):
    return {"input": total, "valid": valid, "excluded": total-valid,
            "reasons": dict(sorted(Counter(rejected).items()))}

def month_key(d):
    return d.strftime("%Y-%m")

def months(first, last):
    y,m = first.year,first.month
    while (y,m) <= (last.year,last.month):
        yield f"{y:04d}-{m:02d}"
        y,m = (y+1,1) if m==12 else (y,m+1)
