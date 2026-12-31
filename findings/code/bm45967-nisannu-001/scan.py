"""Julian evenings at Babylon. Astronomical year zero is 1 BCE.

Calendar inputs: month I and IX daylight dates, Parker & Dubberstein via
https://github.com/tingyuansen/Babylonian_Dating/tree/8e06f1d744fbe00490ba3b041f42ef169fbe564a/data/physical
See license-calendar.txt. Run with pyswisseph 2.10.3.2 (built-in Moshier).
"""
import csv
from pathlib import Path
import swisseph as swe

ROOT = Path(__file__).resolve().parent
SITE = (44.42, 32.54, 25)  # conventional observing city, not a findspot
swe.set_topo(*SITE)
TARGET = 2 * (1 + 2/3)


def event(day, body, kind=swe.CALC_SET):
    status, times = swe.rise_trans(day - .21, body, kind, SITE, 0, 15, swe.FLG_MOSEPH)
    assert status == 0
    return times[0]


def position(t, body):
    p, flags = swe.calc_ut(t, body, swe.FLG_MOSEPH | swe.FLG_TOPOCTR)
    assert flags & swe.FLG_MOSEPH and flags & swe.FLG_TOPOCTR
    return p[0], p[1], swe.azalt(t, swe.ECL2HOR, SITE, 0, 15, p[:3])[1]


def offset(t):
    x, y, h = position(t, swe.MOON)
    a, b, k = position(t, swe.JUPITER)
    return (a - x + 180) % 360 - 180, y - b, min(h, k)


def scan(calendar, nights, lag, cubits):
    with (ROOT / calendar).open() as f:
        rows = list(csv.DictReader(f))
    assert len({r['year'] for r in rows}) == len(rows) == 701
    for r in rows:
        y = int(r.get('civil_year', r['year']))
        noon = swe.julday(y, int(r['month']), int(r['day']), 12, swe.JUL_CAL)
        for shift in (-1, 0, 1):
            first = noon + shift - 1  # sunset before first daylight
            minutes = 1440 * (event(first, swe.MOON) - event(first, swe.SUN))
            for night in nights:
                sunset = event(first + night - 1, swe.SUN)
                west, lat, height = offset(sunset + 1/24)
                passed = abs(minutes - lag) <= 12 and abs(west - 2*cubits) <= 2 and abs(lat) <= 5 and height > 0
                yield night, first, minutes, sunset, west, lat, passed


def date(day):
    y, m, d, _ = swe.revjul(day, swe.JUL_CAL)
    return f'{y}-{m:02}-{d:02}'


if __name__ == '__main__':
    # BM 45967 obv 1–3 and BM 32349 obv 1, 4–5. Do not filter by ruler.
    hits = []
    for file, nights, lag, cubits in [('nisannu.csv', (4, 5, 6), 44, 5/3),
                                      ('month-ix.csv', (5,), 4*(15+10/60), 1)]:
        rows = list(scan(file, nights, lag, cubits))
        print(file, len(rows), 'trials')
        for n in nights:
            hits = [r for r in rows if r[0] == n and r[-1]]
            print('Night', n, len(hits), 'hits: opening, lag minutes, watch, west, latitude')
            for _, first, minutes, sunset, west, lat, _ in hits:
                print(date(first), round(minutes, 2), date(sunset), round(west, 2), round(lat, 2))
        if file == 'nisannu.csv':
            assert [date(r[1]) for r in hits] == ['-322-04-13', '-251-04-08']
            for day in (hits[0][1]+15, hits[0][1]+16):
                print('Day 16', date(day), 'sunset to moonrise (minutes)',
                      round(1440*(event(day, swe.MOON, swe.CALC_RISE)-event(day, swe.SUN)), 2))
            with (ROOT / 'evenings.csv').open('w', newline='') as f:
                out = csv.writer(f, lineterminator='\n')
                out.writerow(['hours', 'spring323', 'spring252', 'tablet'])
                for quarter in range(2, 17):
                    times = [r[3]+quarter/96 for r in hits]
                    values = [offset(t) for t in times]
                    assert all(v[2] > 5 and position(t, swe.SUN)[2] < -5 for t,v in zip(times, values))
                    out.writerow([quarter/4, *(round(v[0], 2) for v in values), round(TARGET, 2)])
            print('BM 36798 vs BM 45967, minutes:', 13*4, 11*4)
