"""Check the transcribed fields and the two repeated discrepancies.

Run from anywhere with Python 3.10+. Optional argument is a folder containing
the nine original files named as in sources.json. No network access.
Printed values require visual inspection at the given PDF pages.
"""

from pathlib import Path
from collections import Counter
import csv, hashlib, json, sys

root = Path(__file__).resolve().parent
source = json.loads((root / "sources.json").read_text())
lines = json.loads((root / "extracts.json").read_text())
rows = list(csv.DictReader((root / "audit.csv").open()))
assert len({(r["year"], r["nasa_line"]) for r in rows}) == len(rows) == 67
if len(sys.argv) > 1:
    for filename, meta in source.items():
        data = (Path(sys.argv[1]) / filename).read_bytes()
        assert hashlib.sha256(data).hexdigest() == meta["sha256"], filename
        if filename.startswith("g"):
            src = data.decode("ascii").splitlines()
            assert all(
                src[int(i) - 1] == line for i, line in lines[filename[1:5]].items()
            )


def fields(line):
    return dict(
        t=line[9:12],
        L=line[57:62].strip(),
        B=line[63:68].strip(),
        U=line[35:39].strip(),
        A=line[40:44].strip(),
    )


for r in rows:
    line = lines[r["year"]][r["nasa_line"]]
    assert int(line[12:20]) == int(r["group_id"])
    assert r["date"] == f"{line[:4]}-{int(line[4:6]):02d}-{int(line[6:8]):02d}"
    if r["field"] != "id":
        assert " ".join(fields(line)[k] for k in r["field"].split()) == r["old_value"]
    if r["status"] == "NASA differs from print":
        assert r["old_value"] != r["printed_value"] == r["ngdc"]
    if r["status"] == "NASA matches print":
        assert r["old_value"] == r["printed_value"] != r["ngdc"]

clock = [r for r in rows if r["date"] == "1918-04-14"]
assert len(clock) == 9 and {r["old_value"] for r in clock} == {"930"}
assert {r["printed_value"] for r in clock} == {"093"}
track = [r for r in rows if r["group_id"] == "8875"]
assert len(track) == 8
assert all(float(r["old_value"]) == -float(r["printed_value"]) > 0 for r in track)
assert lines["1918"]["1136"][24:] == lines["1918"]["1142"][24:]
print("Time displacement in hours", round((0.930 - 0.093) * 24, 3))
print(
    "Group 8875 mean latitude in print",
    sum(float(r["printed_value"]) for r in track) / 8,
)
print(Counter((r["year"], r["status"]) for r in rows))

if len(sys.argv) > 1:
    import runpy
    runpy.run_path(str(root / "screen.py"), run_name="__main__")
