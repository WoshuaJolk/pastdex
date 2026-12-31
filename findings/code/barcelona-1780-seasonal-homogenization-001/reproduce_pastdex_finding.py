#!/usr/bin/env python3
"""
Authorized end-to-end public reproduction and verification script for PastDex:
  barcelona-1780-seasonal-homogenization-001

Zero third-party SMC, NOAA GHCNm, NOAA GHCN-Daily, or ECA&D station tables are
redistributed with this script. Users retrieve all official upstream files
directly via `--fetch-providers` (or supply local copies via `--provider-dir`,
`--bundle-data-dir`, or `--compact-json`):
  - Dated NOAA GHCNm daily archive (`v4.0.1.20261228`,
    `ghcn-m_v4.00.00_temp_s17600102_e20261228_c20261228.tar.gz`; NOAA record
    C00950 / DOI 10.7289/V5XW4GTH states daily updates will not be retained
    long-term, and directory listings on 30-31 December 2026 plus Zenodo deposit
    10.5281/zenodo.22262408 indicate ~90-day / roughly three-month retention
    with expected removal around late March 2027) with pinned tarball and
    internal `.qcu.dat`/`.qcf.dat`/`.inv` member SHA-256 digests when HTTP 200;
    on HTTP 404 expiry, emits a concise notice (no traceback) and falls back
    automatically to NOAA's live `ghcnm.tavg.latest` build under explicitly
    declared tolerances (0.05 C viewer/D/steps/harmonic, 0.06 C LOPO minima,
    0.10 C/century paired slopes; build-dependent annual residuals, J, 1982 step,
    and v1 rule outcomes printed with the build date without hard-gating),
  - Dated January 2026 SMC file (`Barcelona_TM_m_1780_2025.txt`) with exact
    SHA-256 pin, and the annually updated in-place Open Data Barcelona municipal
    CSV (`TemperaturesBCNDesDe1780.csv`) gated strictly on its canonical
    1780-2025 row digest (allowing post-2025 yearly appends without breaking
    reproduction),
  - Four NOAA GHCN-Daily station files gated strictly on their exact canonical
    1961-2014 TMAX digests (NOT volatile `.csv.gz` container digests) so ongoing
    daily NOAA appends do not break reproduction.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
from decimal import Decimal, InvalidOperation
import gzip
import hashlib
import json
import math
import os
import pathlib
import ssl
import sys
import tarfile
import tempfile
import urllib.error
import urllib.request
import zlib
from collections import defaultdict
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
MON_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
NONLEAP_DAYS = np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], dtype=np.float64)
NONLEAP_CENTERS = np.cumsum(NONLEAP_DAYS) - NONLEAP_DAYS / 2.0

PEER_NAMES = {
    "FR000007747": "Perpignan",
    "FR013055001": "Marseille",
    "ITXLT026449": "Genoa",
    "ITE00105250": "Palermo",
    "FR000007630": "Toulouse",
    "ITE00100550": "Bologna",
    "SPE00119936": "Cadiz",
    "GIM00008495": "Gibraltar",
    "PO000008535": "Lisbon",
    "SP000003195": "Madrid",
    "SP000009981": "Ebre",
    "SPE00119891": "Barcelona-Fabra",
}

ARCHIVE_FILENAME = "ghcn-m_v4.00.00_temp_s17600102_e20261228_c20261228.tar.gz"
LATEST_QCU_FILENAME = "ghcnm.tavg.latest.qcu.tar.gz"
LATEST_QCF_FILENAME = "ghcnm.tavg.latest.qcf.tar.gz"
LATEST_URLS = {
    LATEST_QCU_FILENAME: "https://www.ncei.noaa.gov/pub/data/ghcn/v4/ghcnm.tavg.latest.qcu.tar.gz",
    LATEST_QCF_FILENAME: "https://www.ncei.noaa.gov/pub/data/ghcn/v4/ghcnm.tavg.latest.qcf.tar.gz",
}

PROVIDER_URLS = {
    "Barcelona_TM_m_1780_2025.txt": "https://static-m.meteo.cat/wordpressweb/wp-content/uploads/2026/01/13162130/Barcelona_TM_m_1780_2025.txt",
    "TemperaturesBCNDesDe1780.csv": "https://opendata-ajuntament.barcelona.cat/data/dataset/73f09843-ab4e-4f13-81fb-b801ca371909/resource/0e3b6840-7dff-4731-a556-44fac28a7873/download",
    ARCHIVE_FILENAME: "https://www.ncei.noaa.gov/data/global-historical-climatology-network-monthly/v4/temperature/archive/ghcn-m_v4.00.00_temp_s17600102_e20261228_c20261228.tar.gz",
    "SPE00155259.csv.gz": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/SPE00155259.csv.gz",
    "SP000009981.csv.gz": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/SP000009981.csv.gz",
    "SP000008181.csv.gz": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/SP000008181.csv.gz",
    "FR000007747.csv.gz": "https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/FR000007747.csv.gz",
}

DAILY_STATIONS = {
    "Airport": ("SP000008181", "SP000008181.csv.gz", "SP000008181_daily.csv.gz"),
    "Ebre": ("SP000009981", "SP000009981.csv.gz", "SP000009981_daily.csv.gz"),
    "Fabra": ("SPE00155259", "SPE00155259.csv.gz", "SPE00155259_daily.csv.gz"),
    "Perpignan": ("FR000007747", "FR000007747.csv.gz", "FR000007747_daily.csv.gz"),
}

EXPECTED = {
  "adj_runs": [
    {
      "f_minus_u_c": 1.85,
      "first": "1886-03",
      "last": "1893-02",
      "matched_months": 61
    },
    {
      "f_minus_u_c": 0.69,
      "first": "1893-03",
      "last": "1910-11",
      "matched_months": 188
    },
    {
      "f_minus_u_c": 0.41,
      "first": "1910-12",
      "last": "1998-01",
      "matched_months": 965
    },
    {
      "f_minus_u_c": 0.0,
      "first": "1998-02",
      "last": "2014-11",
      "matched_months": 201
    }
  ],
  "bundle_data_sha256": {
    "Barcelona_TM_m_1780_2025.txt": "4d675af1ed30c5202a80d00e4b5ca9f8e8c219797956461d9e0ed2098367e74f",
    "TemperaturesBCNDesDe1780.csv": "088a5ff2411e66a2ab0fb06382c8e39a9b75a7010808078c569debc1130620ae",
    "ghcnm_v4_qcf_subset.csv": "4cd1d87c26579c61dcc89f1c15ede04cdff85353cca3e8676cd53f2cb9567cdd",
    "ghcnm_v4_qcu_subset.csv": "945b270bd454168a94bf5cc1f7eb3863a25cba18908e938970fd508c2b2a9921"
  },
  "c4f_n_usable": 185,
  "c4f_step_c": 1.3077,
  "c4f_step_yr": 1862,
  "c7f_early_d": -1.4658,
  "c7f_early_n": 29,
  "c7f_harm_ci_hi": 1.8616,
  "c7f_harm_ci_lo": 1.3403,
  "c7f_harm_range": 1.5981,
  "c7f_n_usable": 188,
  "c7f_peak_doy": 5.99,
  "c7f_step_c": 1.6344,
  "c7f_step_yr": 1858,
  "c7u_b5_p": 0.0005,
  "c7u_n_usable": 188,
  "c7u_step_c": 1.6578,
  "c7u_step_yr": 1858,
  "compact_data_sha256": "4713a14899befa220e17f9ae48c4e59448b332c271bb2b73f3d6cd5f006ca795",
  "consec_winter_steps": {
    "C4_F": {
      "step_c": 1.3003,
      "year": 1862
    },
    "C7_F": {
      "step_c": 1.5892,
      "year": 1858
    },
    "C7_U": {
      "step_c": 1.6079,
      "year": 1858
    },
    "E6_F": {
      "step_c": 1.5921,
      "year": 1862
    }
  },
  "daily_canonical_1961_2014_sha256": {
    "Airport": "be5d447540fc5bb55bf6beb15296db47864e674a00288591748f148fbd06d717",
    "Ebre": "ab667aa7ab0c09b1c99fb7833d08694fa15a858b823faaa9b856eb696ef3b4fd",
    "Fabra": "f07ae3cedaf5a3520dd3469872cd21c1b0b72e1dcce14d199934d7d99ac64889",
    "Perpignan": "d010a6f777080e5c2c2f92e691d4b79215ba11ee7e7380cab5fec9e56e041116"
  },
  "e6f_n_usable": 213,
  "e6f_step_c": 1.5748,
  "e6f_step_yr": 1862,
  "eb_early_ann": 0.0542,
  "eb_early_ann_same51": 0.0447,
  "eb_early_d": 0.8868,
  "eb_early_jja": 0.5624,
  "eb_lopo_min": 0.7007,
  "eb_lopo_min_name": "Marseille",
  "eb_lopo_min_sid": "FR013055001",
  "eb_v1_failed": [],
  "ens_w82": 0.6107,
  "ens_w82_hi": 0.7916,
  "ens_w82_lo": 0.4298,
  "fab_pairs_perm_b5_x6": {
    "Airport": 0.006,
    "Ebre": 0.1199,
    "Perpignan": 0.021
  },
  "fab_pairs_w82": {
    "Airport": 0.5685,
    "Ebre": 0.5993,
    "Perpignan": 0.6644
  },
  "fam_exc_c4f": {
    "b10": 272,
    "b15": 485,
    "b3": 7,
    "b5": 46
  },
  "fam_exc_strongest": {
    "b10": 0,
    "b15": 0,
    "b3": 0,
    "b5": 0
  },
  "fam_p_c4f": {
    "b10": 0.136432,
    "b15": 0.242879,
    "b3": 0.003998,
    "b5": 0.023488
  },
  "fam_p_strongest": {
    "b10": 0.0005,
    "b15": 0.0005,
    "b3": 0.0005,
    "b5": 0.0005
  },
  "fam_strongest_panel": "E6_F",
  "fu_slope_diff": -0.00741,
  "late_gt_0p02": 111,
  "late_max_indiv": 0.22,
  "late_max_indiv_ym": "2007-12",
  "late_max_mean": 0.0188,
  "late_valid_months": 203,
  "latest_tolerances": {
    "fam_c4_exc": 80,
    "fam_strong_exc_max": 5,
    "fu_slope_c_per_cen": 0.05,
    "lopo_min_c": 0.06,
    "paired_slope_c_per_cen": 0.1,
    "peak_doy_days": 2.0,
    "perm_p": 0.005,
    "phase_deg": 1.0,
    "seasonal_contrast_c": 0.05,
    "step_c": 0.05,
    "viewer_csv_c": 0.05
  },
  "lb_early_ann": 0.0408,
  "lb_early_ann_same51": 0.0175,
  "lb_early_d": 0.6125,
  "lb_early_jja": 0.3844,
  "lb_lopo_min": 0.3568,
  "lb_lopo_min_name": "Marseille",
  "lb_lopo_min_sid": "FR013055001",
  "lb_v1_failed": [
    "d_gt_0p65",
    "jja_gt_0p40"
  ],
  "n6_n_aligned": 81,
  "n6_n_ann": 55,
  "n6_n_no1998": 80,
  "n6_n_seas": 51,
  "od_diff_count": 37,
  "od_diff_max": 0.1,
  "od_diff_sum": -0.13,
  "opendata_canonical_1780_2025_sha256": "ec38d264b6fdc304a103034fbbe2fb84a42d2d6e7fb20a101126a9c50539a951",
  "paired_n_35": 180,
  "paired_n_62": 159,
  "paired_slope_35": 0.7516,
  "paired_slope_62": 0.3677,
  "panels": {
    "C4_NW_Med": [
      "FR000007630",
      "FR000007747",
      "FR013055001",
      "ITXLT026449"
    ],
    "C7_Maritime": [
      "FR000007747",
      "FR013055001",
      "GIM00008495",
      "ITE00105250",
      "ITXLT026449",
      "PO000008535",
      "SPE00119936"
    ],
    "E6_LongSpan": [
      "FR000007630",
      "FR000007747",
      "FR013055001",
      "ITE00100550",
      "ITE00105250",
      "ITXLT026449"
    ],
    "N6_Ebre": [
      "FR000007630",
      "FR000007747",
      "FR013055001",
      "ITXLT026449",
      "SP000003195",
      "SP000009981"
    ],
    "N6_Lisbon": [
      "FR000007630",
      "FR000007747",
      "FR013055001",
      "ITXLT026449",
      "PO000008535",
      "SP000003195"
    ]
  },
  "phase_deg": 156.34,
  "provider_pinned_sha256": {
    "Barcelona_TM_m_1780_2025.txt": "4d675af1ed30c5202a80d00e4b5ca9f8e8c219797956461d9e0ed2098367e74f",
    "ghcn-m_v4.00.00_temp_s17600102_e20261228_c20261228.tar.gz": "ba0469818fca044e8b579b760ff162f0a699218d57854c600b70c50e916bf50c"
  },
  "upstream_archive_sha256": "ba0469818fca044e8b579b760ff162f0a699218d57854c600b70c50e916bf50c",
  "upstream_member_sha256": {
    "qcf.dat": "da51b171594d76952623f7c4fa8beead39ceacb4e06923506344291b27de0e2e",
    "qcf.inv": "e65b84d3096f4515c99298f9509179dd6e1f2e21ee4cb256509f6090d26b5b3c",
    "qcu.dat": "e2f02edabcb452d05c9bc20c2a843306993bf78b2610b7434706e7b1a5fcd770",
    "qcu.inv": "e65b84d3096f4515c99298f9509179dd6e1f2e21ee4cb256509f6090d26b5b3c"
  },
  "upstream_version": "v4.0.1.20261228"
}

_VALUE_FLAGS = frozenset({"--provider-dir", "--bundle-data-dir", "--compact-json", "--write-compact"})
_BOOL_FLAGS = frozenset({"--fetch-providers", "--allow-latest-vintage", "-h", "--help"})
_ALL_FLAGS = _VALUE_FLAGS | _BOOL_FLAGS


def _prevalidate_argv(raw_argv: list[str], ap: argparse.ArgumentParser) -> None:
    seen: set[str] = set()
    i = 0
    while i < len(raw_argv):
        tok = raw_argv[i]
        if not tok.startswith("-"):
            ap.error(f"Unexpected positional argument rejected: {tok!r}")
        if "=" in tok:
            flag, _ = tok.split("=", 1)
            if flag not in _VALUE_FLAGS:
                ap.error(f"Unknown, abbreviated, or non-value option rejected: {flag!r}")
            if flag in seen:
                ap.error(f"Repeated CLI option rejected: {flag}")
            seen.add(flag)
            i += 1
            continue
        if tok not in _ALL_FLAGS:
            ap.error(f"Unknown or abbreviated option rejected: {tok!r}")
        if tok in seen:
            ap.error(f"Repeated CLI option rejected: {tok}")
        seen.add(tok)
        if tok in _VALUE_FLAGS:
            if i + 1 >= len(raw_argv):
                ap.error(f"CLI option {tok} requires a value.")
            i += 2
        else:
            i += 1


def _sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def _no_dup(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise RuntimeError(f"Duplicate JSON key: {k!r}")
        out[k] = v
    return out


def _no_nf(tok):
    raise RuntimeError(f"Non-finite JSON token: {tok!r}")


class _DownloadError(RuntimeError):
    """Concise user-facing network/HTTP failure (printed without raw traceback)."""


class _CleanFailure(RuntimeError):
    """Concise user-facing fallback/archive/tolerance failure (printed without raw traceback)."""


def _chk_near(actual: float, expected: float, tol: float, label: str, *, clean_ver: str | None = None) -> None:
    if not math.isfinite(actual) or abs(actual - expected) > tol:
        if clean_ver is not None:
            raise _CleanFailure(
                f"NOAA build {clean_ver}: {label} outside declared tolerance: "
                f"observed={actual:.4f} vs reference={expected:.4f} (tol=+/-{tol})"
            )
        raise RuntimeError(f"Verification mismatch for {label}: actual={actual} vs expected={expected} (tol={tol})")


def _download_file(url: str, dst: pathlib.Path, *, return_404: bool = False) -> bool:
    dst.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "pastdex-barcelona-1780-reproducer/8.0"})
    ctx = ssl.create_default_context()
    tmp_p = dst.with_name(f".{dst.name}.tmp.{os.getpid()}")
    try:
        with urllib.request.urlopen(req, context=ctx, timeout=240) as resp, tmp_p.open("wb") as out:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                out.write(chunk)
        os.replace(str(tmp_p), str(dst))
        return True
    except urllib.error.HTTPError as exc:
        if tmp_p.exists():
            try:
                tmp_p.unlink()
            except OSError:
                pass
        if return_404 and exc.code == 404:
            return False
        raise _DownloadError(f"HTTP {exc.code} ({exc.reason}) fetching {url}") from exc
    except urllib.error.URLError as exc:
        if tmp_p.exists():
            try:
                tmp_p.unlink()
            except OSError:
                pass
        raise _DownloadError(f"Network error fetching {url}: {exc.reason}") from exc
    except (TimeoutError, OSError) as exc:
        if tmp_p.exists():
            try:
                tmp_p.unlink()
            except OSError:
                pass
        raise _DownloadError(f"Connection/timeout error fetching {url}: {exc}") from exc
    except BaseException:
        if tmp_p.exists():
            try:
                tmp_p.unlink()
            except OSError:
                pass
        raise


def _parse_meteocat_txt(path: pathlib.Path) -> dict[int, list[float]]:
    data: dict[int, list[float]] = {}
    for ln in path.read_text(encoding="utf-8", errors="strict").splitlines():
        parts = ln.strip().split()
        if len(parts) == 13 and parts[0].isdigit():
            yr = int(parts[0])
            if yr in data:
                raise RuntimeError(f"Duplicate Meteocat year {yr}")
            vals = [round(float(x), 2) for x in parts[1:]]
            if any(not math.isfinite(v) for v in vals):
                raise RuntimeError(f"Non-finite Meteocat temperature in {yr}")
            data[yr] = vals
    if len(data) != 246 or min(data) != 1780 or max(data) != 2025:
        raise RuntimeError(f"Invalid Meteocat span: n={len(data)}")
    return data


def _parse_opendata_csv(path: pathlib.Path) -> dict[int, list[float]]:
    """Parse annually updated Open Data Barcelona CSV, skipping post-2025 rows before float conversion so partial future years never fail."""
    data: dict[int, list[float]] = {}
    seen_years: set[int] = set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        rdr = csv.reader(f)
        hdr = next(rdr, None)
        if not hdr or len(hdr) != 13:
            raise RuntimeError("Malformed Open Data BCN CSV header")
        for row in rdr:
            if not row:
                continue
            if not row[0].strip().isdigit():
                raise RuntimeError(f"Malformed Open Data BCN row: {row[:3]!r}")
            yr = int(row[0].strip())
            if yr in seen_years:
                raise RuntimeError(f"Duplicate Open Data BCN year {yr}")
            seen_years.add(yr)
            if yr > 2025:
                continue
            if len(row) != 13:
                raise RuntimeError(f"Malformed Open Data BCN row: {row[:3]!r}")
            vals = [round(float(x), 2) for x in row[1:13]]
            if any(not math.isfinite(v) for v in vals):
                raise RuntimeError(f"Non-finite Open Data BCN value in {yr}")
            data[yr] = vals
    missing = [y for y in range(1780, 2026) if y not in data]
    if missing:
        raise RuntimeError(f"Open Data BCN CSV missing required 1780-2025 year(s): {missing[:5]}")
    return {y: data[y] for y in range(1780, 2026)}


def _verify_opendata_canonical_digest(od: dict[int, list[float]]) -> None:
    canon = {str(y): [round(float(v), 2) for v in od[y]] for y in range(1780, 2026)}
    got = hashlib.sha256(json.dumps(canon, separators=(",", ":"), sort_keys=True).encode("utf-8")).hexdigest()
    exp = EXPECTED["opendata_canonical_1780_2025_sha256"]
    if got != exp:
        raise RuntimeError(
            f"Open Data Barcelona canonical 1780-2025 digest mismatch: got {got[:16]}, expected {exp[:16]}"
        )


def _parse_ghcnm_dated_archive_12(
    tar_path: pathlib.Path, target_sids: set[str], allow_latest: bool
) -> tuple[str, dict[str, str], dict[str, dict[str, list[float | None]]], dict[str, dict[str, list[float | None]]]]:
    """Stream-hash and extract all 12 stations from dated NOAA GHCNm rolling archive (low peak RAM)."""
    qcu_out: dict[str, dict[str, list[float | None]]] = {sid: {} for sid in sorted(target_sids)}
    qcf_out: dict[str, dict[str, list[float | None]]] = {sid: {} for sid in sorted(target_sids)}
    member_sha: dict[str, str] = {}
    vers: dict[str, str] = {}
    try:
        with tarfile.open(tar_path, "r:gz") as tf:
            for m in tf.getmembers():
                base = m.name.split("/")[-1]
                matched_tag = None
                for tag in ("qcu.inv", "qcu.dat", "qcf.inv", "qcf.dat"):
                    if base.endswith("." + tag):
                        matched_tag = tag
                        break
                if matched_tag is None:
                    continue
                if matched_tag in member_sha:
                    raise _CleanFailure(f"Duplicate member {matched_tag} in {tar_path.name}")
                vers[matched_tag] = ".".join(base.split(".")[2:6])
                ef = tf.extractfile(m)
                if ef is None:
                    raise _CleanFailure(f"Unreadable member {m.name} in {tar_path.name}")
                h = hashlib.sha256()
                if matched_tag.endswith(".inv"):
                    for chunk in iter(lambda: ef.read(65536), b""):
                        h.update(chunk)
                else:
                    dest = qcu_out if matched_tag.startswith("qcu") else qcf_out
                    for raw_ln in ef:
                        h.update(raw_ln)
                        ln = raw_ln.decode("utf-8", errors="strict").rstrip("\r\n")
                        if len(ln) < 115 or ln[15:19] != "TAVG":
                            continue
                        sid = ln[0:11].strip()
                        if sid not in target_sids:
                            continue
                        yr = int(ln[11:15])
                        if not (1808 <= yr <= 2020):
                            continue
                        vals: list[float | None] = []
                        for i in range(12):
                            iv = int(ln[19 + i * 8 : 24 + i * 8])
                            vals.append(None if iv == -9999 else round(iv / 100.0, 2))
                        dest[sid][str(yr)] = vals
                member_sha[matched_tag] = h.hexdigest()
    except (tarfile.TarError, EOFError, zlib.error, OSError) as exc:
        try:
            tar_path.unlink()
        except OSError:
            pass
        raise _CleanFailure(f"Corrupt or truncated NOAA archive {tar_path.name} (removed broken cache file): {exc}") from exc
    missing = [t for t in ("qcu.inv", "qcu.dat", "qcf.inv", "qcf.dat") if t not in member_sha]
    if missing:
        try:
            tar_path.unlink()
        except OSError:
            pass
        raise _CleanFailure(f"Wrong or incomplete NOAA archive {tar_path.name} (missing {missing}; removed broken cache file)")
    if not allow_latest:
        for tag, exp_h in EXPECTED["upstream_member_sha256"].items():
            if member_sha[tag] != exp_h:
                raise RuntimeError(f"GHCNm archive member {tag} SHA-256 mismatch: got {member_sha[tag]}, expected {exp_h}")
        if len(set(vers.values())) != 1 or vers["qcf.dat"] != EXPECTED["upstream_version"]:
            raise RuntimeError(f"GHCNm internal version mismatch: {vers} != {EXPECTED['upstream_version']}")
    return vers["qcf.dat"], member_sha, qcu_out, qcf_out


def _parse_ghcnm_split_tarballs_12(
    qcu_tar: pathlib.Path, qcf_tar: pathlib.Path, target_sids: set[str]
) -> tuple[str, dict[str, str], dict[str, dict[str, list[float | None]]], dict[str, dict[str, list[float | None]]]]:
    """Stream-hash and extract all 12 stations from live NOAA GHCNm v4 latest split tarballs (low peak RAM)."""
    qcu_out: dict[str, dict[str, list[float | None]]] = {sid: {} for sid in sorted(target_sids)}
    qcf_out: dict[str, dict[str, list[float | None]]] = {sid: {} for sid in sorted(target_sids)}
    member_sha: dict[str, str] = {}
    vers: dict[str, str] = {}
    for flavor, tpath, dest in (("qcu", qcu_tar, qcu_out), ("qcf", qcf_tar, qcf_out)):
        try:
            with tarfile.open(tpath, "r:gz") as tf:
                for m in tf.getmembers():
                    base = m.name.split("/")[-1]
                    matched_tag = None
                    for suf in (f"{flavor}.inv", f"{flavor}.dat"):
                        if base.endswith("." + suf):
                            matched_tag = suf
                            break
                    if matched_tag is None:
                        continue
                    if matched_tag in member_sha:
                        raise _CleanFailure(f"Duplicate member {matched_tag} in {tpath.name}")
                    vers[matched_tag] = ".".join(base.split(".")[2:6])
                    ef = tf.extractfile(m)
                    if ef is None:
                        raise _CleanFailure(f"Unreadable member {m.name} in {tpath.name}")
                    h = hashlib.sha256()
                    if matched_tag.endswith(".inv"):
                        for chunk in iter(lambda: ef.read(65536), b""):
                            h.update(chunk)
                    else:
                        for raw_ln in ef:
                            h.update(raw_ln)
                            ln = raw_ln.decode("utf-8", errors="strict").rstrip("\r\n")
                            if len(ln) < 115 or ln[15:19] != "TAVG":
                                continue
                            sid = ln[0:11].strip()
                            if sid not in target_sids:
                                continue
                            yr = int(ln[11:15])
                            if not (1808 <= yr <= 2020):
                                continue
                            vals: list[float | None] = []
                            for i in range(12):
                                iv = int(ln[19 + i * 8 : 24 + i * 8])
                                vals.append(None if iv == -9999 else round(iv / 100.0, 2))
                            dest[sid][str(yr)] = vals
                    member_sha[matched_tag] = h.hexdigest()
        except (tarfile.TarError, EOFError, zlib.error, OSError) as exc:
            try:
                tpath.unlink()
            except OSError:
                pass
            raise _CleanFailure(f"Corrupt or truncated NOAA archive {tpath.name} (removed broken cache file): {exc}") from exc
    missing = [t for t in ("qcu.inv", "qcu.dat", "qcf.inv", "qcf.dat") if t not in member_sha]
    if missing:
        for bp in (qcu_tar, qcf_tar):
            try:
                bp.unlink()
            except OSError:
                pass
        raise _CleanFailure(f"Wrong or incomplete NOAA latest archive (missing {missing}; removed broken cache files)")
    if len(set(vers.values())) != 1:
        for bp in (qcu_tar, qcf_tar):
            try:
                bp.unlink()
            except OSError:
                pass
        raise _CleanFailure(f"Mismatched NOAA latest QCU/QCF build dates ({vers}); removed mismatched cache files - re-run --fetch-providers.")
    return vers["qcf.dat"], member_sha, qcu_out, qcf_out


def _parse_ghcnm_subset_csv_12(csv_path: pathlib.Path, target_sids: set[str]) -> dict[str, dict[str, list[float | None]]]:
    out: dict[str, dict[str, list[float | None]]] = {sid: {} for sid in sorted(target_sids)}
    with csv_path.open(encoding="utf-8", newline="") as f:
        rdr = csv.DictReader(f)
        for row in rdr:
            sid = row["station_id"].strip()
            if sid not in target_sids:
                continue
            yr = int(row["year"])
            if not (1808 <= yr <= 2020):
                continue
            vals = [None if row[f"m{m:02d}"].strip() == "" else round(float(row[f"m{m:02d}"]), 2) for m in range(1, 13)]
            out[sid][str(yr)] = vals
    return out


def _parse_ghcnd_monthly_millideg(gz_path: pathlib.Path, exp_sid: str) -> dict[str, list[int | None]]:
    buckets: dict[tuple[int, int], list[float]] = defaultdict(list)
    seen: set[tuple[str, str, str]] = set()
    with gzip.open(gz_path, "rt", encoding="utf-8", newline="") as f:
        for line_no, row in enumerate(csv.reader(f), 1):
            if len(row) != 8:
                raise RuntimeError(f"Malformed GHCN-Daily row len {len(row)} at line {line_no} in {gz_path.name}")
            sid, dt_s, elem, val_s, qflag = row[0].strip(), row[1].strip(), row[2].strip(), row[3].strip(), row[5].strip()
            if sid != exp_sid:
                raise RuntimeError(f"Station ID mismatch in {gz_path.name}: {sid!r} != {exp_sid!r}")
            if len(dt_s) != 8 or not dt_s.isdigit():
                raise RuntimeError(f"Invalid date token {dt_s!r} in {gz_path.name}")
            y, m, d = int(dt_s[:4]), int(dt_s[4:6]), int(dt_s[6:8])
            _dt.date(y, m, d)
            k = (sid, dt_s, elem)
            if k in seen:
                raise RuntimeError(f"Duplicate GHCN-Daily key {k} in {gz_path.name}")
            seen.add(k)
            if elem != "TMAX" or val_s in ("", "-9999") or qflag != "":
                continue
            iv = int(val_s)
            if iv == -9999:
                continue
            if 1961 <= y <= 2014:
                buckets[(y, m)].append(iv / 10.0)
    monthly: dict[int, list[int | None]] = {}
    for (y, m), vals in buckets.items():
        if len(vals) >= 20:
            if y not in monthly:
                monthly[y] = [None] * 12
            monthly[y][m - 1] = int(round(float(np.mean(vals)) * 1000.0))
    return {str(y): monthly[y] for y in sorted(monthly)}


def _verify_daily_canonical_digests(daily_milli: dict[str, dict[str, list[int | None]]], allow_latest: bool) -> None:
    for st_name in ("Airport", "Ebre", "Fabra", "Perpignan"):
        got = hashlib.sha256(
            json.dumps(daily_milli[st_name], separators=(",", ":"), sort_keys=True).encode("utf-8")
        ).hexdigest()
        exp = EXPECTED["daily_canonical_1961_2014_sha256"][st_name]
        if not allow_latest and got != exp:
            raise RuntimeError(
                f"GHCN-Daily {st_name} canonical 1961-2014 TMAX digest mismatch: got {got[:16]}, expected {exp[:16]}"
            )


def _build_canonical_pkg(
    tm: dict[int, list[float]],
    od: dict[int, list[float]],
    qcu_12: dict[str, dict[str, list[float | None]]],
    qcf_12: dict[str, dict[str, list[float | None]]],
    daily_milli: dict[str, dict[str, list[int | None]]],
    upstream_ver: str,
    archive_sha: str,
    member_sha: dict[str, str],
) -> tuple[dict, bytes]:
    od_diffs = []
    for y in sorted(set(tm) & set(od)):
        for m in range(12):
            diff = round(float(od[y][m] - tm[y][m]), 2)
            if abs(diff) > 1e-6:
                od_diffs.append([int(y), int(m + 1), diff])
    pkg = {
        "ghcnm_qcf": qcf_12,
        "ghcnm_qcu": qcu_12,
        "ghcnd_monthly_tmax_millideg_1961_2014": daily_milli,
        "meteocat_tm": {str(y): tm[y] for y in sorted(tm)},
        "monthly_station_count": len(qcf_12),
        "opendata_bcn_37_diffs": od_diffs,
        "panels": EXPECTED["panels"],
        "schema_version": "8.0.0",
        "upstream_archive_sha256": archive_sha,
        "upstream_member_sha256": member_sha,
        "upstream_version": upstream_ver,
    }
    raw = (json.dumps(pkg, separators=(",", ":"), sort_keys=True, ensure_ascii=True, allow_nan=False) + "\n").encode("utf-8")
    return pkg, raw


def _load_from_providers(pdir: pathlib.Path, fetch: bool, allow_latest: bool) -> tuple[dict, bytes, bool]:
    target_sids = set()
    for sids in EXPECTED["panels"].values():
        target_sids.update(sids)
    target_sids.add("SPE00119891")

    # 1) Retrieve & verify Meteocat (exact SHA-256), Open Data BCN (canonical 1780-2025 digest), and 4 GHCN-Daily files (canonical 1961-2014 TMAX digests).
    for fname, url in PROVIDER_URLS.items():
        if fname == ARCHIVE_FILENAME:
            continue
        fpath = pdir / fname
        pinned_h = EXPECTED["provider_pinned_sha256"].get(fname)
        if fetch:
            need_dl = not fpath.is_file()
            if not need_dl and pinned_h is not None and _sha256_file(fpath) != pinned_h:
                need_dl = True
            if need_dl:
                _download_file(url, fpath)
        if not fpath.is_file():
            raise _DownloadError(f"Missing required upstream file {fpath} (use --fetch-providers to download).")
        if pinned_h is not None:
            got_h = _sha256_file(fpath)
            if got_h != pinned_h:
                raise RuntimeError(f"Pinned upstream file {fname} SHA-256 mismatch: got {got_h}, expected {pinned_h}")

    tm = _parse_meteocat_txt(pdir / "Barcelona_TM_m_1780_2025.txt")
    od = _parse_opendata_csv(pdir / "TemperaturesBCNDesDe1780.csv")
    _verify_opendata_canonical_digest(od)
    daily_milli = {
        k: _parse_ghcnd_monthly_millideg(pdir / prov_fn, sid)
        for k, (sid, prov_fn, _b_fn) in DAILY_STATIONS.items()
    }
    _verify_daily_canonical_digests(daily_milli, allow_latest=False)

    # 2) Retrieve NOAA GHCNm v4: prefer dated rolling archive (v4.0.1.20261228); on HTTP 404 expiry (or --allow-latest-vintage), fall back cleanly to live latest!
    arch_p = pdir / ARCHIVE_FILENAME
    arch_pin = EXPECTED["provider_pinned_sha256"][ARCHIVE_FILENAME]
    used_latest_fallback = bool(allow_latest)
    if not used_latest_fallback:
        if arch_p.is_file() and _sha256_file(arch_p) == arch_pin:
            pass
        elif fetch:
            ok_arch = _download_file(PROVIDER_URLS[ARCHIVE_FILENAME], arch_p, return_404=True)
            if not ok_arch:
                print(
                    f"INFO: NOAA dated archive {EXPECTED['upstream_version']} ({ARCHIVE_FILENAME}) returned HTTP 404 "
                    "(daily updates not retained long-term per C00950; ~90-day retention per 30-31 Dec 2026 listings & Zenodo 10.5281/zenodo.22262408). "
                    "Falling back automatically to live NOAA GHCNm v4 latest build under declared tolerances."
                )
                used_latest_fallback = True
            else:
                got_h = _sha256_file(arch_p)
                if got_h != arch_pin:
                    raise RuntimeError(f"Pinned upstream file {ARCHIVE_FILENAME} SHA-256 mismatch: got {got_h}, expected {arch_pin}")
        else:
            if arch_p.is_file():
                got_h = _sha256_file(arch_p)
                if got_h != arch_pin:
                    raise RuntimeError(f"Pinned upstream file {ARCHIVE_FILENAME} SHA-256 mismatch: got {got_h}, expected {arch_pin}")
            elif (pdir / LATEST_QCU_FILENAME).is_file() and (pdir / LATEST_QCF_FILENAME).is_file():
                print(
                    f"INFO: Dated NOAA archive {ARCHIVE_FILENAME} not present in {pdir}; "
                    "using cached NOAA GHCNm v4 latest split tarballs under declared tolerances."
                )
                used_latest_fallback = True
            else:
                raise _DownloadError(f"Missing required upstream file {arch_p} (use --fetch-providers to download).")

    if used_latest_fallback:
        qcu_p = pdir / LATEST_QCU_FILENAME
        qcf_p = pdir / LATEST_QCF_FILENAME
        if fetch:
            if not qcu_p.is_file():
                _download_file(LATEST_URLS[LATEST_QCU_FILENAME], qcu_p)
            if not qcf_p.is_file():
                _download_file(LATEST_URLS[LATEST_QCF_FILENAME], qcf_p)
        if not qcu_p.is_file() or not qcf_p.is_file():
            raise _DownloadError(f"Missing NOAA latest split tarballs in {pdir} (use --fetch-providers to download).")
        ver, member_sha, qcu_12, qcf_12 = _parse_ghcnm_split_tarballs_12(qcu_p, qcf_p, target_sids)
        arch_digest = f"live_latest_qcu={_sha256_file(qcu_p)[:16]}_qcf={_sha256_file(qcf_p)[:16]}"
    else:
        ver, member_sha, qcu_12, qcf_12 = _parse_ghcnm_dated_archive_12(arch_p, target_sids, allow_latest=False)
        arch_digest = _sha256_file(arch_p)

    pkg, raw = _build_canonical_pkg(tm, od, qcu_12, qcf_12, daily_milli, ver, arch_digest, member_sha)
    return pkg, raw, used_latest_fallback


def _load_from_bundle_data_dir(ddir: pathlib.Path, allow_latest: bool) -> tuple[dict, bytes]:
    target_sids = set()
    for sids in EXPECTED["panels"].values():
        target_sids.update(sids)
    target_sids.add("SPE00119891")

    for fname, exp_h in EXPECTED["bundle_data_sha256"].items():
        fpath = ddir / fname
        if not fpath.is_file():
            raise FileNotFoundError(f"Missing bundle data file: {fpath}")
        got_h = _sha256_file(fpath)
        if not allow_latest and got_h != exp_h:
            raise RuntimeError(f"Bundle data file {fname} SHA-256 mismatch: got {got_h[:16]}, expected {exp_h[:16]}")

    ext_path = ddir / "extraction_manifest.json"
    ext_obj = json.loads(ext_path.read_text(encoding="utf-8"), object_pairs_hook=_no_dup, parse_constant=_no_nf)
    ver = str(ext_obj.get("upstream_version") or "")
    arch_h = str((ext_obj.get("upstream_dated_archive") or {}).get("sha256") or "")
    tars = ext_obj.get("upstream_tarballs") or {}
    member_sha = {
        "qcf.dat": str((tars.get("qcf") or {}).get("sha256") or ""),
        "qcf.inv": str((tars.get("qcf") or {}).get("member_inv_sha256") or ""),
        "qcu.dat": str((tars.get("qcu") or {}).get("sha256") or ""),
        "qcu.inv": str((tars.get("qcu") or {}).get("member_inv_sha256") or ""),
    }

    tm = _parse_meteocat_txt(ddir / "Barcelona_TM_m_1780_2025.txt")
    od = _parse_opendata_csv(ddir / "TemperaturesBCNDesDe1780.csv")
    _verify_opendata_canonical_digest(od)
    qcu_12 = _parse_ghcnm_subset_csv_12(ddir / "ghcnm_v4_qcu_subset.csv", target_sids)
    qcf_12 = _parse_ghcnm_subset_csv_12(ddir / "ghcnm_v4_qcf_subset.csv", target_sids)
    daily_milli = {
        k: _parse_ghcnd_monthly_millideg(ddir / b_fn, sid)
        for k, (sid, _prov_fn, b_fn) in DAILY_STATIONS.items()
    }
    _verify_daily_canonical_digests(daily_milli, allow_latest)
    return _build_canonical_pkg(tm, od, qcu_12, qcf_12, daily_milli, ver, arch_h, member_sha)


def _betacf(a: float, b: float, x: float) -> float:
    qab, qap, qam = a + b, a + 1.0, a - 1.0
    c = 1.0
    d = 1.0 - qab * x / qap
    if abs(d) < 1e-30:
        d = 1e-30
    d = 1.0 / d
    h = d
    for m in range(1, 200):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        if abs(d) < 1e-30:
            d = 1e-30
        c = 1.0 + aa / c
        if abs(c) < 1e-30:
            c = 1e-30
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-13:
            break
    return h


def _reg_ibeta(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    bt = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1.0 - x))
    if x < (a + 1.0) / (a + b + 2.0):
        return bt * _betacf(a, b, x) / a
    return 1.0 - bt * _betacf(b, a, 1.0 - x) / b


def welch_test(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float, float]:
    diff = float(np.mean(a) - np.mean(b))
    va, vb = float(np.var(a, ddof=1)), float(np.var(b, ddof=1))
    se2 = va / len(a) + vb / len(b)
    se = math.sqrt(se2)
    df = (se2 ** 2) / (((va / len(a)) ** 2) / (len(a) - 1) + ((vb / len(b)) ** 2) / (len(b) - 1))
    tv = abs(diff / se)
    p = _reg_ibeta(0.5 * df, 0.5, df / (df + tv * tv))
    lo, hi = 0.0, 20.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _reg_ibeta(0.5 * df, 0.5, df / (df + mid * mid)) > 0.05:
            lo = mid
        else:
            hi = mid
    tcrit = 0.5 * (lo + hi)
    return diff, p, diff - tcrit * se, diff + tcrit * se


def to_dict(raw: dict[str, list], scale: float = 1.0) -> dict[int, np.ndarray]:
    return {int(y): np.array([np.nan if v is None else float(v) * scale for v in row], dtype=np.float64) for y, row in raw.items()}


def clim(ser: dict[int, np.ndarray], y0: int, y1: int) -> np.ndarray:
    arr = np.array([ser[y] for y in range(y0, y1 + 1) if y in ser], dtype=np.float64)
    return np.array([float(np.mean(arr[:, m][np.isfinite(arr[:, m])])) for m in range(12)], dtype=np.float64)


def nanmed(mat: np.ndarray) -> np.ndarray:
    return np.array([float(np.median(mat[:, m][np.isfinite(mat[:, m])])) if np.any(np.isfinite(mat[:, m])) else np.nan for m in range(12)], dtype=np.float64)


def nanmean(mat: np.ndarray) -> np.ndarray:
    return np.array([float(np.mean(mat[:, m][np.isfinite(mat[:, m])])) if np.any(np.isfinite(mat[:, m])) else np.nan for m in range(12)], dtype=np.float64)


def panel_res(targ: dict[int, np.ndarray], refs: dict[str, dict[int, np.ndarray]], ids: list[str], b0: int, b1: int, y0: int, y1: int, min_r: int) -> dict[int, np.ndarray]:
    tc = clim(targ, b0, b1)
    rc = {s: clim(refs[s], b0, b1) for s in ids}
    out = {}
    for y in range(y0, y1 + 1):
        if y not in targ:
            continue
        rm = [refs[s][y] - rc[s] for s in ids if y in refs[s]]
        if len(rm) >= min_r:
            out[y] = (targ[y] - tc) - nanmed(np.array(rm, dtype=np.float64))
    return out


def d_series(rmap: dict[int, np.ndarray], consecutive_winter: bool = False) -> tuple[np.ndarray, np.ndarray]:
    ys, ds = [], []
    for y in sorted(rmap):
        r = rmap[y]
        if consecutive_winter:
            if (y - 1) not in rmap:
                continue
            w = np.array([rmap[y - 1][11], r[0], r[1]], dtype=np.float64)
        else:
            w = r[[0, 1, 11]]
        j = r[5:8]
        if np.all(np.isfinite(j)) and np.all(np.isfinite(w)):
            ys.append(y)
            ds.append(float(np.mean(j) - np.mean(w)))
    return np.array(ys, dtype=np.int64), np.array(ds, dtype=np.float64)


def best_step(ys: np.ndarray, ds: np.ndarray) -> tuple[int, float, float, list[int]]:
    n = len(ds)
    r0 = float(np.sum((ds - np.mean(ds)) ** 2))
    best_db, best_i = -1e18, -1
    cands = []
    for i in range(12, n - 11):
        if 1810 <= int(ys[i]) <= 1980:
            cands.append(i)
            a, b = ds[:i], ds[i:]
            r1 = float(np.sum((a - np.mean(a)) ** 2) + np.sum((b - np.mean(b)) ** 2))
            db = n * math.log(r0 / r1) - math.log(n)
            if db > best_db:
                best_db, best_i = db, i
    return int(ys[best_i]), float(np.mean(ds[best_i:]) - np.mean(ds[:best_i])), float(best_db), cands


def ols_slope(ys: np.ndarray, vs: np.ndarray) -> float:
    x = ys.astype(np.float64)
    dx = x - float(np.mean(x))
    return float(np.sum(dx * (vs - float(np.mean(vs)))) / np.sum(dx * dx)) * 100.0


def verify_viewer_csv_strict(
    csv_path: pathlib.Path,
    m12_f: np.ndarray,
    m12_u: np.ndarray,
    m12_b: np.ndarray,
    latest_mode: bool = False,
    build_ver: str = "unknown",
) -> float:
    """Enforce exact 5-cell rows, finite numeric values, and exact 2-decimal equality (or declared latest tolerance)."""
    exp_hdr = ["month_num", "month_name", "bcn_bias_1833_1861_c", "bcn_raw_qcu_1833_1861_c", "bcn_bias_1914_1979_c"]
    tol_csv = float(EXPECTED["latest_tolerances"]["viewer_csv_c"])
    max_abs_diff = 0.0
    with csv_path.open(encoding="utf-8", newline="") as f:
        raw_rows = list(csv.reader(f))
    if len(raw_rows) != 13:
        raise RuntimeError(f"Expected 1 header + 12 data rows in barcelona_solstice_cosine.csv, got {len(raw_rows)}")
    if raw_rows[0] != exp_hdr:
        raise RuntimeError(f"Viewer CSV header mismatch: {raw_rows[0]!r}")
    for m, r in enumerate(raw_rows[1:]):
        if len(r) != 5:
            raise RuntimeError(f"Viewer CSV row {m+1} must have exactly 5 cells, got {len(r)}")
        if not r[0].isdigit() or int(r[0]) != m + 1 or r[1] != MON_NAMES[m]:
            raise RuntimeError(f"Viewer CSV month key mismatch at row {m+1}: {r[0]!r}/{r[1]!r}")
        for col_i, (cell_s, raw_v) in enumerate([
            (r[2], float(m12_f[m])),
            (r[3], float(m12_u[m])),
            (r[4], float(m12_b[m])),
        ], 2):
            try:
                val_f = float(cell_s)
                dec_cell = Decimal(cell_s)
            except (ValueError, InvalidOperation) as exc:
                raise RuntimeError(f"Invalid numeric cell at row {m+1} col {col_i}: {cell_s!r}") from exc
            if not math.isfinite(val_f) or not dec_cell.is_finite():
                raise RuntimeError(f"Non-finite viewer CSV value rejected at row {m+1} col {col_i}: {cell_s!r}")
            exp_v = round(raw_v, 2)
            dec_exp = Decimal(f"{exp_v:.2f}")
            diff_v = abs(val_f - raw_v)
            if diff_v > max_abs_diff:
                max_abs_diff = diff_v
            if latest_mode:
                if abs(val_f - exp_v) > tol_csv + 1e-9:
                    raise _CleanFailure(
                        f"NOAA build {build_ver}: viewer_csv_row{m+1}_col{col_i} ({exp_hdr[col_i]} {MON_NAMES[m]}) "
                        f"outside declared tolerance: observed={raw_v:.4f} vs plotted={cell_s} (tol=+/-{tol_csv:.2f} C)"
                    )
            else:
                if dec_cell != dec_exp:
                    raise RuntimeError(f"Viewer CSV exact ordinate mismatch at row {m+1} col {col_i}: {cell_s!r} != {dec_exp}")
    return max_abs_diff


def verify_package(pkg: dict, raw_bytes: bytes, source_label: str, latest_mode: bool) -> int:
    actual_sha = hashlib.sha256(raw_bytes).hexdigest()
    ver = str(pkg.get("upstream_version") or "unknown")
    clean_ver = ver if latest_mode else None
    lt = EXPECTED["latest_tolerances"]
    tol_d = float(lt["seasonal_contrast_c"]) if latest_mode else 0.001
    tol_st = float(lt["step_c"]) if latest_mode else 0.001
    tol_lopo = float(lt["lopo_min_c"]) if latest_mode else 0.001
    tol_paired_sl = float(lt["paired_slope_c_per_cen"]) if latest_mode else 0.001
    tol_sl_fu = float(lt["fu_slope_c_per_cen"]) if latest_mode else 0.0001
    tol_no98 = float(lt["fu_slope_c_per_cen"]) if latest_mode else 1e-6
    tol_ph = float(lt["phase_deg"]) if latest_mode else 0.05
    tol_p = float(lt["perm_p"]) if latest_mode else 1e-5
    tol_doy = float(lt["peak_doy_days"]) if latest_mode else 0.05

    def _fail_gate(msg: str) -> None:
        if latest_mode:
            raise _CleanFailure(f"NOAA build {ver}: {msg}")
        raise RuntimeError(msg)

    if not latest_mode and actual_sha != EXPECTED["compact_data_sha256"]:
        raise RuntimeError(
            f"Canonical compact serialization SHA-256 mismatch: got {actual_sha[:16]}, expected {EXPECTED['compact_data_sha256'][:16]}"
        )
    if not latest_mode:
        if ver != EXPECTED["upstream_version"]:
            raise RuntimeError(f"Upstream version mismatch: {ver!r}")
        if pkg.get("upstream_archive_sha256") != EXPECTED["upstream_archive_sha256"]:
            raise RuntimeError("Upstream dated archive digest mismatch in canonical data")
        if (pkg.get("upstream_member_sha256") or {}) != EXPECTED["upstream_member_sha256"]:
            raise RuntimeError("Upstream member digest map mismatch in canonical data")
    if pkg.get("monthly_station_count") != 12 or len(pkg["ghcnm_qcf"]) != 12 or len(pkg["ghcnm_qcu"]) != 12:
        _fail_gate("expected 12 monthly stations (11 reference peers + target SPE00119891)")

    # Municipal 37 signed diffs
    od_diffs = pkg["opendata_bcn_37_diffs"]
    if len(od_diffs) != EXPECTED["od_diff_count"]:
        _fail_gate(f"municipal_diff_count observed={len(od_diffs)} vs reference={EXPECTED['od_diff_count']}")
    od_max = max(abs(float(r[2])) for r in od_diffs)
    od_sum = round(sum(float(r[2]) for r in od_diffs), 2)
    _chk_near(od_max, EXPECTED["od_diff_max"], 1e-6, "municipal_diff_max", clean_ver=clean_ver)
    _chk_near(od_sum, EXPECTED["od_diff_sum"], 1e-6, "municipal_diff_sum", clean_ver=clean_ver)

    tm = to_dict(pkg["meteocat_tm"])
    qcf = {s: to_dict(v) for s, v in pkg["ghcnm_qcf"].items()}
    qcu = {s: to_dict(v) for s, v in pkg["ghcnm_qcu"].items()}
    p = pkg["panels"]

    # D1 core panels + usable sample sizes + consecutive-winter sensitivity
    r_c4f = panel_res(tm, qcf, p["C4_NW_Med"], 1901, 1960, 1830, 2020, 2)
    r_c4u = panel_res(tm, qcu, p["C4_NW_Med"], 1901, 1960, 1830, 2020, 2)
    r_c7f = panel_res(tm, qcf, p["C7_Maritime"], 1901, 1960, 1830, 2020, 2)
    r_c7u = panel_res(tm, qcu, p["C7_Maritime"], 1901, 1960, 1830, 2020, 2)
    r_e6f = panel_res(tm, qcf, p["E6_LongSpan"], 1901, 1960, 1784, 2020, 2)
    r_e6u = panel_res(tm, qcu, p["E6_LongSpan"], 1901, 1960, 1784, 2020, 2)

    core = {}
    cw_steps = {}
    for name, rm in [("C4_F", r_c4f), ("C4_U", r_c4u), ("C7_F", r_c7f), ("C7_U", r_c7u), ("E6_F", r_e6f), ("E6_U", r_e6u)]:
        ys, ds = d_series(rm, False)
        yr, st, db, cands = best_step(ys, ds)
        core[name] = (ys, ds, yr, st, db, cands)
        if name in EXPECTED["consec_winter_steps"]:
            ys_c, ds_c = d_series(rm, True)
            yr_c, st_c, _, _ = best_step(ys_c, ds_c)
            cw_steps[name] = (yr_c, st_c)
            exp_cw = EXPECTED["consec_winter_steps"][name]
            if yr_c != exp_cw["year"]:
                _fail_gate(f"{name}_consec_winter_cut observed={yr_c} vs reference={exp_cw['year']}")
            _chk_near(st_c, exp_cw["step_c"], tol_st, f"{name}_consec_winter_step", clean_ver=clean_ver)

    ys7f, ds7f = core["C7_F"][0], core["C7_F"][1]
    mask_early = (ys7f >= 1833) & (ys7f <= 1861)
    n7f_early = int(np.sum(mask_early))
    if n7f_early != EXPECTED["c7f_early_n"]:
        _fail_gate(f"C7_F_early_n observed={n7f_early} vs reference={EXPECTED['c7f_early_n']}")
    m7f_early = float(np.mean(ds7f[mask_early]))
    _chk_near(m7f_early, EXPECTED["c7f_early_d"], tol_d, "C7_F_early_D", clean_ver=clean_ver)
    for key, exp_n, exp_y, exp_s in [
        ("C4_F", EXPECTED["c4f_n_usable"], EXPECTED["c4f_step_yr"], EXPECTED["c4f_step_c"]),
        ("C7_F", EXPECTED["c7f_n_usable"], EXPECTED["c7f_step_yr"], EXPECTED["c7f_step_c"]),
        ("C7_U", EXPECTED["c7u_n_usable"], EXPECTED["c7u_step_yr"], EXPECTED["c7u_step_c"]),
        ("E6_F", EXPECTED["e6f_n_usable"], EXPECTED["e6f_step_yr"], EXPECTED["e6f_step_c"]),
    ]:
        if len(core[key][0]) != exp_n:
            _fail_gate(f"{key}_usable_n observed={len(core[key][0])} vs reference={exp_n}")
        if core[key][2] != exp_y:
            _fail_gate(f"{key}_cut_year observed={core[key][2]} vs reference={exp_y}")
        _chk_near(core[key][3], exp_s, tol_st, f"{key}_step_c", clean_ver=clean_ver)

    # Harmonic + 5-yr circular block bootstrap (seed 8156, N=2000) + calendar-day peak
    mat_e = np.array([r_c7f[y] for y in range(1833, 1862)], dtype=np.float64)
    m12_f = nanmean(mat_e)
    m12_u = nanmean(np.array([r_c7u[y] for y in range(1833, 1862)], dtype=np.float64))
    m12_b = nanmean(np.array([r_c7f[y] for y in range(1914, 1980)], dtype=np.float64))
    exp_v = np.exp(-2j * np.pi * np.arange(12) / 12.0)
    h_range = 2.0 * abs(complex(np.sum(m12_f * exp_v) / 6.0))
    rng_h = np.random.default_rng(8156)
    n_e = mat_e.shape[0]
    n_blk = (n_e + 4) // 5
    b_ranges = np.empty(2000, dtype=np.float64)
    for bi in range(2000):
        idx = np.concatenate([(s + np.arange(5)) % n_e for s in rng_h.integers(0, n_e, size=n_blk)])[:n_e]
        b_ranges[bi] = 2.0 * abs(complex(np.sum(nanmean(mat_e[idx]) * exp_v) / 6.0))
    h_lo, h_hi = float(np.percentile(b_ranges, 2.5)), float(np.percentile(b_ranges, 97.5))
    ang_d = 2.0 * np.pi * NONLEAP_CENTERS / 365.0
    coef_d = np.linalg.lstsq(np.column_stack([np.ones(12), np.cos(ang_d), np.sin(ang_d)]), m12_f, rcond=None)[0]
    peak_doy = float((math.atan2(coef_d[2], coef_d[1]) / (2.0 * math.pi) * 365.0) % 365.0)
    _chk_near(h_range, EXPECTED["c7f_harm_range"], tol_d, "C7_F_harm_range", clean_ver=clean_ver)
    _chk_near(h_lo, EXPECTED["c7f_harm_ci_lo"], tol_d, "C7_F_harm_ci_lo", clean_ver=clean_ver)
    _chk_near(h_hi, EXPECTED["c7f_harm_ci_hi"], tol_d, "C7_F_harm_ci_hi", clean_ver=clean_ver)
    _chk_near(peak_doy, EXPECTED["c7f_peak_doy"], tol_doy, "C7_F_peak_doy", clean_ver=clean_ver)

    # Strict finite exact-decimal (or declared-tolerance latest fallback) verification of viewer CSV
    csv_max_diff = verify_viewer_csv_strict(
        HERE / "barcelona_solstice_cosine.csv", m12_f, m12_u, m12_b, latest_mode=latest_mode, build_ver=ver
    )

    # Selected C7_U b=5 circular block permutation (seed 72301, N=2000)
    vals_u = core["C7_U"][1]
    cands_u = np.array(core["C7_U"][5], dtype=np.int64)
    obs_u = core["C7_U"][4]
    n_u = len(vals_u)
    r0_u = float(np.sum((vals_u - np.mean(vals_u)) ** 2))
    rng_p = np.random.default_rng(72301)
    nb_u = (n_u + 4) // 5
    blks_u = [np.arange(b * 5, min((b + 1) * 5, n_u), dtype=np.int64) for b in range(nb_u)]
    exc_u = 0
    for _ in range(2000):
        idx = np.concatenate([blks_u[o] for o in np.argsort(rng_p.random(nb_u))])
        pv = vals_u[(idx + int(rng_p.integers(0, n_u))) % n_u]
        cs = np.concatenate([[0.0], np.cumsum(pv)])
        cs2 = np.concatenate([[0.0], np.cumsum(pv * pv)])
        sl = cs[cands_u]
        sr = cs[n_u] - sl
        r1 = np.maximum((cs2[cands_u] - sl * sl / cands_u) + ((cs2[n_u] - cs2[cands_u]) - sr * sr / (n_u - cands_u)), 1e-18)
        if float(np.max(n_u * np.log(r0_u / r1) - math.log(n_u))) >= obs_u - 1e-10:
            exc_u += 1
    p_c7u_b5 = (exc_u + 1) / 2001.0
    _chk_near(p_c7u_b5, EXPECTED["c7u_b5_p"], tol_p, "C7_U_b5_p", clean_ver=clean_ver)

    # Refitted calendar-mask sign-flip family test (seed 4332, N=2000) + named strongest panel & add-one p
    strongest_name = max(core.keys(), key=lambda k: core[k][4])
    if strongest_name != EXPECTED["fam_strongest_panel"]:
        _fail_gate(f"fam_strongest_panel observed={strongest_name} vs reference={EXPECTED['fam_strongest_panel']}")
    obs_strong = core[strongest_name][4]
    obs_c4 = core["C4_F"][4]
    fam_strong_exc, fam_strong_p = {}, {}
    fam_c4_exc, fam_c4_p = {}, {}
    for bl in (3, 5, 10, 15):
        rng_s = np.random.default_rng(4332)
        mblk = 245 // bl + 3
        offs = np.empty((2000, 1), dtype=np.int64)
        sgns = np.empty((2000, mblk), dtype=np.float64)
        for d in range(2000):
            offs[d, 0] = int(rng_s.integers(0, bl))
            sgns[d] = rng_s.choice(np.array([-1.0, 1.0]), size=mblk)
        fmax = np.full(2000, -1e18, dtype=np.float64)
        for ys_p, vs_p, _, _, _, cands_p in core.values():
            v0 = vs_p - float(np.mean(vs_p))
            n_p = len(ys_p)
            ca = np.array(cands_p, dtype=np.int64)
            z = v0[None, :] * np.take_along_axis(sgns, (ys_p[None, :] - 1780 + offs) // bl, axis=1)
            r = z - np.mean(z, axis=1, keepdims=True)
            s0 = np.maximum(np.sum(r * r, axis=1), 1e-18)
            cs = np.cumsum(r, axis=1)[:, ca - 1]
            s1 = np.maximum(s0 - np.max((cs * cs) * float(n_p) / (ca * (n_p - ca))[None, :], axis=1), 1e-18)
            fmax = np.maximum(fmax, n_p * np.log(s0 / s1) - math.log(n_p))
        bk = f"b{bl}"
        es = int(np.sum(fmax >= obs_strong - 1e-10))
        ec = int(np.sum(fmax >= obs_c4 - 1e-10))
        fam_strong_exc[bk] = es
        fam_strong_p[bk] = (es + 1) / 2001.0
        fam_c4_exc[bk] = ec
        fam_c4_p[bk] = (ec + 1) / 2001.0
        if latest_mode:
            if es > int(lt["fam_strong_exc_max"]):
                _fail_gate(f"fam_strongest_exc_{bk} observed={es} vs max={int(lt['fam_strong_exc_max'])}")
            if abs(ec - EXPECTED["fam_exc_c4f"][bk]) > int(lt["fam_c4_exc"]):
                _fail_gate(f"fam_c4f_exc_{bk} observed={ec} vs reference={EXPECTED['fam_exc_c4f'][bk]} (tol=+/-{int(lt['fam_c4_exc'])})")
        else:
            if es != EXPECTED["fam_exc_strongest"][bk] or ec != EXPECTED["fam_exc_c4f"][bk]:
                raise RuntimeError(f"Refitted family sign-flip mismatch at {bk}: {strongest_name}={es}, C4_F={ec}")
            _chk_near(fam_strong_p[bk], EXPECTED["fam_p_strongest"][bk], 1e-5, f"fam_p_strongest_{bk}")
            _chk_near(fam_c4_p[bk], EXPECTED["fam_p_c4f"][bk], 1e-5, f"fam_p_c4f_{bk}")

    # Paired 1835-2020 and 1862-2020 slope gap
    c7_cl = {s: clim(qcf[s], 1901, 1960) for s in p["C7_Maritime"]}
    c7_comp = {}
    for y in range(1835, 2021):
        rm = [qcf[s][y] - c7_cl[s] for s in p["C7_Maritime"] if y in qcf[s]]
        if len(rm) >= 3:
            med = nanmed(np.array(rm, dtype=np.float64))
            if np.all(np.isfinite(med)):
                c7_comp[y] = med
    yc = sorted(set(tm) & set(c7_comp))
    dc = np.array([(float(np.mean(tm[y][5:8]) - np.mean(tm[y][[0, 1, 11]])) - float(np.mean(c7_comp[y][5:8]) - np.mean(c7_comp[y][[0, 1, 11]]))) for y in yc])
    sl35 = ols_slope(np.array(yc), dc)
    m62 = np.array(yc) >= 1862
    sl62 = ols_slope(np.array(yc)[m62], dc[m62])
    if len(yc) != EXPECTED["paired_n_35"] or int(np.sum(m62)) != EXPECTED["paired_n_62"]:
        _fail_gate(f"paired_slope_n observed=({len(yc)},{int(np.sum(m62))}) vs reference=({EXPECTED['paired_n_35']},{EXPECTED['paired_n_62']})")
    _chk_near(sl35, EXPECTED["paired_slope_35"], tol_paired_sl, "paired_slope_1835_2020", clean_ver=clean_ver)
    _chk_near(sl62, EXPECTED["paired_slope_62"], tol_paired_sl, "paired_slope_1862_2020", clean_ver=clean_ver)

    # D2 M - QCU phase shift, late spread (111/203 + 2007-12), and FULL F-U matched runs from 1886
    u_fab, f_fab = qcu["SPE00119891"], qcf["SPE00119891"]
    if 1982 in u_fab or 1982 in f_fab:
        _fail_gate("SPE00119891_1982_row expected missing in both QCU and QCF")
    def _pk(y0: int, y1: int) -> float:
        m12 = nanmean(np.array([tm[y] - u_fab[y] for y in range(y0, y1 + 1) if y in tm and y in u_fab], dtype=np.float64))
        h = complex(np.sum(m12 * exp_v) / 6.0)
        pk = 1.0 + ((-6.0 * math.atan2(h.imag, h.real) / math.pi) % 12.0)
        return pk + 12.0 if pk < 1.5 else pk
    pdeg = abs(((_pk(1926, 1981) - _pk(1983, 1997)) % 12.0)) * 30.0
    pdeg = 360.0 - pdeg if pdeg > 180.0 else pdeg
    _chk_near(pdeg, EXPECTED["phase_deg"], tol_ph, "phase_flip_deg", clean_ver=clean_ver)

    late_rows = []
    late_abs_vals = []
    late_max_val, late_max_ym = -1.0, ""
    for y in range(1998, 2015):
        if y in tm and y in u_fab:
            drow = tm[y] - u_fab[y]
            late_rows.append(drow)
            for m in range(12):
                if math.isfinite(drow[m]):
                    ad = abs(float(drow[m]))
                    late_abs_vals.append(ad)
                    if ad > late_max_val:
                        late_max_val, late_max_ym = ad, f"{y}-{m+1:02d}"
    late_max_mean = float(np.max(np.abs(nanmean(np.array(late_rows, dtype=np.float64)))))
    n_late_valid = len(late_abs_vals)
    n_late_gt = int(sum(1 for v in late_abs_vals if v > 0.02 + 1e-9))
    _chk_near(late_max_mean, EXPECTED["late_max_mean"], tol_d, "late_max_monthly_mean", clean_ver=clean_ver)
    _chk_near(late_max_val, EXPECTED["late_max_indiv"], 0.02 if latest_mode else 0.005, "late_max_indiv", clean_ver=clean_ver)
    if not latest_mode:
        if n_late_valid != EXPECTED["late_valid_months"] or n_late_gt != EXPECTED["late_gt_0p02"] or late_max_ym != EXPECTED["late_max_indiv_ym"]:
            raise RuntimeError(
                f"Late 1998-2014 count/location mismatch: {n_late_gt}/{n_late_valid} (max {late_max_ym}) "
                f"!= {EXPECTED['late_gt_0p02']}/{EXPECTED['late_valid_months']} (max {EXPECTED['late_max_indiv_ym']})"
            )

    obs_runs = []
    cur_v, cur_s, cur_e, cur_c = None, "", "", 0
    for y in sorted(set(u_fab) & set(f_fab)):
        for m in range(12):
            vu, vf = u_fab[y][m], f_fab[y][m]
            if math.isfinite(vu) and math.isfinite(vf):
                dv = round(float(vf - vu), 2)
                ym = f"{y}-{m+1:02d}"
                if cur_v is None:
                    cur_v, cur_s, cur_e, cur_c = dv, ym, ym, 1
                elif abs(dv - cur_v) < 1e-6:
                    cur_e, cur_c = ym, cur_c + 1
                else:
                    obs_runs.append({"first": cur_s, "last": cur_e, "matched_months": cur_c, "f_minus_u_c": cur_v})
                    cur_v, cur_s, cur_e, cur_c = dv, ym, ym, 1
    if cur_v is not None:
        obs_runs.append({"first": cur_s, "last": cur_e, "matched_months": cur_c, "f_minus_u_c": cur_v})
    pre82 = [float(f_fab[y][m] - u_fab[y][m]) for y in range(1926, 1982) if y in u_fab and y in f_fab for m in range(12) if math.isfinite(u_fab[y][m]) and math.isfinite(f_fab[y][m])]
    post82 = [float(f_fab[y][m] - u_fab[y][m]) for y in range(1983, 1998) if y in u_fab and y in f_fab for m in range(12) if math.isfinite(u_fab[y][m]) and math.isfinite(f_fab[y][m])]
    if not pre82 or not post82:
        _fail_gate("missing matched 1926-1997 QCF-QCU observations")
    net82 = float(np.mean(post82)) - float(np.mean(pre82))
    if not latest_mode:
        if obs_runs != EXPECTED["adj_runs"]:
            raise RuntimeError(f"Full QCF-QCU matched runs mismatch: got {obs_runs!r}, expected {EXPECTED['adj_runs']!r}")

    # D2 aligned U/F on N6_Ebre & N6_Lisbon + individual 4 v1 rules + amended rules + named minimizing peer
    u_cm = {y: np.where(np.isfinite(u_fab[y]) & np.isfinite(f_fab[y]), u_fab[y], np.nan) for y in set(u_fab) & set(f_fab)}
    f_cm = {y: np.where(np.isfinite(u_fab[y]) & np.isfinite(f_fab[y]), f_fab[y], np.nan) for y in set(u_fab) & set(f_fab)}

    def _n6(ids: list[str]):
        rm_f = panel_res(f_cm, qcf, ids, 1998, 2014, 1926, 2014, 4)
        rm_u = panel_res(u_cm, qcf, ids, 1998, 2014, 1926, 2014, 4)
        yf, df = d_series(rm_f, False)
        yu, du = d_series(rm_u, False)
        early_ys = yf[yf <= 1981]
        n_seas = int(len(early_ys))
        e_d = float(np.mean(df[yf <= 1981]))
        e_j = float(np.mean([float(np.mean(rm_f[y][5:8])) for y in early_ys]))
        ann_vals = [float(np.mean(rm_f[y][np.isfinite(rm_f[y])])) for y in range(1926, 1982) if y in rm_f and int(np.sum(np.isfinite(rm_f[y]))) >= 10]
        n_ann = len(ann_vals)
        e_ann = float(np.mean(ann_vals))
        e_ann_51 = float(np.mean([float(np.mean(rm_f[y][np.isfinite(rm_f[y])])) for y in early_ys]))
        _, p_el, _, _ = welch_test(df[yf <= 1981], df[yf >= 1998])
        sl_f = ols_slope(yf, df)
        sl_diff = sl_f - ols_slope(yu, du)
        sl_no98 = ols_slope(yf[yf != 1998], df[yf != 1998]) - ols_slope(yu[yu != 1998], du[yu != 1998])
        lopo_map = {drop: float(np.mean(d_series(panel_res(f_cm, qcf, [s for s in ids if s != drop], 1998, 2014, 1926, 1981, 4), False)[1])) for drop in ids}
        min_sid = min(lopo_map.keys(), key=lambda s: lopo_map[s])
        v1_checks = {
            "d_gt_0p65": bool(e_d > 0.65),
            "jja_gt_0p40": bool(e_j > 0.40),
            "welch_p_lt_0p001": bool(p_el < 0.001),
            "abs_slope_gt_1p0": bool(abs(sl_f) > 1.0),
        }
        v1_failed = [k for k, ok in v1_checks.items() if not ok]
        return {
            "n_seas": n_seas, "n_ann": n_ann, "n_aligned": int(len(yf)), "n_no1998": int(np.sum(yf != 1998)),
            "e_d": e_d, "e_j": e_j, "e_ann": e_ann, "e_ann_51": e_ann_51,
            "p_el": p_el, "sl_f": sl_f, "sl_diff": sl_diff, "sl_no98": sl_no98,
            "min_sid": min_sid, "min_name": PEER_NAMES.get(min_sid, min_sid), "min_val": lopo_map[min_sid],
            "v1_checks": v1_checks, "v1_failed": v1_failed,
        }

    eb = _n6(p["N6_Ebre"])
    lb = _n6(p["N6_Lisbon"])
    for tag, obj in (("Ebre", eb), ("Lisbon", lb)):
        if obj["n_seas"] != EXPECTED["n6_n_seas"] or obj["n_ann"] != EXPECTED["n6_n_ann"] or obj["n_aligned"] != EXPECTED["n6_n_aligned"] or obj["n_no1998"] != EXPECTED["n6_n_no1998"]:
            _fail_gate(f"{tag}_sample_sizes observed={obj['n_seas']}/{obj['n_ann']}/{obj['n_aligned']}/{obj['n_no1998']} vs reference={EXPECTED['n6_n_seas']}/{EXPECTED['n6_n_ann']}/{EXPECTED['n6_n_aligned']}/{EXPECTED['n6_n_no1998']}")
    _chk_near(eb["e_d"], EXPECTED["eb_early_d"], tol_d, "N6_Ebre_early_D", clean_ver=clean_ver)
    _chk_near(lb["e_d"], EXPECTED["lb_early_d"], tol_d, "N6_Lisbon_early_D", clean_ver=clean_ver)
    if not latest_mode:
        _chk_near(eb["e_ann"], EXPECTED["eb_early_ann"], tol_d, "N6_Ebre_early_ann")
        _chk_near(lb["e_ann"], EXPECTED["lb_early_ann"], tol_d, "N6_Lisbon_early_ann")
        _chk_near(eb["e_ann_51"], EXPECTED["eb_early_ann_same51"], tol_d, "N6_Ebre_early_ann_same51")
        _chk_near(lb["e_ann_51"], EXPECTED["lb_early_ann_same51"], tol_d, "N6_Lisbon_early_ann_same51")
        _chk_near(eb["e_j"], EXPECTED["eb_early_jja"], tol_d, "N6_Ebre_early_JJA")
        _chk_near(lb["e_j"], EXPECTED["lb_early_jja"], tol_d, "N6_Lisbon_early_JJA")
        if eb["v1_failed"] != EXPECTED["eb_v1_failed"] or lb["v1_failed"] != EXPECTED["lb_v1_failed"]:
            raise RuntimeError(f"Individual v1 rule mismatch: Ebre={eb['v1_failed']}, Lisbon={lb['v1_failed']}")
    _chk_near(eb["sl_diff"], EXPECTED["fu_slope_diff"], tol_sl_fu, "aligned_F_minus_U_slope_diff", clean_ver=clean_ver)
    _chk_near(eb["sl_no98"], 0.0, tol_no98, "aligned_F_minus_U_no1998_Ebre", clean_ver=clean_ver)
    _chk_near(lb["sl_no98"], 0.0, tol_no98, "aligned_F_minus_U_no1998_Lisbon", clean_ver=clean_ver)
    _chk_near(eb["min_val"], EXPECTED["eb_lopo_min"], tol_lopo, "N6_Ebre_lopo_min", clean_ver=clean_ver)
    _chk_near(lb["min_val"], EXPECTED["lb_lopo_min"], tol_lopo, "N6_Lisbon_lopo_min", clean_ver=clean_ver)
    if eb["min_sid"] != EXPECTED["eb_lopo_min_sid"] or eb["min_name"] != EXPECTED["eb_lopo_min_name"]:
        _fail_gate(f"N6_Ebre_minimizing_peer observed={eb['min_name']} ({eb['min_sid']}) vs reference={EXPECTED['eb_lopo_min_name']} ({EXPECTED['eb_lopo_min_sid']})")
    if lb["min_sid"] != EXPECTED["lb_lopo_min_sid"] or lb["min_name"] != EXPECTED["lb_lopo_min_name"]:
        _fail_gate(f"N6_Lisbon_minimizing_peer observed={lb['min_name']} ({lb['min_sid']}) vs reference={EXPECTED['lb_lopo_min_name']} ({EXPECTED['lb_lopo_min_sid']})")
    v2_pass = bool(
        eb["e_d"] > 0.65 and eb["p_el"] < 0.001
        and lb["e_d"] > 0.50 and lb["p_el"] < 0.005
        and abs(eb["sl_no98"]) <= tol_no98 and abs(lb["sl_no98"]) <= tol_no98
    )
    if not v2_pass:
        _fail_gate(
            f"revised_v2_rules failed: Ebre_D={eb['e_d']:+.4f} (p={eb['p_el']:.6f}), "
            f"Lisbon_D={lb['e_d']:+.4f} (p={lb['p_el']:.6f}), "
            f"no1998_diff=({eb['sl_no98']:+.6f}, {lb['sl_no98']:+.6f})"
        )

    # Daily TMAX 3 Fabra pairs + block-5 perm x6 + 3-control ensemble W82 & Welch CI
    dtx = {k: to_dict(v, scale=0.001) for k, v in pkg["ghcnd_monthly_tmax_millideg_1961_2014"].items()}
    pair_w82, pair_perm_x6 = [], []
    for peer in ("Perpignan", "Airport", "Ebre"):
        ws37 = np.array([float(np.mean((dtx["Fabra"][y] - dtx[peer][y])[[0, 1, 11]])) for y in range(1961, 1998)], dtype=np.float64)
        wdiff, _, _, _ = welch_test(ws37[22:], ws37[:21])
        pair_w82.append(wdiff)
        rng_d = np.random.default_rng(91823)
        blks_d = [np.arange(i * 5, min((i + 1) * 5, 37)) for i in range(8)]
        exc_d = 0
        obs_d = abs(wdiff)
        for _ in range(2000):
            idx = np.concatenate([blks_d[o] for o in np.argsort(rng_d.random(8))])
            pv = ws37[(idx + int(rng_d.integers(0, 37))) % 37]
            if abs(float(np.mean(pv[22:]) - np.mean(pv[:21]))) >= obs_d - 1e-10:
                exc_d += 1
        pair_perm_x6.append(min(1.0, ((exc_d + 1) / 2001.0) * 6.0))
    for peer, w_act, p_act in zip(("Perpignan", "Airport", "Ebre"), pair_w82, pair_perm_x6):
        _chk_near(w_act, EXPECTED["fab_pairs_w82"][peer], 0.001, f"fabra_pair_{peer}_w82", clean_ver=clean_ver)
        _chk_near(p_act, EXPECTED["fab_pairs_perm_b5_x6"][peer], 0.002, f"fabra_pair_{peer}_perm_b5_x6", clean_ver=clean_ver)

    w_pre, w_mid = [], []
    for y in range(1961, 1998):
        if y == 1982:
            continue
        c_mu = np.mean([dtx[c][y] for c in ("Perpignan", "Airport", "Ebre")], axis=0)
        v = float(np.mean((dtx["Fabra"][y] - c_mu)[[0, 1, 11]]))
        (w_pre if y <= 1981 else w_mid).append(v)
    ens_w82, _, ens_lo, ens_hi = welch_test(np.array(w_mid), np.array(w_pre))
    _chk_near(ens_w82, EXPECTED["ens_w82"], 0.001, "ensemble_w82", clean_ver=clean_ver)
    _chk_near(ens_lo, EXPECTED["ens_w82_lo"], 0.002, "ensemble_w82_ci_lo", clean_ver=clean_ver)
    _chk_near(ens_hi, EXPECTED["ens_w82_hi"], 0.002, "ensemble_w82_ci_hi", clean_ver=clean_ver)

    plat = next((r for r in obs_runs if r["first"] <= "1926-01" and r["last"] >= "1998-01"), obs_runs[-1])
    mode_tag = "latest-fallback (declared tolerances)" if latest_mode else "pinned-exact"
    print(f"OK PastDex public reproduction verified (source={source_label}, mode={mode_tag}, version={ver}, canonical_sha={actual_sha[:16]}):")
    print(f"  Municipal diffs: {len(od_diffs)} signed months (max {od_max:.2f} C, sum {od_sum:+.2f} C)")
    print(f"  D1 fixed 1833-1861 C7_F (n={n7f_early}): mean D = {m7f_early:+.3f} C; eq-bin harmonic = {h_range:.3f} C 95% CI [{h_lo:.3f}, {h_hi:.3f}]; peak day = {peak_doy:.2f}")
    print(f"  D1 searched steps: C4_F {core['C4_F'][3]:+.3f} ({core['C4_F'][2]}, n={len(core['C4_F'][0])}), C7_F {core['C7_F'][3]:+.3f} ({core['C7_F'][2]}, n={len(core['C7_F'][0])}), C7_U {core['C7_U'][3]:+.3f} ({core['C7_U'][2]}, n={len(core['C7_U'][0])}; b5 p={p_c7u_b5:.4f}), E6_F {core['E6_F'][3]:+.3f} ({core['E6_F'][2]}, n={len(core['E6_F'][0])})")
    print(f"  D1 consecutive-winter steps: C4_F {cw_steps['C4_F'][1]:+.3f} ({cw_steps['C4_F'][0]}), C7_F {cw_steps['C7_F'][1]:+.3f} ({cw_steps['C7_F'][0]}), C7_U {cw_steps['C7_U'][1]:+.3f} ({cw_steps['C7_U'][0]}), E6_F {cw_steps['E6_F'][1]:+.3f} ({cw_steps['E6_F'][0]})")
    print(f"  D1 refitted sign-flip family (b=3,5,10,15): strongest={strongest_name} exc={[fam_strong_exc[f'b{b}'] for b in (3,5,10,15)]} add-one p={fam_strong_p['b3']:.4f} to {fam_strong_p['b15']:.4f}; C4_F exc={[fam_c4_exc[f'b{b}'] for b in (3,5,10,15)]} add-one p={fam_c4_p['b3']:.4f} to {fam_c4_p['b15']:.4f}")
    print(f"  D1 paired slope: 1835-2020 (n={len(yc)}) = {sl35:+.3f} C/cen; post-1862 (n={int(np.sum(m62))}) = {sl62:+.3f} C/cen")
    print(f"  D2 phase shift = {pdeg:.2f} deg; 1998-2014 max mean {late_max_mean:.3f} C, {n_late_gt}/{n_late_valid} > 0.02 C (max {late_max_val:.2f} C in {late_max_ym})")
    print(f"  D2 full QCF-QCU runs (build={ver}, {len(obs_runs)} runs): main plateau {plat['first']} to {plat['last']} ({plat['matched_months']} matched months at {plat['f_minus_u_c']:+.2f} C); 1982 step = {net82:+.3f} C")
    print(f"  D2 1926-1981 aligned QCF (build={ver}, seas n={eb['n_seas']}, ann n={eb['n_ann']}): Ebre D={eb['e_d']:+.3f} J={eb['e_j']:+.3f} p={eb['p_el']:.6f} slope={eb['sl_f']:+.2f} ann={eb['e_ann']:+.3f} (same51={eb['e_ann_51']:+.3f}) LOPO min={eb['min_val']:+.3f} omitting {eb['min_name']} ({eb['min_sid']})")
    print(f"  D2 1926-1981 aligned QCF (build={ver}, seas n={lb['n_seas']}, ann n={lb['n_ann']}): Lisbon D={lb['e_d']:+.3f} J={lb['e_j']:+.3f} p={lb['p_el']:.6f} slope={lb['sl_f']:+.2f} ann={lb['e_ann']:+.3f} (same51={lb['e_ann_51']:+.3f}) LOPO min={lb['min_val']:+.3f} omitting {lb['min_name']} ({lb['min_sid']})")
    print(f"  D2 v1 rules failed (build={ver}): Ebre={eb['v1_failed']}, Lisbon={lb['v1_failed']}; revised v2+ rules PASS={v2_pass}; aligned F-U slope diff (n={eb['n_aligned']})={eb['sl_diff']:+.5f} (no1998 n={eb['n_no1998']}: Ebre={eb['sl_no98']:+.6f}, Lisbon={lb['sl_no98']:+.6f})")
    print(f"  D2 daily TMAX Fabra W82 (n=21/15): Perp={pair_w82[0]:+.3f} (p_x6={pair_perm_x6[0]:.4f}), Airp={pair_w82[1]:+.3f} (p_x6={pair_perm_x6[1]:.4f}), Ebre={pair_w82[2]:+.3f} (p_x6={pair_perm_x6[2]:.4f}); ensemble={ens_w82:+.3f} [{ens_lo:.3f}, {ens_hi:.3f}] C")
    if latest_mode:
        print(f"  Build-dependent values (build={ver}, printed/not gated in fallback): Ebre ann={eb['e_ann']:+.3f} J={eb['e_j']:+.3f}, Lisbon ann={lb['e_ann']:+.3f} J={lb['e_j']:+.3f}, 1982_step={net82:+.3f} C, v1_failed=(Ebre={eb['v1_failed']}, Lisbon={lb['v1_failed']})")
        print(f"  Viewer CSV concordance: 12/12 month keys & 36/36 finite points match within declared +/- {lt['viewer_csv_c']:.2f} C tolerance (max |diff|={csv_max_diff:.4f} C).")
    else:
        print("  Viewer CSV concordance: 12/12 month keys & 36/36 finite exact-decimal points match.")
    return 0


def main(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(
        description="End-to-end authorized public builder and verifier for PastDex barcelona-1780-seasonal-homogenization-001.",
        allow_abbrev=False,
    )
    ap.add_argument("--fetch-providers", action="store_true", help="Download dated NOAA daily archive (auto-falling back to live latest on HTTP 404) + companion files, verify digests, and reproduce all results.")
    ap.add_argument("--provider-dir", type=pathlib.Path, default=None, help="Directory holding (or caching) the official upstream provider files.")
    ap.add_argument("--bundle-data-dir", type=pathlib.Path, default=None, help="Offline replay directly from internal bundle_p2_v8/data/ directory.")
    ap.add_argument("--compact-json", type=pathlib.Path, default=None, help="Offline replay from a locally materialized canonical compact JSON.")
    ap.add_argument("--write-compact", type=pathlib.Path, default=None, help="Optional output path to save the locally built canonical compact JSON.")
    ap.add_argument("--allow-latest-vintage", action="store_true", help="Force live NOAA GHCNm v4 latest comparison under explicitly declared tolerances.")

    if raw_argv in (["-h"], ["--help"]):
        ap.parse_args(raw_argv)
        return 0
    _prevalidate_argv(raw_argv, ap)
    args = ap.parse_args(raw_argv)

    modes_chosen = sum([
        bool(args.fetch_providers or (args.provider_dir is not None and not args.fetch_providers)),
        args.bundle_data_dir is not None,
        args.compact_json is not None,
    ])
    if modes_chosen != 1:
        ap.error("Specify exactly one source mode: --fetch-providers [--provider-dir DIR], --provider-dir DIR, --bundle-data-dir DIR, or --compact-json PATH.")

    try:
        if args.compact_json is not None:
            raw_bytes = args.compact_json.read_bytes()
            pkg = json.loads(raw_bytes.decode("utf-8"), object_pairs_hook=_no_dup, parse_constant=_no_nf)
            return verify_package(pkg, raw_bytes, "compact-json", args.allow_latest_vintage)

        if args.bundle_data_dir is not None:
            pkg, raw_bytes = _load_from_bundle_data_dir(args.bundle_data_dir.resolve(), args.allow_latest_vintage)
            if args.write_compact is not None:
                args.write_compact.parent.mkdir(parents=True, exist_ok=True)
                args.write_compact.write_bytes(raw_bytes)
            return verify_package(pkg, raw_bytes, "bundle-data-dir", args.allow_latest_vintage)

        pdir = (args.provider_dir if args.provider_dir is not None else (pathlib.Path(tempfile.gettempdir()) / "bcn1780_pastdex_providers_v8")).resolve()
        pkg, raw_bytes, used_latest = _load_from_providers(pdir, fetch=bool(args.fetch_providers), allow_latest=args.allow_latest_vintage)
        if args.write_compact is not None:
            args.write_compact.parent.mkdir(parents=True, exist_ok=True)
            args.write_compact.write_bytes(raw_bytes)
        src_lbl = ("fetch-providers-latest-fallback" if used_latest else "fetch-providers") if args.fetch_providers else ("provider-dir-latest-fallback" if used_latest else "provider-dir")
        return verify_package(pkg, raw_bytes, src_lbl, used_latest)
    except (_DownloadError, _CleanFailure, TimeoutError, tarfile.TarError, EOFError, zlib.error) as exc:
        sys.stderr.write(f"ERROR: {exc}\n")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
