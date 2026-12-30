"""Targeted replication against live Old Bailey Online records, Python 3.11+.

Use for non-commercial research. No credentials, image downloads or local caches.
A failed check may mean the archive has changed. Compare the linked scans by
eye before inferring any error. This checks six claims, not a rate of errors.
"""
import csv
import json
import random
import re
import time
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
from functools import cache
from pathlib import Path
from urllib.request import Request, urlopen

API = "https://www.dhi.ac.uk/api-proto/view/oldbailey_record_single?idkey={}&text="


@cache
def record(trial):
    time.sleep(0.7)
    req = Request(API.format(trial), headers={
        "User-Agent": "OldBaileyTextCheck/1.0 (noncommercial historical research)"
    })
    with urlopen(req, timeout=45) as response:
        data = json.load(response)["hits"]["hits"][0]["_source"]
    if data["idkey"] != trial:
        raise ValueError(f"Different record returned for {trial}")
    root = ET.fromstring(data["xml"])
    for p in root.iter("xptr"):
        if p.get("type") == "pageFacsimile":
            p.tail = " PAGEBREAK" + p.get("doc") + " " + (p.tail or "")
    chunks = re.split(r"PAGEBREAK([0-9]+)", " ".join(root.itertext()))
    pages = {int(doc[-4:]): re.findall(r"[^\W_]+", block.lower())
             for doc, block in zip(chunks[1::2], chunks[2::2])}
    return pages, data


def grams(words):
    return set(zip(*(words[k:] for k in range(8))))


def matches(a, b):
    return SequenceMatcher(a=a, b=b, autojunk=False)


def check(row):
    trial = row["trial"].split("/")[-1]
    other = row["comparison_record"].split("/")[-1]
    pages, data = record(trial)
    source, original = record(other)
    for key, url in row.items():
        if key.endswith("_scan") and url:
            assert url in (original if key == "comparison_scan" else data)["images"]
    a = source[int(Path(row["comparison_scan"]).stem[-4:])]
    b = pages[int(Path(row["flagged_scan"]).stem[-4:])]
    c = pages[int(Path(row["next_scan"]).stem[-4:])]
    m = matches(a, b).find_longest_match()
    h, k = grams(a), grams(b)
    common = len(h & k)
    print(f"{trial}: {len(a)} vs {len(b)} tokens, longest {m.size}, "
          f"shared 8-word sequences {common}/{min(len(h), len(k))}")
    year = trial[1:5]
    if year in ("1873", "1879"):
        assert common >= 0.65 * min(len(h), len(k))
    else:
        assert m.size >= 30
    if year == "1811":
        assert len(a) == len(b) == 1168
        assert sum(x == y for x, y in zip(a, b)) == 1167
        assert "iron" in c and "guilty" in c and "22" in c
        assert "WRIGHT" in data["title"] and "House of correction" in data["metadata"]
        links = ET.fromstring(data["xml"]).findall('.//join[@result="defendantPunishment"]')
        assert {link.get("targets") for link in links} == {
            f"{trial}-defend183 {trial}-punish{n}" for n in (72, 73)
        }
    elif year in ("1860", "1908"):
        assert m.a + m.size == len(a) and m.b + m.size == len(b)
        assert (m.b, m.size) == {"1860": (812, 176), "1908": (579, 523)}[year]
        print("  extra passage starts at zero-based offset", m.b)
    elif year == "1873":
        assert (len(a), len(b), common) == (724, 726, 679)
        assert c[:3] == ["looking", "for", "him"]
        assert all("locomotion" not in p for p in pages.values())
    elif year == "1879":
        assert a == b and len(b) == 724
        text = " ".join(word for p in pages.values() for word in p)
        for name in ("alfred brown", "bruce john capell", "jane ludgate", "caroline hodgson"):
            assert name not in text
    elif year == "1909":
        assert m.b == 96 and m.a == 0
        same = sum(g.size for g in matches(a, b[m.b:]).get_matching_blocks())
        assert (len(a), len(b[m.b:]), same) == (580, 581, 578)
        print("  aligned tokens", same, "after offset", m.b)
    else:
        raise ValueError(trial)
    shuffled = b.copy()
    random.Random(516).shuffle(shuffled)
    assert matches(a, shuffled).find_longest_match().size < 30
    assert len(h & grams(shuffled)) < 0.65 * min(len(h), len(grams(shuffled)))


def main():
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable assertions.")
    with Path(__file__).with_name("cases.csv").open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    assert len({row["trial"] for row in rows}) == len(rows) == 6
    for row in rows:
        check(row)
    print("All six checks passed. No shuffled pair met either threshold.")
    # A repeat actually seen twice in print, then a version-sensitive negative.
    for t, n, s, k, expected in [
        ("t18110220-18", 12, "t18110220-65", 41, 222),
        ("t18620922-990", 70, "t18620922-996", 90, 5),
    ]:
        length = matches(record(t)[0][n], record(s)[0][k]).find_longest_match().size
        print("Control", t, s, "longest match", length)
        assert length == expected


if __name__ == "__main__":
    main()
