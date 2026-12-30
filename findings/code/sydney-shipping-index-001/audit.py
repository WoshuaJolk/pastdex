"""Check the Ozlists year pattern. Python 3.10+ standard library only.

Default: recompute locally. --live queries the index once per search term and
compares the derived rows with the snapshot. --write refreshes both CSVs.
No source pages or passenger details are written to disk.
"""
import argparse
import csv
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
import re
import time
from urllib.parse import quote_plus
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
URL = "https://www.ozlists.com/gazettes/index.php?showall=yes&surname={}&submitted=yes"
# First occurrence of each vessel in the Mariners list for January 1845.
NAMES = """Elizabeth|Louisa|Martha and Elizabeth|Mary Ann|Columbian|Victor|Agincourt|William|Fame|James Watt|Levant|Rose|Franklin|Comet|Margaret|Faune|Sir Robert Peel|Munford|Velocity|Midlothian|Autumnus|Shamrock|Christina|Palistine|Waterlily|Clarksone|Heroin""".split("|")
SHORT = {"Martha and Elizabeth": "Martha", "Sir Robert Peel": "Robert Peel",
         "Palistine": "Palest", "Waterlily": "Water", "Clarksone": "Clarkson"}
INITIAL = [SHORT.get(n, n) for n in NAMES]
EXTRA = ["Lady", "Queen", "Thomas", "John", "Prince", "Duke", "Royal"]
PILOT = {"velocity", "midlothian", "mary ann"}
SOURCE = re.compile(r"(\d+)(?:st|nd|rd|th)?[\s.]+([a-zA-Z]+)[\s.]*1845", re.I)


class Table(HTMLParser):
    """Only data cells. Ignore all the non-table text on the results page."""
    def __init__(self):
        super().__init__()
        self.rows, self.cell = [], None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        elif tag == "td":
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        if tag == "td":
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row:
            if len(self.row) != 10:
                if "No matching records" not in str(self.row):
                    raise ValueError("Unexpected table shape")
            else:
                self.rows.append(tuple(self.row))


def month(s):
    return "jan feb mar apr may jun jul aug sep oct nov dec".split().index(s[:3].lower()) + 1


def fetch(term):
    time.sleep(2)
    with urlopen(URL.format(quote_plus(term)), timeout=45) as response:
        return response.read().decode("utf-8")


def extract(read=fetch):
    # Compare the full ten cells before discarding all personal information.
    seen, initial_names, result, ids = set(), set(), [], {}
    for term in INITIAL + EXTRA:
        print("Query", term, flush=True)
        page = read(term)
        if 'class="results"' not in page or "[Next]" in page:
            raise ValueError("Incomplete or missing search results for " + term)
        table = Table()
        table.feed(page)
        for pos, row in enumerate(table.rows, start=1):
            status, day, mon, year, vessel, _, _, _, source, _ = row
            if status not in ("A", "D"):
                continue
            name = " ".join(vessel.casefold().replace("&", "and").split())
            if term in INITIAL:
                initial_names.add(name)
            if row in seen or "1845" not in source:
                continue
            seen.add(row)
            match = SOURCE.match(source)
            if not match:
                raise ValueError("Unrecognised issue date " + source)
            issue = date(1845, month(match[2]), int(match[1]))
            if issue.month > 6:
                continue
            event = date(int(year), month(mon), int(day))
            if name in PILOT:
                group = "pilot"
            elif name in {n.casefold() for n in NAMES}:
                group = "january"
            elif term in EXTRA:
                group = "extra"
            else:
                group = "other"
            result.append(dict(term=term, position=pos, group=group,
                               new_name=int(name not in initial_names),
                               vessel_id=ids.setdefault(name, len(ids) + 1),
                               status=status, event=event.isoformat(), issue=issue.isoformat()))
    return result


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read_csv(path):
    with path.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def strings(rows):
    return [{k: str(v) for k, v in r.items()} for r in rows]


def check_examples(data):
    # Manual readings of two NSW forms. Match duplicate voyages on departure
    # day, without using arrival day. Separate this from the year anomaly test.
    reports = {"1844-12-27": "1845-01-01", "1845-01-16": "1845-01-21"}
    # Departure phrases in Ozlists, converted to absolute dates. Results are
    # numbered from one, excluding column headings.
    sailing = {2: "1844-12-27", 4: "1845-01-16"}
    boats = [r for r in data if r["term"] == "James Watt" and
             int(r["position"]) in sailing and r["status"] == "A"]
    matched = [(r, expected) for r in boats for out, expected in reports.items()
               if sailing[int(r["position"])] == out]
    print("James Watt report agreements", sum(r["event"] == expected for r, expected in matched),
          "of", len(matched), "crossed pairings rejected", len(boats) * len(reports) - len(matched))
    # Indexed source and destination evidence play different roles. The
    # Auckland Times supplied the arrival date, not a Sydney departure date.
    lady = next(r for r in data if r["term"] == "Lady" and int(r["position"]) == 67)
    arrival = date(1845, 3, 21)
    depart = date.fromisoformat(lady["event"])
    print("Lady Leigh", depart, "source label", lady["issue"], "Auckland", arrival,
          "elapsed days as indexed", (arrival - depart).days,
          "and with issue year", (arrival - depart.replace(year=1845)).days)


def analyse(data):
    check_examples(data)
    forms = read_csv(HERE / "forms.csv")
    for form in forms:
        related = [r for r in data if r["term"] == form["oz_term"] and
                   str(r["position"]) == form["oz_position"]]
        if len(related) != 1 or related[0]["status"] != "A" or related[0]["event"] != form["arrival"]:
            raise ValueError("Arrival cross-check failed for " + form["vessel"])
        print(form["vessel"], "report", form["report_no"], form["arrival"],
              form["field"], form["listed"], "to", form["proposed"])
        if form["field"] == "sailing date":
            for field in ("listed", "proposed"):
                days = date.fromisoformat(form["arrival"]) - date.fromisoformat(form[field])
                print(field, "elapsed days", days.days)
    selected = []
    for row in data:
        issue = date.fromisoformat(row["issue"])
        event = date.fromisoformat(row["event"])
        lag = (issue - event.replace(year=issue.year)).days
        selected.append(dict(row, lag=lag, month=issue.month, year=event.year,
                             quarter=(issue.month - 1) // 3 + 1))
    eligible = [r for r in selected if r["year"] in (1844, 1845) and 0 <= r["lag"] <= 14]

    def counts(label, records):
        freq = Counter((r["quarter"], r["status"], r["year"]) for r in records)
        print(label, sorted(freq.items()))

    print(len(INITIAL), "original terms and", len(EXTRA), "extra terms")
    print("Eligible", len(eligible), "of", len(data))
    counts("All", eligible)
    for g in ["pilot", "january", "other", "extra"]:
        counts(g, [r for r in eligible if r["group"] == g])
    counts("Names absent from all original results", [r for r in eligible if int(r["new_name"])])
    counts("Seven days", [r for r in eligible if r["lag"] <= 7])
    counts("No date window or event-year filter", selected)
    counts("One per vessel, status and date",
           {(r["vessel_id"], r["status"], r["event"]): r for r in eligible}.values())
    first = [r for r in eligible if r["quarter"] == 1 and r["status"] == "D"]
    print("First quarter departures", len({r["vessel_id"] for r in first}), "vessel names,",
          len({r["issue"] for r in first}), "issue dates, lag range after shifting year",
          min(r["lag"] for r in first), max(r["lag"] for r in first))
    flags = sum(r["year"] == 1844 for r in first)
    print("Batch", flags, "year flags and", len(forms), "form checks =", flags + len(forms))
    monthly = Counter((r["month"], r["status"], r["year"]) for r in eligible)
    return [dict(month=m, departures1844=monthly[m, "D", 1844],
                 departures1845=monthly[m, "D", 1845], arrivals1845=monthly[m, "A", 1845])
            for m in range(1, 7)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows_path, chart_path = HERE / "sample.csv", HERE / "months.csv"
    rows = extract() if args.live or args.write else read_csv(rows_path)
    chart = analyse(rows)
    if args.write:
        write(rows_path, rows)
        write(chart_path, chart)
    elif strings(rows) != read_csv(rows_path) or strings(chart) != read_csv(chart_path):
        raise SystemExit("Data differ from the snapshot. Check index changes and result order.")
    else:
        print("Matches the included files.")
