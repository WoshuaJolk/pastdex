"""Test the hemisphere of Greenwich group 8875 with the printed disk measures.

The daily tables give each group's distance from the center of the disk (in solar
radii) and its position angle from the Sun's north pole, eastward. Both depend on the
sign of the latitude. This script

1. calculates both for a southern and a northern group 8875 and compares them with the
   values read from the printed pages (measures.csv) and with NASA's g1919.txt;
2. compares NASA's disk positions with those in NOAA's REV3 tables for 1918 and 1919;
3. repeats step 2 with every NASA latitude reversed and its disk position recalculated;
4. calculates the position angle for the five flagged rows whose latitudes agree, and
   compares it with the printed page, REV3 and NASA (other_rows.csv).

Usage: python3 check_measures.py FOLDER
FOLDER holds g1918.txt, g1919.txt, 1918.REV3.txt and 1919.REV3.txt.
Only the standard library is needed.
"""
import csv
import datetime as dt
import hashlib
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

SHA256 = {
    "g1918.txt": "aeafdfc7a989b7080d405b75aa06bbc5d8afb5833275e541fb1c455d2587e13e",
    "g1919.txt": "83b483d9550c101cb5afa76c2ebecece65644f99988884372b2ab82f78932c61",
    "1918.REV3.txt": "e57a48a8e9dc5aa4f79dccde1f2852e22d075ea0b738781b550c0d175c7c2c68",
    "1919.REV3.txt": "29e13fff93ed3d6ff22e4230bbb7888a1a765635710184be7014baacb0da609c",
}
THRESHOLD = 0.04  # solar radii; fixed before the comparison was first run
REV3 = re.compile(r"^(\d{4})\d\d \w\s+(\d+\.\d+)\s+(\d{4})\s+(\d?\.\d+)\s+(\d+\.\d+)"
                  r"\s+(\d+\.\d+)\s+([-+]?)\s*(\d+\.\d+)")


def solar_b0(when):
    """Heliographic latitude of the disk center, degrees (Meeus, low precision)."""
    jd = when.toordinal() + 1721424.5 + (when.hour + when.minute / 60 + when.second / 3600) / 24
    c = (jd - 2415020) / 36525
    m = math.radians(358.47583 + 35999.04975 * c)
    sun = (279.69668 + 36000.76892 * c + (1.91946 - 0.004789 * c) * math.sin(m)
           + 0.020094 * math.sin(2 * m) + 0.000293 * math.sin(3 * m))
    node = 73.6667 + 1.3958333 * (jd - 2396758) / 36525
    return math.degrees(math.asin(math.sin(math.radians(sun - node)) * math.sin(math.radians(7.25))))


def disk(lat, cmd, b0):
    """Distance from disk center and position angle from the Sun's north pole."""
    lat, cmd, b0 = map(math.radians, (lat, cmd, b0))
    west = math.cos(lat) * math.sin(cmd)
    north = math.sin(lat) * math.cos(b0) - math.cos(lat) * math.cos(cmd) * math.sin(b0)
    return math.hypot(west, north), math.degrees(math.atan2(-west, north)) % 360


def separation(a, b):
    (r1, p1), (r2, p2) = a, b
    p1, p2 = math.radians(p1), math.radians(p2)
    return math.hypot(r1 * math.cos(p1) - r2 * math.cos(p2), r1 * math.sin(p1) - r2 * math.sin(p2))


def nasa(path, year):
    for number, line in enumerate(path.read_text().splitlines(), 1):
        v = line[24:].split()
        ident = line[12:22].strip()
        if len(v) < 9 or len(ident) != 6 or not ident.endswith("00"):
            continue  # days without spots, and lettered minor groups
        day = float(line[6:12])
        when = dt.datetime(year, int(line[4:6]), int(day)) + dt.timedelta(days=day % 1)
        yield dict(line=number, group=ident[:4], when=when, pos=(float(v[4]), float(v[5])),
                   l=float(v[6]), b=float(v[7]), cmd=float(v[8]))


def rev3(path, year):
    out = defaultdict(list)
    for line in path.read_text(errors="replace").splitlines():
        m = REV3.match(line)
        if m:
            date = dt.date(year, 1, 1) + dt.timedelta(days=int(float(m[2])))
            lat = float(m[8]) * (-1 if m[7] == "-" else 1)
            out[m[3], date].append(dict(pos=(float(m[4]), float(m[5])), l=float(m[6]), b=lat))
    return out


def main():
    folder = Path(sys.argv[1])
    for name, digest in SHA256.items():
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            sys.exit(f"{name} is not the version that was checked")

    print("Group 8875: distance and position angle")
    listed = {r["when"].date().isoformat(): r for r in nasa(folder / "g1919.txt", 1919) if r["group"] == "8875"}
    fit = defaultdict(list)
    with open(Path(__file__).with_name("measures.csv"), newline="") as f:
        for row in csv.DictReader(f):
            when = dt.datetime(1919, 1, 1) + dt.timedelta(days=float(row["greenwich_day"]))
            lat, cmd, b0 = abs(float(row["lat_printed_deg"])), float(row["cmd_deg"]), solar_b0(when)
            printed = float(row["dist_printed"]), float(row["angle_printed_deg"])
            south, north, listing = disk(-lat, cmd, b0), disk(lat, cmd, b0), listed[row["date"]]["pos"]
            for key, pair in (("print-south", (printed, south)), ("print-north", (printed, north)),
                              ("nasa-south", (listing, south)), ("nasa-north", (listing, north))):
                fit[key].append(separation(*pair))
            print(row["date"], *(f"{n} {p[0]:.3f} {p[1]:5.1f}" for n, p in
                                 (("print", printed), ("south", south), ("north", north), ("NASA", listing))), sep="  ")
    for key, values in fit.items():
        print(f"  {key}: separation {min(values):.4f} to {max(values):.4f} solar radii")

    for year in (1918, 1919):
        table = rev3(folder / f"{year}.REV3.txt", year)
        total = paired = caught = signs = 0
        flagged = []
        for r in nasa(folder / f"g{year}.txt", year):
            total += 1
            # Pair on group, date, longitude and size of latitude, so a changed sign does not lose the pair.
            hits = [q for q in table[r["group"], r["when"].date()]
                    if abs(abs(q["b"]) - abs(r["b"])) < 0.051 and abs(q["l"] - r["l"]) < 0.051]
            if len(hits) != 1:
                continue
            q, = hits
            paired += 1
            if separation(r["pos"], q["pos"]) > THRESHOLD:
                flagged.append((r, q))
            if q["b"] == r["b"] != 0:
                signs += 1
                caught += separation(disk(-r["b"], r["cmd"], solar_b0(r["when"])), q["pos"]) > THRESHOLD
        print(f"\n{year}: {paired} of {total} NASA rows paired with REV3, {len(flagged)} more than {THRESHOLD} apart")
        for r, q in flagged:
            kind = "latitude sign differs" if r["b"] * q["b"] < 0 else "same latitude"
            print(f"  line {r['line']}  group {r['group']}  {r['when']:%m-%d}  NASA {r['pos']} {r['b']:+}"
                  f"  REV3 {q['pos']} {q['b']:+}  {kind}")
        print(f"  control: {caught} of {signs} reversed and recalculated rows caught ({caught / signs:.1%})")

    print("\nFlagged rows with the same latitude: position angle")
    with open(Path(__file__).with_name("other_rows.csv"), newline="") as f:
        for row in csv.DictReader(f):
            year = int(row["date"][:4])
            r, = [r for r in nasa(folder / f"g{year}.txt", year)
                  if r["group"] == row["group"] and r["when"].date().isoformat() == row["date"]]
            angle = disk(r["b"], r["cmd"], solar_b0(r["when"]))[1]
            print(f"  {row['date']}  group {row['group']}  calculated {angle:.1f}  print {row['angle_printed_deg']}"
                  f"  REV3 {row['angle_rev3_deg']}  NASA {row['angle_nasa_deg']}")


if __name__ == "__main__":
    main()
