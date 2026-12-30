"""Check the selected Cairo Genizah pairs with Python 3.9+ (standard library).

Default: replay on the selected and competing reference spans in anchors.json.
Optional: python3 check.py midrash.zip morphhb.zip
Rebuild those spans and the comparison set from the two original archives.
MiDRASH 0.8 (D. Stoekl Ben Ezra et al., 2025), normalized and aligned here:
https://zenodo.org/records/17734473/files/MiDRASH_Geniza_Transcriptions_0.8.txt.zip
Open Scriptures Hebrew Bible (WLC), normalized to consonants:
https://codeload.github.com/openscriptures/morphhb/zip/db6c5c9b46b8f39346f10915ddb1a70dcd429901
Both resources credited under https://creativecommons.org/licenses/by/4.0/

Each face has exact runs [start, stop, line, offset, length] in the normalized
reference and transcription. Positions start at zero. Stop is exclusive and
length is the full transcription line length. Empty lines were removed.
Books occur in OSHB filename order, with 100 separators between them.
Early and late refer to passage order, not necessarily image order.
The CSV supplies selected shelfmarks and summary observations from Friedberg.
This checks text and layout thresholds, not the photographs or prior catalogue
judgments. Selection was exploratory. Alternatives need not be false matches.
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from bisect import bisect_right
from collections import Counter
from dataclasses import dataclass
from itertools import groupby
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
NONLETTERS = re.compile('[^א-ת]+')
FINALS = str.maketrans('ךםןףץ', 'כמנפצ')
K = 7


def norm(text):
    return NONLETTERS.sub('', text).translate(FINALS)


def pages(path):
    with zipfile.ZipFile(path) as z, z.open('Transcriptions.txt') as f:
        key, lines = None, []
        for line in f:
            if line.startswith(b'==> ') and line.rstrip().endswith(b' <=='):
                if key:
                    yield key, lines
                key = line.strip()[4:-4].decode()
                lines = []
            elif line.strip():
                lines.append(line.decode().strip())
        if key:
            yield key, lines


class Reference:
    def __init__(self, path):
        self.text, self.refs, self.starts, self.books = '', [], [], {}
        with zipfile.ZipFile(path) as z:
            for name in sorted(z.namelist()):
                if not re.fullmatch(r'[^/]+/wlc/\w+.xml', name):
                    continue
                root = ET.fromstring(z.read(name))
                offset = start = len(self.text)
                parts = []
                for verse in root.iterfind('.//{*}verse'):
                    vid = verse.get('osisID')
                    words = ''.join(w.text or '' for w in verse.findall('{*}w'))
                    # Direct w children give the written text, omitting alternate readings in notes.
                    seq = norm(words)
                    if seq:
                        self.refs.append(vid)
                        self.starts.append(offset)
                        offset += len(seq)
                        parts.append(seq)
                if parts:
                    self.books[self.refs[-1].split('.')[0]] = start, offset
                    self.text += ''.join(parts) + '|' * 100
        if len(self.books) != 39:
            raise ValueError('Expected all 39 OSHB files')

    def verse(self, pos):
        return self.refs[bisect_right(self.starts, pos)-1]

    def seeds(self, k):
        """Only index substrings that occur once, even across different books."""
        table = {}
        for start, stop in self.books.values():
            for i in range(start, stop-k+1):
                gram = self.text[i:i+k]
                table[gram] = None if gram in table else i
        return table


def align(lines, lookup, reference):
    # Each distinct candidate shift gives a proposed reference start for this line.
    hits = []
    for i, line in enumerate(lines):
        s = norm(line)
        positions = {}
        for j in range(len(s) - K + 1):
            pos = lookup(s[j:j+K])
            if pos is not None:
                shift = pos - j
                if shift not in positions:
                    positions[shift] = [j, j+K, 1]
                else:
                    span = positions[shift]
                    span[1] = j+K
                    span[2] += 1
        for shift, (a, b, n) in positions.items():
            hits.append((shift, i, a, b, n))
    if len(hits) < 2:
        return []
    # Keep the strongest cluster of mutually near seed matches, including short,
    # noisy lines with just one seed when other lines support this placement.
    hits.sort()
    best = total = left = 0
    region = []
    for right, hit in enumerate(hits):
        if right and hit[0] - hits[right-1][0] > 175:
            total, left = 0, right
        total += hit[-1]
        while hit[0] - hits[left][0] > 1600:
            total -= hits[left][-1]
            left += 1
        if total > best:
            best = total
            region = (left, right+1)
    if best < 4:
        return []
    perline = {}
    for shift, i, a, b, n in hits[slice(*region)]:
        if i not in perline or n > perline[i][-1]:
            perline[i] = [shift, i, a, b, n]
    if len(perline) < 2:
        return []
    # Extend each anchor by exact letters. Keep only contiguous exact matches
    # for the evidence. Never interpolate across an HTR discrepancy.
    anchors = []
    for shift, i, a, b, n in sorted(perline.values()):
        s = norm(lines[i])
        if s[a:b] != reference[shift+a:shift+b]:
            # Several runs can support the same shift. Pick its longest exact run.
            spans, begin = [], a
            for j in range(a, b):
                if s[j] != reference[shift+j]:
                    spans.append((begin, j))
                    begin = j+1
            spans.append((begin, b))
            a, b = max(spans, key=lambda span: span[1]-span[0])
        while a and shift+a > 0 and reference[shift+a-1] == s[a-1]:
            a -= 1
        while b < len(s) and shift+b < len(reference) and reference[shift+b] == s[b]:
            b += 1
        anchors.append([shift+a, shift+b, i, a, len(s)])
    return anchors


@dataclass
class Face:
    key: str
    page: int
    book: str
    lo: int
    hi: int
    anchors: list

    @property
    def width(self):
        return median(x[4] for x in self.anchors)

    @property
    def covered(self):
        return sum(x[1]-x[0] for x in self.anchors)


@dataclass
class Leaf:
    sid: str
    early: Face
    late: Face


def transitions(a, b):
    # A switch counts only if two exact runs from opposite items occur
    # close together in the reference, in non-overlapping positions.
    spans = sorted((v[0], v[1], side, v[2]) for side, face in enumerate((a, b))
                   for v in face.anchors)
    switches, conflicts, gaps = 0, 0, []
    for (x,y,s,_), (u,v,t,_) in zip(spans, spans[1:]):
        if s == t:
            continue
        if u < y:
            conflicts += min(y,v) - u
        elif u-y <= 38:
            switches += 1
            gaps.append(u-y)
    return switches, conflicts, gaps


def weave(a,b):
    # The two scraps occupy overlapping *ranges* on each face, while
    # their individual reference anchors should not duplicate one another.
    if a.early.hi <= b.early.lo or b.early.hi <= a.early.lo:
        return None
    if a.late.hi <= b.late.lo or b.late.hi <= a.late.lo:
        return None
    x, c, g = transitions(a.early,b.early)
    y, d, h = transitions(a.late,b.late)
    if min(x,y) < 2 or c+d > 2 or x+y < 6:
        return None
    score = 2*min(x,y) + x+y + sum(1/(1+i/6) for i in g+h) - 3*(c+d)
    return dict(kind='interleaved', score=round(score,2), counts=[x,y],
                gaps=[g,h], conflict=c+d)


def stacked(a,b):
    # A horizontal split preserves top-to-bottom ordering after turning
    # the leaf. The upper portion must precede the lower portion twice.
    if not a.early.hi <= b.early.lo < b.early.hi <= a.late.lo < a.late.hi <= b.late.lo:
        return None
    gaps = [b.early.lo - a.early.hi, b.late.lo - a.late.hi]
    turn = a.late.lo - b.early.hi
    if max(gaps)>60 or turn>110:
        return None
    faces = [a.early, b.early, a.late, b.late]
    if min(f.covered for f in faces)<24:
        return None
    width = [f.width for f in faces]
    balance = min(width)/max(width)
    if balance < 0.48:
        return None
    score = (sum(min(f.covered,130) for f in faces)/30
             + 9*balance - sum(gaps)/6 - turn/15)
    return dict(kind='successive', score=round(score,2), gaps=gaps,
                turn=turn, widthRatio=round(balance,2))


def face(key, book, spans):
    return Face(key, int(key.split('_')[2][1:]), book,
                min(s[0] for s in spans), max(s[1] for s in spans), spans)


def rebuild(mid, oshb):
    ref = Reference(oshb)
    seeds = ref.seeds(K)
    n = 0
    for (sid, _), frames in groupby(pages(mid), lambda x: tuple(x[0].split('_')[:2])):
        frames = list(frames)
        if not 2 <= len(frames) <= 12:
            continue
        n += len(frames)
        hits = {}
        for key, lines in frames:
            if len(lines) < 2:
                continue
            spans = align(lines, seeds.get, ref.text)
            if not spans:
                continue
            f = face(key, '', spans)
            f.book = ref.verse(f.lo).split('.')[0]
            if ref.verse(f.hi-1).split('.')[0] == f.book:
                hits[f.page] = f
        for p, f in hits.items():
            if p % 2 and p+1 in hits:
                a, b = sorted([f, hits[p+1]], key=lambda t: t.lo)
                if a.book == b.book and -4 <= b.lo-a.hi <= 1900:
                    yield Leaf(sid, a, b)
    print(n, 'input images in digitizations of 2 to 12 images')


def alternatives(pool, a, b):
    for other in pool:
        if other.sid in (a.sid, b.sid) or other.early.book != a.early.book:
            continue
        if (a.early.lo < other.early.hi and other.early.lo < a.early.hi
                and a.late.lo < other.late.hi and other.late.lo < a.late.hi):
            yield other


def check_sequence(row, a, b):
    def ratio(field):
        values = [float(row[field+'_'+s]) for s in 'ab']
        return min(values)/max(values)
    gap = b.early.lo - a.late.hi
    if (a.early.book == b.early.book and 0 <= gap <= 35
            and min(f.covered for f in (a.early, a.late, b.early, b.late)) >= 50
            and row['collection_a'] != row['collection_b']
            and row['visual_rank_a'] and row['visual_rank_b']
            and ratio('line_height_mm') >= .85 and ratio('lines') >= .8):
        return dict(gap=gap, lines=[row['lines_a'], row['lines_b']])


def audit(pool, rows):
    by_key = {x.early.key:x for x in pool}
    used = {}
    counts = Counter()
    trials = passed = 0
    for row in rows:
        a, b = (by_key[row['early_'+s]] for s in 'ab')
        for x, side in zip([a, b], 'ab'):
            if x.late.key != row['late_'+side]:
                raise ValueError(x.early.key)
            used[x.early.key] = x
        tag = row['hypothesis']
        if tag == 'interleaved':
            result = weave(a, b)
            for x, y in ((a,b), (b,a)):
                for other in alternatives(pool, x, y):
                    used[other.early.key] = other
                    trials += 1
                    if weave(x, other):
                        print('Also passes:', x.early.key, other.early.key)
                        passed += 1
        elif tag == 'leaves':
            result = check_sequence(row, a, b)
        elif tag == 'successive' and row['status'] == 'recorded':
            result = stacked(a, b)
        else:
            raise ValueError(tag)
        if not result:
            raise ValueError(row['shelfmark_a'])
        counts[tag] += 1
        print(row['book'], row['chapters'], row['shelfmark_a'], row['shelfmark_b'],
              tag, result.get('counts', result))
    print('Candidate splits:', counts['interleaved'], 'sequences:', counts['leaves'],
          'recorded horizontal split:', counts['successive'])
    print('Other overlapping pairs passing:', passed, 'of', trials)
    return [[x.early.book, x.early.key, x.early.anchors, x.late.key, x.late.anchors]
            for x in sorted(used.values(), key=lambda x:x.early.key)]


def main():
    with (HERE/'pairs.csv').open(encoding='utf-8', newline='') as handle:
        rows = list(csv.DictReader(handle))
    saved = json.loads((HERE/'anchors.json').read_text(encoding='utf-8'))
    if len(sys.argv) == 3:
        pool = list(rebuild(*sys.argv[1:]))
        print(len(pool), 'pairs of faces in the wider search')
    elif len(sys.argv) == 1:
        pool = [Leaf(a.split('_')[0], face(a, book, aa), face(b, book, bb))
                for book, a, aa, b, bb in saved]
    else:
        sys.exit('Use check.py [midrash.zip morphhb.zip]')
    if audit(pool, rows) != saved:
        sys.exit('Comparison data differ from the archived search.')


if __name__ == '__main__':
    main()
