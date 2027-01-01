#!/usr/bin/env python3
"""
Standalone pure-stdlib reproduction & verification script for PastDex finding:
  barcelona-rogations-escalation-collapse-001

License: MIT (zero third-party raw tables redistributed; zero pip dependencies).
Usage:
  python3 reproduce_pastdex_finding.py --fetch-providers [--cache-dir ./cache]
  python3 reproduce_pastdex_finding.py --data-dir /path/to/local/data

Retrieves immutable primary files directly from:
  1. Zenodo DOI 10.5281/zenodo.4695362 (Barriendos 2021, CC BY 4.0)
  2. NOAA NCEI Study 19419 / DOI 10.25921/rjm6-mq74 (Cook et al. 2015 OWDA, Public Domain)
  3. Open Data Barcelona PrecipitacionsBCNDesDe1786.csv (CC BY 4.0; canonically gated
     on 1786-2025 rows so future annual updates and partial current-year rows pass cleanly)
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import os
import pathlib
import random
import struct
import sys
import tempfile
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from typing import Any

UA = {"User-Agent": "PastDexReproducer/1.0 (barcelona-rogations-escalation-collapse-001)"}
PERM_SEED = 20261231
CAT7 = ("BCN", "GIR", "TAR", "TOR", "SEU", "VIC", "CER")
CAT5 = ("GIR", "TAR", "TOR", "VIC", "CER")
ALL10 = ("BCN", "TOR", "TAR", "VIC", "GIR", "CER", "SEU", "TOL", "SEV", "MUR")
XLS_RAW_COLS = {"BCN": 1, "GIR": 4, "TAR": 7, "TOR": 10, "SEU": 21, "VIC": 24, "CER": 27, "TOL": 33, "SEV": 36, "MUR": 39}
XLS_EST_COLS = {"BCN": 2, "GIR": 5, "TAR": 8, "TOR": 11, "SEU": 22, "VIC": 25, "CER": 28, "TOL": 34, "SEV": 37, "MUR": 40}

PROVIDER_URLS = {
    "barcelona_xlsx": "https://zenodo.org/api/records/4695362/files/yearly-drought-indices-barcelona.xlsx/content",
    "catalan_coast_xls": "https://zenodo.org/api/records/4695362/files/yearly-weighted-drought-indices-catalan-coast.XLS/content",
    "bcn_precip_1786": "https://opendata-ajuntament.barcelona.cat/data/dataset/5334c15e-0d70-410b-85f3-d97740ffc1ed/resource/6f1fb778-0767-478b-b332-c64a833d26d2/download",
    "owda_xy": "https://www.ncei.noaa.gov/pub/data/paleo/treering/reconstructions/europe/owda-xy.txt",
    "owda_txt": "https://www.ncei.noaa.gov/pub/data/paleo/treering/reconstructions/europe/owda.txt",
}

PINNED_SHA256 = {
    "barcelona_xlsx": "8063266d1daa5febf8426986f11e847c550af07e74227f0d7ebfb62f4d167953",
    "catalan_coast_xls": "dce32b76784c399706a4b33da48f6f1423aad2a068c73e679531c21a19b76c26",
    "precip_canonical_1786_2025": "2ae4ec7e523ef4dea90f5a2227e656dba2641701e75a6b825ed0cd111c80575a",
    "owda_xy": "5ebc08e8326e3edba69deab175f94ec7b910e3fcbce2c1b8369b07542552de89",
    "owda_txt": "19ebbabc8b7f3a13ad2e1bf1fd983cb837e9ad2c2f6bbf670e62a0c9d1f0f45e",
    "owda_extracted": "384ed9522c87b67e3f7e2a8a2b0fa772b17cf2a9488ad986918f15a3a88ff1c5",
}

CITIES_LL = {
    "BCN": (41.38, 2.17), "GIR": (41.98, 2.82), "TAR": (41.12, 1.25), "TOR": (40.81, 0.52),
    "SEU": (42.36, 1.46), "VIC": (41.93, 2.25), "CER": (41.67, 1.27),
    "TOL": (39.86, -4.02), "SEV": (37.39, -5.98), "MUR": (37.99, -1.13), "SAN": (42.88, -8.54),
}


def fail(msg: str, code: int = 1) -> int:
    print(f"ERROR: {msg}")
    return code


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def atomic_write_bytes(path: pathlib.Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_pd_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_name, str(path))
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def download_checked(url: str, dest: pathlib.Path, expected_sha: str | None = None, timeout: int = 90) -> bytes:
    if dest.is_file():
        data = dest.read_bytes()
        if expected_sha is None or sha256_bytes(data) == expected_sha:
            return data
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = resp.read()
    got = sha256_bytes(data)
    if expected_sha is not None and got != expected_sha:
        raise RuntimeError(f"SHA-256 mismatch for {dest.name}: expected {expected_sha}, got {got}")
    atomic_write_bytes(dest, data)
    return data


def stream_owda_checked(xy_bytes: bytes, owda_url: str, out_csv: pathlib.Path, timeout: int = 180) -> bytes:
    if out_csv.is_file():
        cached = out_csv.read_bytes()
        if sha256_bytes(cached) == PINNED_SHA256["owda_extracted"]:
            return cached
    grid = []
    for idx, line in enumerate(xy_bytes.decode("utf-8", errors="replace").splitlines()):
        parts = line.split()
        if len(parts) >= 2:
            try:
                grid.append((idx, float(parts[1]), float(parts[0])))
            except ValueError:
                pass
    if len(grid) != 5414:
        raise RuntimeError(f"Unexpected OWDA grid size {len(grid)}")
    city_cells = {}
    for cname, (clat, clon) in CITIES_LL.items():
        city_cells[cname] = sorted(
            (math.hypot(lat - clat, (lon - clon) * math.cos(math.radians(clat))), idx, lat, lon)
            for idx, lat, lon in grid
        )[:4]

    req = urllib.request.Request(owda_url, headers=UA)
    hasher = hashlib.sha256()
    rows_out: list[dict[str, Any]] = []

    def handle_line(lb: bytes) -> None:
        parts = lb.decode("ascii", errors="replace").split()
        if not parts or not parts[0].lstrip("-").isdigit():
            return
        yr = int(parts[0])
        if yr < 1400:
            return
        row: dict[str, Any] = {"year": yr}
        for cname, clist in city_cells.items():
            c0 = clist[0][1]
            v0 = float(parts[c0 + 1]) if (c0 + 1 < len(parts)) else float("nan")
            row[f"{cname}_1"] = f"{v0:.4f}" if (math.isfinite(v0) and abs(v0) < 90.0) else ""
            vals = [float(parts[ci + 1]) for _, ci, _, _ in clist if (ci + 1 < len(parts)) and abs(float(parts[ci + 1])) < 90.0]
            row[f"{cname}_4"] = f"{(sum(vals) / len(vals)):.4f}" if vals else ""
        rows_out.append(row)

    with urllib.request.urlopen(req, timeout=timeout) as resp:
        buf = b""
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            hasher.update(chunk)
            buf += chunk
            while b"\n" in buf:
                line, buf = buf.split(b"\n", 1)
                handle_line(line)
        if buf.strip():
            handle_line(buf)

    got_raw = hasher.hexdigest()
    if got_raw != PINNED_SHA256["owda_txt"]:
        raise RuntimeError(f"OWDA owda.txt SHA-256 mismatch: expected {PINNED_SHA256['owda_txt']}, got {got_raw}")
    cols = ["year"] + [f"{c}_{k}" for c in CITIES_LL for k in ("1", "4")]
    out_bytes = ("\n".join([",".join(cols)] + [",".join(str(r[c]) for c in cols) for r in rows_out]) + "\n").encode("utf-8")
    if sha256_bytes(out_bytes) != PINNED_SHA256["owda_extracted"]:
        raise RuntimeError("Extracted OWDA CSV digest mismatch")
    atomic_write_bytes(out_csv, out_bytes)
    return out_bytes


def parse_xlsx_bytes(raw: bytes) -> dict[tuple[int, int], Any]:
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        sst: list[str] = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_s = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_s.findall("m:si", ns):
                sst.append("".join(t.text or "" for t in si.findall(".//m:t", ns)))
        root = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        cells: dict[tuple[int, int], Any] = {}
        for row in root.findall(".//m:sheetData/m:row", ns):
            r_idx = int(row.attrib["r"])
            for c in row.findall("m:c", ns):
                c_idx = 0
                for ch in c.attrib["r"]:
                    if ch.isalpha():
                        c_idx = c_idx * 26 + (ord(ch.upper()) - ord("A") + 1)
                    else:
                        break
                t = c.attrib.get("t", "")
                v_el = c.find("m:v", ns)
                if v_el is None or v_el.text is None:
                    continue
                txt = v_el.text
                if t == "s":
                    val: Any = sst[int(txt)]
                elif t == "str":
                    val = txt
                elif t == "b":
                    val = bool(int(txt))
                else:
                    try:
                        fv = float(txt)
                        val = int(fv) if fv.is_integer() else fv
                    except ValueError:
                        val = txt
                cells[(r_idx, c_idx)] = val
    return cells


def _decode_rk(rk: int) -> float:
    is_div100 = bool(rk & 1)
    is_int = bool(rk & 2)
    if is_int:
        v = float((rk - 0x100000000) >> 2) if (rk & 0x80000000) else float(rk >> 2)
    else:
        v = struct.unpack("<d", struct.pack("<II", 0, rk & 0xFFFFFFFC))[0]
    return v / 100.0 if is_div100 else v


def parse_biff8_xls_bytes(raw: bytes) -> dict[str, dict[tuple[int, int], Any]]:
    if len(raw) < 512 or raw[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("Invalid OLE2 header")
    sec_size = 1 << struct.unpack_from("<H", raw, 30)[0]
    mini_size = 1 << struct.unpack_from("<H", raw, 32)[0]
    dir_start = struct.unpack_from("<i", raw, 48)[0]
    mini_cutoff = struct.unpack_from("<I", raw, 56)[0]
    minifat_start = struct.unpack_from("<i", raw, 60)[0]
    difat_start = struct.unpack_from("<i", raw, 68)[0]
    difat_num = struct.unpack_from("<I", raw, 72)[0]

    def sec_off(s: int) -> int:
        return (s + 1) * sec_size

    difat = list(struct.unpack_from("<109i", raw, 76))
    cur = difat_start
    for _ in range(difat_num):
        if cur < 0:
            break
        o = sec_off(cur)
        vals = list(struct.unpack_from(f"<{sec_size // 4}i", raw, o))
        difat.extend(vals[:-1])
        cur = vals[-1]
    fat: list[int] = []
    for s in difat:
        if s >= 0:
            fat.extend(struct.unpack_from(f"<{sec_size // 4}i", raw, sec_off(s)))

    def read_chain(start: int) -> bytes:
        out = bytearray()
        s = start
        seen: set[int] = set()
        while 0 <= s < len(fat) and s not in seen:
            seen.add(s)
            o = sec_off(s)
            out.extend(raw[o:o + sec_size])
            s = fat[s]
        return bytes(out)

    dir_bytes = read_chain(dir_start)
    entries = []
    for i in range(0, len(dir_bytes), 128):
        ent = dir_bytes[i:i + 128]
        if len(ent) < 128:
            break
        nlen = struct.unpack_from("<H", ent, 64)[0]
        if nlen <= 2:
            continue
        name = ent[:nlen - 2].decode("utf-16-le", errors="replace")
        entries.append((name, ent[66], struct.unpack_from("<i", ent, 116)[0], struct.unpack_from("<Q", ent, 120)[0] & 0xFFFFFFFF))
    roots = [e for e in entries if e[1] == 5]
    if not roots:
        raise ValueError("Missing OLE2 Root Entry")
    mini_stream = read_chain(roots[0][2]) if roots[0][2] >= 0 else b""
    minifat_bytes = read_chain(minifat_start) if minifat_start >= 0 else b""
    minifat = list(struct.unpack(f"<{len(minifat_bytes) // 4}i", minifat_bytes)) if minifat_bytes else []
    stream = None
    for name, _et, start_s, size in entries:
        if name.lower() in ("workbook", "book"):
            if size < mini_cutoff and minifat:
                out = bytearray()
                s = start_s
                seen2: set[int] = set()
                while 0 <= s < len(minifat) and s not in seen2:
                    seen2.add(s)
                    out.extend(mini_stream[s * mini_size:(s + 1) * mini_size])
                    s = minifat[s]
                stream = bytes(out[:size])
            else:
                stream = read_chain(start_s)[:size]
            break
    if stream is None:
        raise ValueError("Workbook stream missing")

    pos = 0
    recs = []
    while pos + 4 <= len(stream):
        rt, rl = struct.unpack_from("<HH", stream, pos)
        recs.append((pos, rt, stream[pos + 4:pos + 4 + rl]))
        pos += 4 + rl

    sst: list[str] = []
    sheets: list[tuple[str, int]] = []
    for idx, (_off, rt, data) in enumerate(recs):
        if rt == 0x0085:
            bof_off = struct.unpack_from("<I", data, 0)[0]
            slen, fl = data[6], data[7]
            sname = data[8:8 + 2 * slen].decode("utf-16-le", errors="replace") if (fl & 1) else data[8:8 + slen].decode("latin1", errors="replace")
            sheets.append((sname, bof_off))
        elif rt == 0x00FC:
            chunks = [data]
            j = idx + 1
            while j < len(recs) and recs[j][1] == 0x003C:
                chunks.append(recs[j][2])
                j += 1
            ci, cp = 0, 8
            n_uniq = struct.unpack_from("<I", chunks[0], 4)[0]

            def read_b(n: int) -> bytes:
                nonlocal ci, cp
                out = bytearray()
                while len(out) < n and ci < len(chunks):
                    take = min(len(chunks[ci]) - cp, n - len(out))
                    out.extend(chunks[ci][cp:cp + take])
                    cp += take
                    if cp >= len(chunks[ci]):
                        ci += 1
                        cp = 0
                return bytes(out)

            for _ in range(n_uniq):
                if ci >= len(chunks):
                    break
                hdr = read_b(3)
                if len(hdr) < 3:
                    break
                cch, fl = struct.unpack("<HB", hdr)
                rt_runs = struct.unpack("<H", read_b(2))[0] if (fl & 8) else 0
                ext_sz = struct.unpack("<I", read_b(4))[0] if (fl & 4) else 0
                is_u16 = bool(fl & 1)
                chars = []
                rem = cch
                while rem > 0 and ci < len(chunks):
                    avail = len(chunks[ci]) - cp
                    if avail == 0:
                        ci += 1
                        cp = 0
                        if ci >= len(chunks):
                            break
                        is_u16 = bool(chunks[ci][0] & 1)
                        cp = 1
                        avail = len(chunks[ci]) - cp
                    bpc = 2 if is_u16 else 1
                    take_c = min(rem, avail // bpc)
                    seg = chunks[ci][cp:cp + take_c * bpc]
                    cp += take_c * bpc
                    chars.append(seg.decode("utf-16-le" if is_u16 else "latin1", errors="replace"))
                    rem -= take_c
                if rt_runs:
                    read_b(4 * rt_runs)
                if ext_sz:
                    read_b(ext_sz)
                sst.append("".join(chars))

    out_sheets: dict[str, dict[tuple[int, int], Any]] = {}
    for sname, bof_off in sheets:
        cells: dict[tuple[int, int], Any] = {}
        p = bof_off
        while p + 4 <= len(stream):
            rt, rl = struct.unpack_from("<HH", stream, p)
            d = stream[p + 4:p + 4 + rl]
            p += 4 + rl
            if rt == 0x000A:
                break
            elif rt == 0x00FD:
                r, c, _, si = struct.unpack_from("<HHHI", d, 0)
                cells[(r, c)] = sst[si] if si < len(sst) else f"SST#{si}"
            elif rt == 0x0203:
                r, c, _ = struct.unpack_from("<HHH", d, 0)
                cells[(r, c)] = struct.unpack_from("<d", d, 6)[0]
            elif rt == 0x027E:
                r, c, _, rk = struct.unpack_from("<HHHI", d, 0)
                cells[(r, c)] = _decode_rk(rk)
            elif rt == 0x00BD:
                r, c1 = struct.unpack_from("<HH", d, 0)
                c2 = struct.unpack_from("<H", d, len(d) - 2)[0]
                off = 4
                for c in range(c1, c2 + 1):
                    _, rk = struct.unpack_from("<HI", d, off)
                    cells[(r, c)] = _decode_rk(rk)
                    off += 6
            elif rt == 0x0006:
                r, c = struct.unpack_from("<HH", d, 0)
                if len(d) >= 14 and d[12:14] != b"\xff\xff":
                    cells[(r, c)] = struct.unpack_from("<d", d, 6)[0]
        out_sheets[sname] = cells
    return out_sheets


def fisher_exact_2x2(a: int, b: int, c: int, d: int) -> tuple[float, float]:
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    or_v = (a * d) / (b * c) if (b * c) > 0 else float("inf")
    denom = math.comb(n, c1)
    p_obs = (math.comb(r1, a) * math.comb(r2, c1 - a)) / denom
    p_sum = sum(
        (math.comb(r1, x) * math.comb(r2, c1 - x)) / denom
        for x in range(max(0, c1 - r2), min(r1, c1) + 1)
        if ((math.comb(r1, x) * math.comb(r2, c1 - x)) / denom) <= p_obs * (1.0 + 1e-12)
    )
    return or_v, min(1.0, p_sum)


def best_2break_z(vec: list[int], min_len: int = 15) -> tuple[float, int, int]:
    n, tot = len(vec), sum(vec)
    pq = (tot / n) * (1.0 - tot / n)
    cs = [0] * (n + 1)
    for i, v in enumerate(vec):
        cs[i + 1] = cs[i] + v
    inv_se = [0.0] * (n + 1)
    for m in range(min_len, n - min_len + 1):
        inv_se[m] = 1.0 / math.sqrt(pq * (1.0 / m + 1.0 / (n - m)))
    bz, bi, bj = 0.0, 0, min_len
    for i in range(0, n - min_len + 1):
        ci = cs[i]
        for j in range(i + min_len, min(n, i + n - min_len) + 1):
            m = j - i
            kin = cs[j] - ci
            z = abs((kin / m) - ((tot - kin) / (n - m))) * inv_se[m]
            if z > bz:
                bz, bi, bj = z, i, j
    return bz, bi, bj


def parse_precip_canonical(raw: bytes) -> dict[int, dict[str, float]]:
    rows = list(csv.DictReader(raw.decode("utf-8-sig").splitlines()))
    canon_lines = []
    prec: dict[int, dict[str, float]] = {}
    seen: set[int] = set()
    for r in rows:
        ys = (r.get("Any") or "").strip()
        if not ys.isdigit():
            continue
        yr = int(ys)
        if 1786 <= yr <= 2025:
            if yr in seen:
                raise RuntimeError(f"Duplicate canonical year {yr} in PrecipitacionsBCNDesDe1786.csv")
            seen.add(yr)
            ms = [float(v.strip()) for k, v in r.items() if k != "Any"]
            if len(ms) != 12 or not all(math.isfinite(x) for x in ms):
                raise RuntimeError(f"Invalid monthly rain data in year {yr}")
            canon_lines.append(f"{yr}," + ",".join(f"{x:.1f}" for x in ms))
            prec[yr] = {"ann": sum(ms), "jfmam": sum(ms[0:5])}
    if len(canon_lines) != 240:
        raise RuntimeError(f"Expected 240 canonical 1786-2025 rows, got {len(canon_lines)}")
    canon_lines.sort()
    got = sha256_bytes(("\n".join(canon_lines) + "\n").encode("utf-8"))
    if got != PINNED_SHA256["precip_canonical_1786_2025"]:
        raise RuntimeError(f"Canonical 1786-2025 precipitation digest mismatch: got {got}")
    return prec


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(allow_abbrev=False, description="Reproduce PastDex finding barcelona-rogations-escalation-collapse-001.")
    ap.add_argument("--fetch-providers", action="store_true", help="Download primary data live from Zenodo, NOAA NCEI, and Open Data BCN.")
    ap.add_argument("--cache-dir", type=str, default="./pastdex_cache", help="Cache directory for --fetch-providers.")
    ap.add_argument("--data-dir", type=str, default=None, help="Offline directory containing the 4 primary files.")
    ap.add_argument("--skip-perms", action="store_true", help="Skip 2,000-trial block permutation check for quick verification.")
    try:
        ns = ap.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code or 0)
    if ns.fetch_providers and ns.data_dir:
        return fail("Specify either --fetch-providers or --data-dir, not both.", 2)
    if not ns.fetch_providers and not ns.data_dir:
        return fail("Specify --fetch-providers or --data-dir <dir>.", 2)

    try:
        if ns.fetch_providers:
            cdir = pathlib.Path(ns.cache_dir).resolve()
            cdir.mkdir(parents=True, exist_ok=True)
            bcn_b = download_checked(PROVIDER_URLS["barcelona_xlsx"], cdir / "yearly-drought-indices-barcelona.xlsx", PINNED_SHA256["barcelona_xlsx"])
            cat_b = download_checked(PROVIDER_URLS["catalan_coast_xls"], cdir / "yearly-weighted-drought-indices-catalan-coast.XLS", PINNED_SHA256["catalan_coast_xls"])
            prec_b = download_checked(PROVIDER_URLS["bcn_precip_1786"], cdir / "PrecipitacionsBCNDesDe1786.csv", None)
            xy_b = download_checked(PROVIDER_URLS["owda_xy"], cdir / "owda-xy.txt", PINNED_SHA256["owda_xy"])
            owda_b = stream_owda_checked(xy_b, PROVIDER_URLS["owda_txt"], cdir / "owda_iberian_11cities.csv")
        else:
            ddir = pathlib.Path(ns.data_dir).resolve()
            bcn_b = (ddir / "yearly-drought-indices-barcelona.xlsx").read_bytes()
            cat_b = (ddir / "yearly-weighted-drought-indices-catalan-coast.XLS").read_bytes()
            prec_b = (ddir / "PrecipitacionsBCNDesDe1786.csv").read_bytes()
            owda_b = (ddir / "owda_iberian_11cities.csv").read_bytes()
            if sha256_bytes(bcn_b) != PINNED_SHA256["barcelona_xlsx"]:
                return fail("barcelona.xlsx SHA-256 mismatch")
            if sha256_bytes(cat_b) != PINNED_SHA256["catalan_coast_xls"]:
                return fail("catalan-coast.XLS SHA-256 mismatch")
            if sha256_bytes(owda_b) != PINNED_SHA256["owda_extracted"]:
                return fail("owda_iberian_11cities.csv SHA-256 mismatch")

        prec = parse_precip_canonical(prec_b)
        c_xlsx = parse_xlsx_bytes(bcn_b)
        bcn_lv = {
            int(round(c_xlsx[(r, 1)])): [float(c_xlsx.get((r, col), 0.0) or 0.0) for col in range(2, 9)]
            for r in range(2, 520)
            if isinstance(c_xlsx.get((r, 1)), (int, float)) and 1521 <= c_xlsx[(r, 1)] <= 1825
        }
        if len(bcn_lv) != 305:
            return fail(f"Expected 305 Barcelona years, got {len(bcn_lv)}")

        wb = parse_biff8_xls_bytes(cat_b)["Hoja1"]
        max_r = max(r for r, _c in wb)
        rog: dict[str, dict[int, float]] = {k: {} for k in ALL10}
        est: dict[str, dict[int, float]] = {k: {} for k in ALL10}
        catav: dict[int, float] = {}
        for r in range(1, max_r + 1):
            y = wb.get((r, 0))
            if isinstance(y, (int, float)) and 1400 <= y <= 1900:
                yi = int(round(y))
                for k, ci in XLS_RAW_COLS.items():
                    v = wb.get((r, ci))
                    if isinstance(v, (int, float)) and v < 50.0:
                        rog[k][yi] = float(v)
                for k, ci in XLS_EST_COLS.items():
                    v = wb.get((r, ci))
                    if isinstance(v, (int, float)):
                        est[k][yi] = float(v)
                if isinstance(wb.get((r, 43)), (int, float)):
                    catav[yi] = float(wb[(r, 43)])

        owda = {int(r["year"]): {k: float(v) for k, v in r.items() if k != "year" and v != ""} for r in csv.DictReader(owda_b.decode("utf-8").splitlines())}

        # Verify IMCS identity & blind 2-break scan
        imcs_diffs = sum(1 for y, v in bcn_lv.items() if abs((v[0] + 2*v[1] + 3*v[2] + 4*v[3] + 5*v[4]) - v[5]) > 1e-9)
        if imcs_diffs != 0:
            return fail(f"IMCS identity failed on {imcs_diffs} years")

        act_yrs = sorted(y for y in range(1521, 1826) if bcn_lv[y][5] > 0)
        esc_vec = [1 if sum(bcn_lv[y][1:5]) > 0 else 0 for y in act_yrs]
        z2, bi, bj = best_2break_z(esc_vec, min_len=15)
        y_start, y_end = act_yrs[bi], act_yrs[bj - 1]
        in_k, in_n = sum(esc_vec[bi:bj]), bj - bi
        out_k, out_n = sum(esc_vec) - in_k, len(esc_vec) - in_n
        or2, fp2 = fisher_exact_2x2(out_k, out_n - out_k, in_k, in_n - in_k)
        if (y_start, y_end) != (1758, 1813):
            return fail(f"2-break interval mismatch: got {y_start}-{y_end}")

        # Verify viewer CSV concordance if sibling CSV exists
        sib_csv = pathlib.Path(__file__).resolve().parent / "barcelona_rogation_escalation_by_window.csv"
        if sib_csv.is_file():
            sib_rows = list(csv.DictReader(sib_csv.read_text(encoding="utf-8").splitlines()))
            if len(sib_rows) != 20:
                return fail(f"Viewer CSV row count mismatch: {len(sib_rows)}")
            for idx, y0 in enumerate(range(1526, 1826, 15)):
                ys = list(range(y0, y0 + 15))
                act = [y for y in ys if bcn_lv[y][5] > 0]
                l2p = [y for y in act if sum(bcn_lv[y][1:5]) > 0]
                want_e = round(100.0 * len(l2p) / len(act), 1)
                want_a = round(100.0 * len(act) / len(ys), 1)
                if abs(float(sib_rows[idx]["escalation_pct"]) - want_e) > 1e-6 or abs(float(sib_rows[idx]["any_prayer_pct"]) - want_a) > 1e-6:
                    return fail(f"Viewer CSV mismatch at window {y0}-{y0+14}")

        # Verify CATAV zero-coded lacuna count & shift reduction (L_min=10)
        ys_243 = list(range(1601, 1844))
        lac = {c: set() for c in CAT7}
        for c in CAT7:
            ysf = sorted(rog[c].keys())
            cs0, cl = None, 0
            for y in ysf:
                if rog[c][y] == 0.0:
                    if cl == 0:
                        cs0 = y
                    cl += 1
                else:
                    if cl >= 10:
                        lac[c].update(range(cs0, y))
                    cl = 0
            if cl >= 10:
                lac[c].update(range(cs0, ysf[-1] + 1))
        slots_243 = sum(1 for y in ys_243 for c in CAT7 if y in lac[c])
        if slots_243 != 349:
            return fail(f"CATAV lacuna slot count mismatch: {slots_243}")

        # Verify 1786-1825 severe drought counts (Annual < 350 mm)
        d1 = [y for y in range(1786, 1814) if prec[y]["ann"] < 350.0]
        d2 = [y for y in range(1814, 1826) if prec[y]["ann"] < 350.0]
        l2_d1 = sum(1 for y in d1 if sum(bcn_lv[y][1:5]) > 0)
        l2_d2 = sum(1 for y in d2 if sum(bcn_lv[y][1:5]) > 0)

        perm_str = "skipped"
        if not ns.skip_perms:
            p_res = []
            for blk in (1, 3, 5):
                rng = random.Random(PERM_SEED + blk * 17)
                blocks = [esc_vec[k:k + blk] for k in range(0, len(esc_vec), blk)]
                ge = 0
                for _ in range(2000):
                    if blk == 1:
                        pm = esc_vec[:]
                        rng.shuffle(pm)
                    else:
                        order = list(range(len(blocks)))
                        rng.shuffle(order)
                        pm = [x for o in order for x in blocks[o]]
                    pz, _, _ = best_2break_z(pm, min_len=15)
                    if pz >= z2 - 1e-12:
                        ge += 1
                p_res.append(f"blk{blk}={(ge+1)/2001:.5f}")
            perm_str = ", ".join(p_res)

        out_ow = sum(owda[y]["BCN_4"] for y in range(1601, 1826) if y < 1758 or y > 1813) / 169.0
        in_ow = sum(owda[y]["BCN_4"] for y in range(1758, 1814)) / 56.0
        print(f"VERIFIED barcelona-rogations-escalation-collapse-001")
        print(f"  Blind 2-break: {y_start}-{y_end} |Z|={z2:.4f} | inside={in_k}/{in_n} ({100*in_k/in_n:.1f}%) vs outside={out_k}/{out_n} ({100*out_k/out_n:.1f}%) | OR={or2:.2f} Fisher p={fp2:.2e}")
        print(f"  Global scan permutations (N=2000): {perm_str}")
        print(f"  OWDA BCN scPDSI (1601-1825): outside={out_ow:+.3f} vs 1758-1813={in_ow:+.3f}")
        print(f"  Instrumental Annual<350mm (1786-1825): 1786-1813 L2+={l2_d1}/{len(d1)} vs 1814-1825 L2+={l2_d2}/{len(d2)}")
        print(f"  CATAV lacuna slots (>=10y zero runs, 1601-1843): {slots_243}/1701 ({100*slots_243/1701:.1f}%)")
        return 0
    except (urllib.error.URLError, OSError, RuntimeError, ValueError, zipfile.BadZipFile) as exc:
        return fail(str(exc), 1)


if __name__ == "__main__":
    sys.exit(main())
