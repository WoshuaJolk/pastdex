"""Replay the two frozen selection rules. Python 3.11+, standard library.
Print counts and check the companion aggregate CSV against a fresh pinned download.
Only group boundaries and signs in words are used. No translations are inputs.
"""

import collections as c
import csv
import hashlib
import json
import random
import re
import sys
import tempfile
import unicodedata as u
import urllib.request
from dataclasses import dataclass
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
url = "https://raw.githubusercontent.com/mwenge/lineara.xyz/9c81beba669a4ffec3f5b29d4e7748d02c060eff/LinearAInscriptions.js"


def read(temp):
    file = Path(temp) / "input.js"
    if not file.exists():
        urllib.request.urlretrieve(url, file)
    assert (
        hashlib.sha256(file.read_bytes()).hexdigest()
        == "9a14cc300201ac8ed07563c09b92142ab59de91a74e646b2e743ca6aeb695f5e"
    )
    s = file.read_text(encoding="utf8").split("new Map(")[1].split("]);")[0]
    pairs = json.loads(
        re.sub(
            r",(?=\s*\])",
            "",
            s.replace(r"\u{1076b}", chr(0x1076B)).rstrip().rstrip(","),
        )
        + "]"
    )
    return {
        k: v
        for k, v in pairs
        if v["support"] == "Tablet"
        and re.match("^[A-Z]+[0-9]", k)
        and v["site"].strip()
        and "?" not in v["site"]
        and "unknown" not in v["site"].lower()
    }


def sign(x):
    return u.name(x).split()[-1]


def group(w):
    return w and all(0x10600 <= ord(x) <= 0x10736 and u.name(x, "") for x in w)


def num(w):
    return w and all(0x10107 <= ord(x) <= 0x10133 for x in w)


@dataclass(frozen=True)
class Row:
    face: str
    idx: int
    word: str
    hit: int

    @property
    def obj(self):
        return re.sub("(?<=\\d)[a-z.]+$", "", self.face)

    @property
    def site(self):
        return re.match("[A-Z]+", self.face)[0]

    @property
    def family(self):
        return "single" if len(self.word) == 1 else "final"

    @property
    def label(self):
        return sign(self.word[-1])


def extract(records):
    for k, v in records.items():
        tokens = [(i, w) for i, w in enumerate(v["words"]) if w not in ("\n", "𐄁")]
        for (i, w), (j, z) in zip(tokens, tokens[1:]):
            if group(w) and (num(z) or group(z)):
                yield Row(k, i, w, int(num(z)))


def groupby(rows, key):
    d = c.defaultdict(list)
    for r in rows:
        d[key(r)].append(r)
    return d


def rate(rows):
    return sum(r.hit for r in rows) / len(rows) if rows else 0


def count(rows):
    return f"{sum(r.hit for r in rows)}/{len(rows)}"


def select(rows):
    return sorted(
        s
        for s, g in groupby(rows, lambda r: r.label).items()
        if len(g) >= 6
        and len({r.obj for r in g}) >= 4
        and rate(g) >= 0.75
        and rate(g) > rate(rows)
    )


def test(rows, pred):
    yes = [r for r in rows if pred(r)]
    no = [r for r in rows if not pred(r)]
    # Integer weights for sampling k positions from n without replacement.
    # Convolving the per-object distributions conditions on each object's
    # actual number of integer positions. The upper tail includes ties.
    dist = {0: 1}
    best = Fraction(1)
    informative = 0
    for g in groupby(rows, lambda r: r.obj).values():
        n = len(g)
        m = sum(r.hit for r in g)
        k = sum(map(pred, g))
        # Cross-check the smallest attainable tail independently. The smaller
        # set must be contained in the larger for the maximum to be reached.
        best *= Fraction(comb(max(k, m), min(k, m)), comb(n, min(k, m)))
        ways = {
            i: comb(m, i) * comb(n - m, k - i)
            for i in range(max(0, k + m - n), min(k, m) + 1)
        }
        informative += len(ways) > 1
        d = c.Counter()
        for a, b in dist.items():
            for x, y in ways.items():
                d[a + x] += b * y
        dist = d
    assert best == Fraction(dist[max(dist)], sum(dist.values()))
    hits = sum(r.hit for r in yes)
    p = Fraction(sum(v for k, v in dist.items() if k >= hits), sum(dist.values()))
    exp = sum(k * v for k, v in dist.items()) / sum(dist.values())
    print(
        count(yes),
        "vs",
        count(no),
        "exp",
        round(exp, 3),
        "p",
        round(float(p), 6),
        "varying objects",
        informative,
        "hit sites",
        dict(c.Counter(r.site for r in yes if r.hit)),
    )
    return [
        count(yes),
        count(no),
        informative,
        format(exp, ".2f"),
        str(p),
        max(dist),
        str(best),
        len({r.site for r in yes if r.hit}),
    ]


commodities = {"AB120", "AB131A", "A302", "AB030"}


def positive(rows):
    return test(rows, lambda r: r.family == "single" and r.label in commodities)


def replay():
    with tempfile.TemporaryDirectory() as temp:
        rec = read(temp)
    ht = {k: v for k, v in rec.items() if k.startswith("HT")}
    other = {k: v for k, v in rec.items() if not k.startswith("HT")}
    train = list(extract(ht))
    print("Training:", len(ht), "faces", count(train), "integer transitions")
    assert count([r for r in train if r.face == "HT1"]) == "5/6"
    chosen = {fam: select(g) for fam, g in groupby(train, lambda r: r.family).items()}
    hold = list(extract(other))
    print(
        "Other:",
        len(other),
        "faces,",
        len({r.face for r in hold}),
        "usable,",
        len({r.obj for r in hold}),
        "objects,",
        len({r.site for r in hold}),
        "site codes",
    )
    print(
        "Integer positions:",
        count(hold),
        "eligible,",
        sum(bool(num(w)) for v in other.values() for w in v["words"]),
        "clean integers total",
    )
    print(
        "Selected positions before integers:",
        sum(r.hit for r in hold if r.label in chosen[r.family]),
    )
    print("Control with familiar labels, all groups:")
    control = positive(hold)
    output = [
        [
            "class",
            "sign_or_test",
            "training",
            "selected_hits",
            "other_hits",
            "varying_objects",
            "expected_hits",
            "upper_tail",
            "maximum_hits",
            "minimum_tail",
            "sites_with_hits",
        ],
        ["both", "control", "-", *control],
    ]
    passed = 0
    for fam, pick in chosen.items():
        t = [r for r in train if r.family == fam]
        rows = [r for r in hold if r.family == fam]
        selected = lambda r: r.label in pick
        print(fam, "training baseline", count(t), "held out", count(rows))
        for name in ["pooled"] + pick:
            pred = selected if name == "pooled" else lambda r: r.label == name
            print(name, end=" ")
            results = test(rows, pred)
            output.append([fam, name, count([r for r in t if pred(r)]), *results])
            # Individual tests must also show hits on at least two other sites.
            if (
                name != "pooled"
                and Fraction(results[4]) <= Fraction(1, 20 * sum(map(len, chosen.values())))
                and results[-1] >= 2
            ):
                passed += 1
        big = c.Counter(r.site for r in rows).most_common(1)[0][0]
        for name, subset in [
            ("omit " + big, [r for r in rows if r.site != big]),
            (
                "first per word per tablet",
                [g[0] for g in groupby(rows, lambda r: (r.obj, r.word)).values()],
            ),
            ("raw layers agree", [r for r in rows if same(rec[r.face])]),
        ]:
            output.append([fam, name, "-", *test(subset, selected)])
        rng = random.Random(361)
        fake = []
        for g in groupby(rows, lambda r: r.obj).values():
            flags = [r.hit for r in g]
            rng.shuffle(flags)
            fake.extend(Row(r.face, r.idx, r.word, h) for r, h in zip(g, flags))
        print("Shuffled within each object")
        output.append([fam, "shuffled", "-", *test(fake, selected)])
    print("Individual passes:", passed)
    print("Retrospective check of attainable thresholds with fixed margins")
    for name, keys in chosen.items():
        print(name, len(keys), "signs")
    print(
        "Tests with attainable threshold:",
        sum(
            row[1] in chosen.get(row[0], [])
            and Fraction(row[-2]) <= Fraction(1, 20 * sum(map(len, chosen.values())))
            for row in output[1:]
        ),
    )
    print(
        "Best individual tail:",
        min((Fraction(r[-2]), r[1]) for r in output[1:] if r[1] in chosen.get(r[0], [])),
    )
    return [[str(x) for x in row] for row in output]


def same(record):
    clean = lambda s: re.sub(r"[\s𐄁—]", "", s)
    return clean(record.get("transcription", "")) == clean("".join(record["words"]))


if __name__ == "__main__":
    output = replay()
    if "--csv" in sys.argv:
        with (ROOT / "counts.csv").open("w", newline="", encoding="utf8") as f:
            csv.writer(f, lineterminator="\n").writerows(output)
    with (ROOT / "counts.csv").open(encoding="utf8") as f:
        assert list(csv.reader(f)) == output
    print("Aggregate table matches.")
