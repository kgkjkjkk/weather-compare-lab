"""Offline comparison of hourly rain probability. Inputs are percentages."""
from datetime import datetime, timezone
import json
import sys


def index(rows):
    result = {}
    for stamp, value in rows:
        dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        if dt.tzinfo is None or dt.minute or dt.second or dt.microsecond:
            raise ValueError("offset-aware hour required")
        instant = dt.astimezone(timezone.utc)
        if instant in result:
            raise ValueError("duplicate instant")
        if value is not None and (type(value) not in (int, float) or not 0 <= value <= 100):
            raise ValueError("invalid percentage")
        result[instant] = value
    return result


def compare(first, second):
    a, b = index(first), index(second)
    for hour in sorted(a.keys() | b.keys()):
        x, y = a.get(hour), b.get(hour)
        yield dict(utc=hour.isoformat(), a=x, b=y,
                   delta_pp=None if None in (x, y) else abs(x-y))


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as f:
        print(json.dumps(list(compare(*json.load(f))), indent=2))
