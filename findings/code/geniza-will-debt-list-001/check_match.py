#!/usr/bin/env python3
"""Reproduce the numbers in geniza-will-debt-list-001.

Needs checkouts of two Princeton Geniza Project repositories (CC BY-NC 4.0, not copied here):
  https://github.com/princetongenizalab/pgp-text       at 4a3f8a42b2afe78f7a2294b0f9ef6ac71cd1c5fb
  https://github.com/princetongenizalab/pgp-metadata   at f12cb364c3cccebca6ecc9e607532bc2d5444eda

  python3 check_match.py PGP_TEXT_DIR PGP_METADATA_DIR
"""
import collections
import csv
import itertools
import math
import pathlib
import random
import re
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor

LIST, WILL = 4287, 4321
SEEDS = [3, 11, 23, 37, 51]
ARABIC = dict(zip("ابتثجحخدذرزسشصضطظعغفقكلمنهويىةءأإآؤئ", "אבתתגחכדדרזסשצצטטעגפקכלמנהוייהאאאאוי"))
FINALS = dict(zip("ךםןףץ", "כמנפצ"))
MARKERS = set("בנ בר אבו בו אבי בנת אבנ זוגה אכו אמ אבנה צהר".split())

# Amounts were typed in by hand from Goitein's transcription on the Princeton site, then compared with the photographs.
# (debtor, corrected amount in the list, first amount if struck out, amount in the will, words that must stand in the will)
ENTRIES = [
    ("Baha b. Mufaddal ha-Kohen Ibn al-Dimyati", 26, None, None, None),
    ("Mansur b. al-Na'ila", 14, 24, 14, "אלנאילה עינא ארבעה עשר"),
    ("Futuh al-Qalyubi", 6, None, None, "וענד פתוח בנ"),
    ("Abu l-Faraj b. al-Kabina, with Indian indigo", 28, None, 28, "ניל הנדי תמאניה ועשרינ"),
    ("Abu l-Faraj b. Duwayra", 8, None, 8, "תמאניה דנא וענד סיד"),
    ("Sayyid al-Ahl al-Qahiri (dirhams)", 80, None, None, "וענד סיד אלאהל אלקאהרי"),
    ("Abu l-Hasan al-Tilmidh al-Qahiri (dirhams)", 60, None, 60, "ורקא סתונ דרהמא"),
    ("Makarim al-Mahalli b. Jaja", 40, 60, None, "וענד מכארמ אלמחלי"),
    ("Mu'ammar al-Qalyubi", 76, 80, 76, "אלקליובי עינא סתה וסבעינ"),
    ("Abu l-Rida b. al-Shulayshi", 3, None, None, None),
    ("Mufaddal b. Abu Ghalib the physician", 3, None, None, None),
]


def norm(text):
    out = []
    for c in unicodedata.normalize("NFKD", re.sub(r"[\[\]()<>{}⟦⟧/\\?!]", "", text)):
        c = ARABIC.get(c, c)
        c = FINALS.get(c, c)
        if "א" <= c <= "ת":
            out.append(c)
        elif unicodedata.category(c) != "Mn" and c not in "'׳״\"`":
            out.append(" ")
    return "".join(out)


def load(text_dir, meta_dir):
    csv.field_size_limit(10**9)
    with open(pathlib.Path(meta_dir, "data/documents.csv"), newline="", encoding="utf-8-sig") as handle:
        docs = {int(row["pgpid"]): row for row in csv.DictReader(handle)}
    words = collections.defaultdict(list)
    for path in sorted(pathlib.Path(text_dir).glob("[0-9]*/*/*_transcription.txt")):
        words[int(re.match(r"PGPID(\d+)_", path.name).group(1))].append(norm(path.read_text(encoding="utf-8")).split())
    return docs, dict(words)


def name_phrases(words, freq):
    """2-4 word phrases with a name marker or a nisba (al-...i), at least one word of which is in 40 documents or fewer."""
    found = set()
    for size in (2, 3, 4):
        for k in range(len(words) - size + 1):
            w = words[k:k + size]
            if w[-1] in MARKERS or not any(x in MARKERS or re.fullmatch("אל..+י", x) for x in w):
                continue
            content = [x for x in w if x not in MARKERS and len(x) >= 3]
            if len(content) >= 2 and min(freq[x] for x in content) <= 40:
                found.add(" ".join(w))
    return found


def plain_phrases(words):
    out = set()
    for size in (2, 3):
        for k in range(len(words) - size + 1):
            w = words[k:k + size]
            if sum(len(x) >= 3 for x in w) >= 2 and sum(map(len, w)) >= 8:
                out.add(" ".join(w))
    return out


def linked(docs, a, b):
    """The catalogue already connects them: same shelfmark, or one description cites the other."""
    if a not in docs or b not in docs:
        return True
    marks = [set(s.strip() for s in docs[i]["shelfmark"].split(" + ")) for i in (a, b)]
    if marks[0] & marks[1]:
        return True
    for x, y, yid in ((a, b, b), (b, a, a)):
        text = docs[x]["description"]
        names = set(s.strip() for s in docs[y]["shelfmark"].split(" + ")) | set(s.strip() for s in docs[y]["shelfmarks_historic"].split(";"))
        if re.search(rf"\b{yid}\b", text) or any(len(s) > 5 and s in text for s in names):
            return True
    return False


def search(args):
    docs, words, seed = args
    freq = collections.Counter(w for texts in words.values() for w in set(itertools.chain(*texts)))
    rng, index = random.Random(seed), collections.defaultdict(set)
    for doc, texts in words.items():
        for text in texts:
            text = list(text)
            if seed is not None:
                rng.shuffle(text)
            for phrase in name_phrases(text, freq):
                index[phrase].add(doc)
    pairs = collections.defaultdict(set)
    for phrase, found in index.items():
        if len(found) == 2:
            pairs[tuple(sorted(found))].add(phrase)
    unlinked, known = [], 0
    for (a, b), phrases in pairs.items():
        phrases = [g for g in phrases if not any(g != h and g in h for h in phrases)]
        if len(phrases) < 2:
            continue
        if linked(docs, a, b):
            known += 1
            continue
        if any(docs[i]["type"] in ("Literary text", "Paraliterary text") for i in (a, b)):
            continue
        pa, pb = (plain_phrases(list(itertools.chain(*words[i]))) for i in (a, b))
        if len(pa & pb) / max(1, min(len(pa), len(pb))) > 0.3:  # the same text entered twice
            continue
        score = sum(1 / (1 + math.log(min(freq[w] for w in g.split()))) for g in phrases)
        unlinked.append((score, a, b))
    unlinked.sort(reverse=True)
    return unlinked, known


def main():
    docs, words = load(*sys.argv[1:3])
    print("documents with a transcription:", len(words))
    with ProcessPoolExecutor(max_workers=3) as pool:
        real, *shuffled = pool.map(search, [(docs, words, s) for s in [None] + SEEDS])
    unlinked, known = real
    rank = [(a, b) for _, a, b in unlinked].index((LIST, WILL)) + 1
    print(f"real text: {len(unlinked)} unlinked pairs, {known} pairs the catalogue already links; this pair ranks {rank}")
    print("shuffled text, unlinked pairs per run:", [len(u) for u, _ in shuffled])
    print("shuffled text, already linked pairs per run:", [k for _, k in shuffled])

    joined = {doc: " ".join(itertools.chain(*texts)) for doc, texts in words.items()}
    for label, name in (("Sayyid al-Ahl al-Qahiri", "סיד אלאהל אלקאהרי"), ("Makarim al-Mahalli", "מכארמ אלמחלי")):
        print(f"documents naming {label}:", sorted(d for d, t in joined.items() if name in t))

    will, last, matches, amounts = joined[WILL], -1, 0, 0
    for name, corrected, first, in_will, must in ENTRIES:
        if must is None:
            continue
        place = will.find(must)
        assert place > last, f"{name}: not found in order in the will"
        last, matches = place, matches + 1
        if in_will is not None:
            assert in_will == corrected
            amounts += 1
    print(f"list entries: {len(ENTRIES)}; found in the will in the same order: {matches}; with a surviving amount, all equal: {amounts}")


if __name__ == "__main__":
    main()
