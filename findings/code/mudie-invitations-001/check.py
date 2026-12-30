"""Replay the Mudie invitation comparison from the CSV or add --live for Illinois checks.

Python 3.9+ standard library. Handwriting, party sizes and descriptions are
human-reviewable inputs from the linked scans. This script does no OCR.
"""
import argparse
import csv
import json
import time
from datetime import date
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError


def check_catalogue(records):
    seen = {}
    for row in records:
        url = row["metadata_url"]
        if url not in seen:
            time.sleep(1)
            with urlopen(url, timeout=40) as response:
                seen[url] = json.load(response)
        manifest = seen[url]
        fields = {x["label"]: x["value"] for x in manifest["metadata"]}
        assert fields["Identifier"] == row["item"]
        assert "public domain" in fields["Rights Description"].lower()
        page = manifest["sequences"][0]["canvases"][int(row["page"]) - 1]
        assert page["images"][0]["resource"]["@id"] == row["scan_url"]
        if row["catalogue"] == "declines":
            needle = {"hughes": "not being able to attend", "woolner": "declining"}[row["key"]]
            assert needle in fields["Description"], (row["key"], fields["Description"])
        elif row["catalogue"] != "undated":
            assert row["catalogue"].endswith(fields["Date"]), (row["key"], fields["Date"])
        if row["key"] in ("palgrave", "kingsley") and row["role"] == "candidate":
            print("Current attributed creator:", fields["Creator"])
    print(len(seen), "Illinois manifests checked, including page URLs and rights.")


def report(records):
    event = date.fromisoformat(next(r["reading_date"] for r in records if r["key"] == "guest"))
    print("Great Hall opening (Gregorian)", event, event.strftime("%A"))
    letters = [r for r in records if r["role"] == "candidate"]
    print(len(letters), "candidate letters")
    for r in letters:
        print(r["key"], r["catalogue"], "->", r["reading_date"], r["where_to_look"])
    # The register excerpt and the reply readings are separate rows. Match
    # exact normalised names and expected party size within the event month.
    # This is a consistency check on hand coding, not a blind classifier.
    listed = {r["writer_or_guest"]: r["places"] for r in records if r["role"] == "listed"}

    def agrees(r):
        if r["reply"] != "accept" or not r["places"]:
            return False
        written = date.fromisoformat(r["reading_date"])
        return (event.replace(day=1) <= written <= event
                and listed.get(r["writer_or_guest"]) == r["places"])

    changes = [r for r in letters if r["catalogue"] == "declines" and agrees(r)]
    print(len(changes), "apparent reversals:", [(r["key"], int(r["places"])) for r in changes])
    for role in ("positive", "negative"):
        controls = [r for r in records if r["role"] == role]
        hits = [r["key"] for r in controls if agrees(r)]
        print(role, "accepted and listed:", len(hits), "of", len(controls), hits)
    # A list match on its own can be misleading. Collins's later apology
    # has the same author as an acceptance but fails the dated reply test.
    for r in records:
        if r["role"] == "counterexample":
            print("Name only:", r["writer_or_guest"] in listed, "full match:", agrees(r))
    # Address periods from DCP letter 13828, note 1. Marriage from Finkelstein.
    horizons = [(date(1842, 10, 1), date(1846, 4, 30)),
                (date(1855, 10, 1), date(1869, 3, 31))]
    wedding = date(1847, 4, 20)
    days = [date(y, 12, 10) for start, end in horizons for y in range(start.year, end.year+1)
            if start <= date(y, 12, 10) <= end]
    keep = [d.year for d in days if d >= wedding]
    print("Darwin, 10 December:", len(days), "possible years before marriage check.")
    print("Excluded:", [d.year for d in days if d < wedding])
    print("If the recipients are correctly identified:", len(keep), "possible years", keep)
    print("Years matching Sala's Thursday 13th and Collins's Monday 17th:",
          [y for y in keep if date(y, 12, 13).weekday() == 3 and date(y, 12, 17).weekday() == 0])
    print("Darwin gives neither weekday.")


def openalex():
    """Repeat the limited title screen in notes.md. Results can change."""
    from urllib.parse import urlencode
    notes = Path(__file__).with_name("notes.md").read_text(encoding="utf-8")
    for line in notes.splitlines():
        if not line.startswith('| "'):
            continue
        query = line.split("|")[1].strip()
        params = urlencode({"search": query, "per-page": 25, "select": "title,doi"})
        time.sleep(1)
        with urlopen("https://api.openalex.org/works?" + params, timeout=30) as response:
            result = json.load(response)
        print(query, len(result["results"]), "of", result["meta"]["count"])
        for work in result["results"]:
            print(" ", work["title"], work["doi"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Compare with live Illinois metadata")
    parser.add_argument("--openalex", action="store_true", help="Repeat the OpenAlex title search")
    args = parser.parse_args()
    with Path(__file__).with_name("evidence.csv").open(encoding="utf-8", newline="") as f:
        data = list(csv.DictReader(f))
    report(data)
    if args.live:
        check_catalogue(data)
    if args.openalex:
        try:
            openalex()
        except (URLError, TimeoutError, ValueError) as error:
            raise SystemExit(f"OpenAlex search incomplete ({error}). "
                             "Remaining results are unknown. See notes.md for the dated screen.")
