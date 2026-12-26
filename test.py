import json
from compare import compare, index
with open("sample.json") as f:
    rows = list(compare(*json.load(f)))
assert [r["delta_pp"] for r in rows] == [25,None,None]
assert rows[0]["a"] == 0 and rows[2]["b"] == 100
hour = "2026-01-01T00:00Z"
for bad in [[(hour,101)], [(hour,-1)], [(hour,True)], [(hour,0),(hour,5)],
            [("2026-01-01T00:00",10)]]:
    try:
        index(bad)
    except ValueError:
        continue
    raise AssertionError(bad)
print("PASS: time alignment, missing data, bounds, duplicates and offsets")
