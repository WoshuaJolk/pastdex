"""Read the supplied transcription or cross-check it against the original v1 ZIP."""
import csv
import hashlib
import io
import sys
from datetime import datetime, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile


def original_rows(path):
    raw = path.read_bytes()
    if hashlib.md5(raw, usedforsecurity=False).hexdigest() != "6f324374bd44a98e2343bff09793a3f7":
        raise ValueError("Expected the v1 archive at Zenodo 18461205")
    with ZipFile(io.BytesIO(raw)) as source:
        name, = [p for p in source.namelist() if p.lower().endswith(".xlsx") and not Path(p).name.startswith("._")]
        data = source.read(name)
    with ZipFile(io.BytesIO(data)) as book:
        sheets = ET.fromstring(book.read("xl/workbook.xml")).findall(".//{*}sheet")
        if sheets[1].get("name") != "TLE_SAOD_1750_2022":
            raise ValueError("Unexpected sheet order")
        strings = ["".join(e.itertext()) for e in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        cells = {}
        for c in ET.fromstring(book.read("xl/worksheets/sheet2.xml")).iterfind(".//{*}c"):
            v = c.findtext("{*}v")
            if v is not None:
                cells[c.get("r")] = strings[int(v)] if c.get("t") == "s" else v
    headers = [cells[f"{col}1"] for col in "ABCDE"]
    if headers != ["Date", "TLE_Luminosity", "TLE_SAOD_min", "TLE_SAOD_mid", "TLE_SAOD_max"]:
        raise ValueError("Unexpected column names")
    for row in (25, 28):
        for col in "BCDE":
            if not float(cells[f"{col}{row}"]) >= 0:
                raise ValueError("Check the neighboring rows")
    return [[str(row)] + [cells[f"{col}{row}"] for col in "ABCDE"] for row in (26, 27)]


def main():
    if len(sys.argv) > 2:
        raise SystemExit("Usage: python3 check.py [path-to-Zenodo-v1.zip]")
    with Path(__file__).with_name("accounts.csv").open(encoding="utf-8", newline="") as f:
        excerpt = list(csv.DictReader(f))
    rows = [[r[k] for k in ("row", "date", "luminosity", "min", "mid", "max")] for r in excerpt]
    if len(rows) != 2 or any(r[2:] != ["NaN"] * 4 for r in rows):
        raise ValueError("Check the two transcribed records")
    if len(sys.argv) == 2:
        if original_rows(Path(sys.argv[1])) != rows:
            raise ValueError("The workbook differs from the transcription")
        print("Original v1 workbook matches. Rows 25 and 28 contain numeric values.")
    else:
        print("Transcription only. Supply the original v1 ZIP to check the workbook.")
    start = datetime(1808, 5, 9, 12)
    first = start + timedelta(hours=13, minutes=58, seconds=40)
    last = start + timedelta(hours=15, minutes=31, seconds=36)
    if first.date() != last.date() or first.strftime("%d-%m-%Y") != rows[0][1]:
        raise ValueError("The astronomical date conversion disagrees with row 26")
    if datetime(1808, 11, 3).strftime("%d-%m-%Y") != rows[1][1]:
        raise ValueError("The diary date disagrees with row 27")
    print("Bogotá local apparent time", first, "to", last, "elapsed", last - first)
    for row in rows:
        print(*row)


if __name__ == "__main__":
    main()
