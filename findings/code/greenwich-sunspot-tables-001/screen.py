"""Recompute the screen and controls from the six named text files.

Pass the folder of originals as the first argument. Run verify.py first
with the same argument to check hashes of all nine originals.
The seven nonstandard Z suffixes are logged and left out of the join.
"""

from pathlib import Path
import sys

inputs = Path(sys.argv[1])
outputs = {}
from datetime import date
from math import sin, cos, radians as R, atan2, degrees, hypot
from collections import defaultdict, Counter
from statistics import median


def wrap(x):
    return (x + 180) % 360 - 180


def disk(t):
    jd = t + 1721424.5
    T = (jd - 2451545) / 36525
    M = R(357.52911 + T * (35999.05029 - 0.0001537 * T))
    l = (
        280.46646
        + T * (36000.76983 + 0.0003032 * T)
        + (1.914602 - 0.004817 * T) * sin(M)
        + 0.019993 * sin(2 * M)
        + 0.000289 * sin(3 * M)
        - 0.00569
    )
    a = R(l - 73.6667 - 1.3958333 * (jd - 2396758) / 36525)
    return (
        degrees(atan2(-sin(a) * cos(R(7.25)), -cos(a))) - (jd - 2398220) * 360 / 25.38
    ) % 360, 7.25 * sin(a)


def project(lon, lat, b):
    c, s = cos(R(lat)), sin(R(lat))
    z = s * sin(R(b)) + c * cos(R(lon)) * cos(R(b))
    k = 1 / (1 - 0.00465 * z)
    return k * c * sin(R(lon)), k * (s * cos(R(b)) - c * cos(R(lon)) * sin(R(b)))


def rows(year):
    for i, l in enumerate((inputs / f"g{year}.txt").read_text().splitlines(), 1):
        assert len(l) == 74, l
        dt = date(year, int(l[4:6]), int(l[6:8]))
        t = dt.toordinal() + float(l[8:12])
        g = int(l[12:20].strip() or "0")
        r, p, L, B, C = [float(l[j : j + 5]) for j in (45, 51, 57, 63, 69)]
        yield dict(
            line=i,
            date=dt.isoformat(),
            t=t,
            g=g,
            r=r,
            p=p,
            L=L,
            B=B,
            C=C,
            A=int(l[40:44]),
            U=int(l[35:39]),
        )


def errors(v):
    l, b = disk(v["t"])
    x, y = project(v["C"], v["B"], b)
    p = R(v["p"])
    return wrap(v["L"] - v["C"] - l), hypot(x + v["r"] * sin(p), y - v["r"] * cos(p))


import csv, io, json


def ngdc(year):
    out = defaultdict(list)
    for i, l in enumerate(
        (inputs / (f"{year}.FIN" if year == 1917 else f"{year}.REV3.txt"))
        .read_text("latin1")
        .splitlines(),
        1,
    ):
        s = l[17:26].strip()
        if not s:
            continue
        try:
            g = int(s) if s.isdigit() else int(s[:-1]) * 100 + ord(s[-1].upper()) - 64
            t = date(year, 1, 1).toordinal() + float(l[8:16])
            v = dict(
                index=i,
                g=g,
                s=s,
                t=t,
                obs=l[7],
                L=float(l[41:48]),
                B=float(l[48:56].replace(" ", "")),
                U=int(l[56:63]),
                A=int(l[63:71]),
                p=float(l[32:41]),
                r=float(l[26:32]),
            )
            out[int(t), g].append(v)
        except ValueError:
            print("bad NGDC", i, repr(l))
    return out


def rate(b):
    return 14.44 - 2.13333 * sin(R(b)) ** 2 - 360 / 25.38


def predict(a, b, t):
    da = t - a["t"]
    db = b["t"] - t
    if not 0 < da <= 2.5 or not 0 < db <= 2.5:
        return None
    A = a["L"] + rate(a["B"]) * da
    D = wrap(b["L"] - rate(b["B"]) * db - A)
    if hypot(D, b["B"] - a["B"]) > 5:
        return None
    return ((A + D * da / (da + db)) % 360, (a["B"] * db + b["B"] * da) / (da + db))


def score(v, ab):
    ec, xy = errors(v)
    why = []
    if abs(ec) > 3:
        why.append("phase")
    if xy > 0.035:
        why.append("projection")
    info = dict(phase=ec, xy=xy)
    f = predict(*ab, v["t"]) if ab else None
    if f:
        l, b = disk(v["t"])
        x, y = project(wrap(f[0] - l), f[1], b)
        r = hypot(x + v["r"] * sin(R(v["p"])), y - v["r"] * cos(R(v["p"])))
        d = hypot(wrap(v["L"] - f[0]) * cos(R(f[1])), v["B"] - f[1])
        info.update(predL=f[0], predB=f[1], sky=r, separation=d)
        if d > 7 and r > 0.10:
            why.append("track")
        if v["C"] < ab[0]["C"] - 2 or v["C"] > ab[1]["C"] + 2:
            why.append("reversal")
    return why, info


def screen(year):
    nd = ngdc(year)
    raw = list(rows(year))
    rs = [v for v in raw if v["g"]]
    groups = defaultdict(list)
    days = defaultdict(list)
    for v in rs:
        groups[v["g"]].append(v)
        days[int(v["t"])].append(v)
    pairs = {
        c["line"]: (a, b)
        for gr in groups.values()
        for a, c, b in zip(gr, gr[1:], gr[2:])
    }
    counts = Counter(
        raw=len(raw),
        positive=len(rs),
        groups=len(groups),
        ngdc=sum(map(len, nd.values())),
    )
    checks = defaultdict(lambda: [0, 0])
    flags = []
    data = []
    for v in rs:
        i = v["line"]
        k = int(v["t"]), v["g"]
        ab = pairs.get(i)
        why, info = score(v, ab)
        controls = nd.get(k, [])
        n = controls[0] if len(controls) == 1 else None
        clean = n and all(v[j] == n[j] for j in ("t", "L", "B", "U", "A"))
        counts["joined"] += int(bool(n))
        counts["bracket"] += int("sky" in info)
        counts["one_day_code"] += int(v["g"] >= 10000)
        if n:
            for j in ("t", "L", "B", "U", "A"):
                counts["diff_" + j] += int(v[j] != n[j])
            if (
                abs(wrap(n["L"] - v["L"])) >= 0.5
                or abs(n["B"] - v["B"]) >= 0.5
                or n["B"] * v["B"] < 0
            ):
                why.append("coordinate")
            if n["A"] != v["A"] or abs(n["U"] - v["U"]) >= 5:
                why.append("area")
            if abs(n["t"] - v["t"]) > 0.2:
                why.append("clock")
        if clean:
            counts["matched"] += 1
            counts["clean_flags"] += bool(why)

            def test(name, w, anchors=ab):
                a = checks[name]
                a[1] += 1
                a[0] += bool(score(w, anchors)[0])

            for delta in (-1, 1):
                test(f"day{delta:+d}", dict(v, t=v["t"] + delta))
            for j in ("B", "C"):
                if v[j] != 0:
                    test("sign_" + j, dict(v, **{j: -v[j]}))
            if "sky" in info:
                other = [
                    w
                    for w in days[k[0]]
                    if w["g"] != v["g"]
                    and w["t"] == v["t"]
                    and w["line"] in pairs
                    and predict(*pairs[w["line"]], w["t"])
                ]
                if other:
                    w = min(
                        other,
                        key=lambda w: hypot(wrap(w["L"] - v["L"]), w["B"] - v["B"]),
                    )
                    test("nearest_swap", dict(v, g=w["g"]), pairs[w["line"]])
            if abs(v["C"]) >= 65:
                test("limb_day", dict(v, t=v["t"] + 1))
            if v["g"] >= 10000:
                test("single_day", dict(v, t=v["t"] + 1))
            if v["B"]:
                w = dict(v, B=-v["B"])
                x, z = project(w["C"], w["B"], disk(w["t"])[1])
                w.update(r=hypot(x, z), p=degrees(atan2(-x, z)) % 360)
                mirrored = tuple(dict(q, B=-q["B"]) for q in ab) if ab else None
                test("coherent_track_B", w, mirrored)
        record = dict(**v, **info, matched=bool(clean), why="|".join(why), ngdc=n)
        if why:
            flags.append(record)
        data.append(record)
    coherent = checks.pop("coherent_track_B")
    print(year, "coherent_track_B", coherent)
    assert coherent == summary[str(year)]["secondary"]["coherent_track_B"]
    print(year, counts, dict(checks), len(flags))
    for v in flags[:30]:
        print(
            v["line"],
            v["date"],
            v["g"],
            v["why"],
            v["L"],
            v["B"],
            v["A"],
            [v["ngdc"][j] for j in ("L", "B", "A")] if v["ngdc"] else "-",
        )
    out = io.StringIO()
    writer = csv.DictWriter(
        out,
        fieldnames="line date t g r p L B C A U phase xy predL predB sky separation matched why index s obs ng_t ng_L ng_B ng_A ng_U".split(),
    )
    writer.writeheader()
    for v in data:
        n = v["ngdc"] or {}
        row = {
            k: round(a, 6) if isinstance(a, float) else a
            for k, a in v.items()
            if k != "ngdc"
        }
        row.update(
            {
                ("ng_" + j if j in ("t", "L", "B", "A", "U") else j): n.get(j)
                for j in ("index", "s", "obs", "t", "L", "B", "A", "U")
            }
        )
        writer.writerow(row)
    outputs[f"rows{year}.csv"] = out.getvalue().encode()
    outputs[f"test{year}.json"] = json.dumps(
        dict(counts=counts, tests=checks, flags=flags), indent=2
    ).encode()


folder = Path(__file__).parent
summary = json.loads((folder / "summary.json").read_text())
audit = list(csv.DictReader((folder / "audit.csv").open()))
for year in (1917, 1919, 1918):
    screen(year)
    result = json.loads(outputs[f"test{year}.json"])
    for key in ["tests", "counts"]:
        assert result[key] == summary[str(year)][key]
    assert [v["line"] for v in result["flags"]] == [
        int(r["nasa_line"]) for r in audit if r["year"] == str(year)
    ]
print("All primary counts and review lists reproduced.")
