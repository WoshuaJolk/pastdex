"""Rebuild the chart or recompute every nominal and perturbed trial with --solve."""
from pathlib import Path
from csv import DictReader
from sys import argv
from math import cos, hypot, sin
from random import Random
from reference import Pair, controls, reference

if not __debug__:
    raise SystemExit("Run with assertions enabled.")

ROOT = Path(__file__).parent
offsets = (0., .50, .01, .99, .05, .95, .49, .51, .45, .55)
def collision(g):
    # Verify an actual negative surface gap for any undecided interval.
    for i in range(65):
        t = g.r + (g.X - g.r) * (i / 64)
        a = max(j + g.drive(t - g.D - j) for j in range(4))
        b = max(-j + g.drive(g.D - t + j) for j in range(5))
        for x, q in ((t, g.s - a), (-t, g.s - 1 - b)):
            if g.upper(t) + (-q if x > 0 else q) <= 1e-9:
                continue
            theta = q / g.R
            gap = hypot(x - g.R * sin(theta), g.H - g.R * cos(theta)) - g.a
            if gap < -1e-9:
                return True
    return False

def works(D, s, b, c):
    params = (10., b, c, 0., D, s, .30)
    out = reference(params)
    if out[0] == 8:
        assert collision(Pair(params)), params
    return out[0] == 0 and out[2] > .20 + 2e-11

def main():
    assert controls()['passed']
    assert works(1., .5, .44, .16) and not works(1., 0., .44, .16)
    assert works(2., 0., .08, .11) and not works(2., .5, .08, .11)
    assert works(2., .99, .2, .2) and not works(2., .01, .2, .2)
    with (ROOT/'chart.csv').open() as f:
        rows = list(DictReader(f))
    assert [float(r['spacing']) for r in rows] == [i/2 for i in range(7)]
    with (ROOT/'masks.csv').open() as f:
        records = list(DictReader(f))
        data = {(int(r['half_steps']), int(r['c100']), int(r['phase_index'])): r['passes'] for r in records}
        assert len(records) == len(data)
    assert len(data) == 7*41*10
    for j,row in enumerate(rows):
        values = [0]*4
        probes = [0]*3
        for c in range(8,49):
            masks = []
            for k,s in enumerate(offsets):
                bits = data[j,c,k]
                assert len(bits)==41 and set(bits)<={'0','1'}
                if '--solve' in argv:
                    replay=''.join('1' if works(j/2, s, b/100, c/100) else '0' for b in range(4,45))
                    assert bits==replay, (j,c,s)
                masks.append(int(bits,2))
            a,b,ap,am,app,amm,bm,bp,bmm,bpp = masks
            for i, m in enumerate((ap, am, bpp)):
                probes[i] += m.bit_count()
            for i,m in enumerate((a,b,a&ap&am&app&amm,b&bp&bm&bpp&bmm)):
                values[i] += m.bit_count()
        assert values == [int(row[k]) for k in ('aligned','staggered','aligned_all','staggered_all')]
        print(j/2, *values)
        if j == 2:
            print("Phase 0.55", probes[2])
            assert probes[2] == 19
        if j == 4:
            print("Aligned +1% and -1%", *probes[:2])
            assert probes[:2] == [0, 733]
    if '--solve' in argv:
        rng = Random(8937)
        phases = [rng.random() for _ in range(16)]
        hits = sum(works(1., phase, b / 100, c / 100)
                   for phase in phases for c in range(8, 49) for b in range(4, 45))
        print("Random phase passes at D = 1", hits, "of", len(phases) * 41**2)
        assert hits == 246

if __name__=='__main__':
    main()
