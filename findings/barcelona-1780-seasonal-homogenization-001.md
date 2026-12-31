---
id: barcelona-1780-seasonal-homogenization-001
name: "Barcelona Instrumental Temperature Series (1780-2025) and NOAA GHCNm v4 SPE00119891"
batch_count: null
short_description: "Candidate archive comparison: seasonal residuals in 1833-1861 Meteocat and 1926-1981 NOAA GHCNm v4 Barcelona records."
claim: "In this candidate archive comparison (Meteocat Jan 2026; NOAA GHCNm v4.0.1.20261228), Barcelona's summer-minus-winter anomaly averaged -1.47 C against a seven-station adjusted reference in 1833-1861 (n=29). In 1926-1981 (n=51), NOAA's adjusted Barcelona summer-minus-winter anomaly exceeded the Lisbon-panel value by 0.61 C and the Ebre-panel value by 0.89 C."
claim_type: candidate archive comparison
kind: archive-comparison
topic: ideas
subjects:
  - Weather diaries
  - Meteorology
  - Climatology
  - Meteorological thermometers
  - Archival registers
categories:
  - documents
  - field-observation
status: candidate
vouched_by: null
location: none
region: null
provenance: documented
provenance_note: "Public instrumental meteorological archives distributed by Servei Meteorologic de Catalunya (Meteocat, dated Jan 2026 URL), Ajuntament de Barcelona (Open Data BCN, CC BY 4.0, annual in-place CSV), Reial Academia de Ciencies i Arts de Barcelona (Observatori Fabra, since 1913), and NOAA NCEI (dated GHCNm v4.0.1.20261228 daily archive DOI 10.7289/V5XW4GTH, not retained long-term per C00950 with live latest fallback, and GHCN-Daily DOI 10.7289/V5D21VHZ), compiling Barcelona records begun in January 1780 by Francesc Salva i Campillo and successors across multiple documented city and observatory sites."
human_remains: false
exposes_living_people: false
discoverer: "David Jimenez Alba (@noemascope)"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: null
  figure_caption: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2026-12-31"]
identifiers:
  - "Meteocat Barcelona_TM_m_1780_2025"
  - "NOAA GHCNm SPE00119891"
  - "NOAA GHCNm SPXLT690152"
  - "NOAA GHCND SPE00155259"
summary_rows:
  - label: "Fixed 1833-1861 mean D (C7_F, n=29)"
    value: "-1.47 C (harmonic 1.60 C)"
    dim: "harmonic 95% CI [1.34, 1.86] C; searched steps +1.31 to +1.66 C (n=185 to 188)"
  - label: "Fixed 1926-1981 NOAA QCF D (n=51)"
    value: "+0.89 C (Ebre) / +0.61 C (Lisbon)"
    dim: "annual (n=55) +0.05/+0.04 C (same 51 yrs +0.04/+0.02 C); QCF-QCU +0.41 C (965 mos)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/barcelona-1780-seasonal-homogenization-001/barcelona_solstice_cosine.csv", "x": "month_num", "y": ["bcn_bias_1833_1861_c", "bcn_raw_qcu_1833_1861_c", "bcn_bias_1914_1979_c"]}
    mode: "scatter"
    x_label: "Calendar Month (1=Jan, 12=Dec)"
    y_label: "Barcelona Monthly Residual vs C7_Maritime (C)"
    series:
      - label: "Barcelona 1833-1861 vs C7_Maritime QCF (C)"
        style: points
        points:
          [[1, 0.79], [2, 0.43], [3, 0.02], [4, 0.07], [5, -0.59], [6, -0.99], [7, -0.92], [8, -0.77],
           [9, -0.39], [10, 0.08], [11, 0.42], [12, 0.51]]
      - label: "Barcelona 1833-1861 vs C7_Maritime RAW QCU (C)"
        style: points
        points:
          [[1, 0.62], [2, 0.28], [3, -0.11], [4, -0.07], [5, -0.75], [6, -1.17], [7, -1.05], [8, -0.93],
           [9, -0.51], [10, -0.05], [11, 0.25], [12, 0.45]]
      - label: "Barcelona 1914-1979 Fabra Baseline vs C7_Maritime (C)"
        style: points
        points:
          [[1, -0.07], [2, -0.06], [3, -0.08], [4, 0.01], [5, 0.02], [6, 0.07], [7, -0.01], [8, -0.15],
           [9, -0.03], [10, -0.07], [11, -0.08], [12, -0.08]]
reproduce:
  command: "python3 findings/code/barcelona-1780-seasonal-homogenization-001/reproduce_pastdex_finding.py --fetch-providers"
  files:
    - path: findings/code/barcelona-1780-seasonal-homogenization-001/barcelona_solstice_cosine.csv
      label: "Monthly residual profile plotted in viewer (1833-1861 vs 1914-1979; CC BY 4.0 derived multi-decade averages)"
    - path: findings/code/barcelona-1780-seasonal-homogenization-001/reproduce_pastdex_finding.py
      label: "End-to-end provider retrieval, digest check, daily processing, and verification script (MIT; zero third-party station tables redistributed)"
  repo: null
  data_inputs:
    - "Meteocat Barcelona_TM_m_1780_2025.txt (dated Jan 2026 URL; SMC Legal Notice): https://static-m.meteo.cat/wordpressweb/wp-content/uploads/2026/01/13162130/Barcelona_TM_m_1780_2025.txt"
    - "Open Data Barcelona municipal CSV (CC BY 4.0; updated annually in place, gated on canonical 1780-2025 rows): https://opendata-ajuntament.barcelona.cat/data/dataset/73f09843-ab4e-4f13-81fb-b801ca371909/resource/0e3b6840-7dff-4731-a556-44fac28a7873/download"
    - "NOAA GHCNm v4.0.1.20261228 dated daily archive (DOI 10.7289/V5XW4GTH; not retained long-term per C00950; ~90-day retention per 30-31 Dec 2026 listings & Zenodo 10.5281/zenodo.22262408, expected removal ~late March 2027; auto-fallback on HTTP 404 to live ghcnm.tavg.latest): https://www.ncei.noaa.gov/data/global-historical-climatology-network-monthly/v4/temperature/archive/ghcn-m_v4.00.00_temp_s17600102_e20261228_c20261228.tar.gz"
    - "NOAA GHCN-Daily (DOI 10.7289/V5D21VHZ; 4 by-station files SPE00155259, SP000009981, SP000008181, FR000007747, gated on canonical 1961-2014 TMAX digests): https://www.ncei.noaa.gov/pub/data/ghcn/daily/by_station/"
credit:
  observed_by: "Francesc Salva i Campillo, successors across Barcelona sites, Observatori Fabra (RACAB), and European reference stations"
  measured_by: "Servei Meteorologic de Catalunya (Prohom et al. 2012), NOAA NCEI (GHCNm v4 / GHCN-Daily), and ECA&D (Klein Tank et al. 2002)"
  found_by: "David Jimenez Alba (@noemascope)"
data:
  source: "Meteocat (dated Jan 2026 URL), Open Data Barcelona (annual in-place CSV), NOAA NCEI GHCNm v4.0.1.20261228 (dated daily archive with live latest fallback) & GHCN-Daily"
  release: "2026-01 / v4.0.1.20261228"
  license: "Native PastDex licensing: MIT (script) and CC BY 4.0 (12-row derived multi-decade residual viewer CSV); ZERO third-party SMC, NOAA, or ECA&D station tables are redistributed"
  usage_rules: "Users retrieve upstream files directly via --fetch-providers from NOAA NCEI, SMC, and Open Data BCN (subject to SMC Legal Notice, NOAA NCEI DOIs, and ECA&D noncommercial research/education terms). NOAA record C00950 states daily GHCNm updates will not be retained long-term (30-31 Dec 2026 listings and Zenodo 10.5281/zenodo.22262408 indicate ~90-day retention, expected removal ~late March 2027); on HTTP 404, the script falls back automatically to live ghcnm.tavg.latest under declared tolerances (+/-0.05 C viewer/D/steps/harmonic, +/-0.06 C LOPO min, +/-0.10 C/cen paired slopes; annual residuals, J, 1982 step, and v1 rules printed with build date). Open Data BCN (1780-2025) and GHCN-Daily (1961-2014 TMAX) are gated on canonical row digests so yearly/daily appends do not break reproducibility."
known_check:
  date: "2026-12-31"
  sources:
    - "PastDex dexes-org/pastdex commit 816ecc0be69b06b6916832287321433ea9bccca0 (rechecked 2026-12-31T17:40:23Z; 97 findings, 91 merged PRs): 0 collisions"
    - "Crossref, arXiv, Zenodo, Dialnet, IEC, URV/TDX, RACAB, Meteocat, NOAA NCEI: 0 prior tabulations of these residuals; prior 1982 Fabra intervention (Prohom et al. 2012, 2014; Turco et al. 2014) and PHA constant-step limit (Menne & Williams 2009) cited"
    - "Unresolved routes (not counted as zero): OpenAlex (HTTP 429), RACO direct search (HTTP 403), Prohom Duran et al. (2009) ACAM XV pp. 41-50, unpublished institutional logs"
  result: "Bounded clear within dated public sources searched through 2026-12-31 (rechecked 2026-12-31T17:40:23Z); historical interventions credited to prior literature"
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In this candidate archive comparison (analyzed across eight iterative audit rounds through `2026-12-31` on `1780-2025` records), two flagship public versions of Barcelona's temperature series show opposite summer-minus-winter residuals across distinct epochs, targets, and reference panels. During `1833-1861` (`n=29` years), the official Catalan reconstruction (Meteocat, January 2026) averaged `-1.47 C` in summer-minus-winter anomaly against a seven-station adjusted reference. In `1926-1981` (`n=51` seasonal years), NOAA's adjusted Barcelona summer-minus-winter anomaly (`GHCNm v4.0.1.20261228`, `SPE00119891`) exceeded the Lisbon-panel value by `0.61 C` and the Ebre-panel value by `0.89 C`, while annual residuals (`n=55` years with at least 10 valid months) were `+0.04 C` and `+0.05 C` (`+0.02` and `+0.04 C` on the identical `n=51` seasonal years).

## Introduction

Barcelona's temperature record compiles observations begun in January 1780 by Francesc Salva i Campillo and successors across Petritxol, Llibreteria, Carme, Universitat, and Observatori Fabra (Prohom Duran et al. 2012, *AEC A8*:207-217). Prior studies documented Fabra's `1982` method and shelter transition (Prohom et al. 2012, 2014; Turco et al. 2014) and the seasonal limitation of constant adjustments in NOAA's pairwise homogenization (Menne & Williams 2009). Within dated public sources searched through `2026-12-31` (OpenAlex, direct RACO, ACAM 2009 full text, and unpublished institutional logs remain open), neither residual appears tabulated.

## Methods

For each calendar month we subtracted each series' own available monthly normal (`1901-1960` for `1833-2020` Meteocat comparisons; `1998-2014` for `1926-2014` NOAA Fabra comparisons) and took target minus median reference anomaly. Seasonal contrast `D` equals June-August minus **same-year January, February, and December** with equal weights (checked against consecutive preceding-December winters); primary raw `C7_U` retains NOAA quality-flagged monthly values while companion `C7_U_blankQC` excludes them. Opposite signs across separate epochs and panels do not locate a reversal. Zero third-party station tables are redistributed: `--fetch-providers` downloads NOAA's dated `v4.0.1.20261228` archive (not retained long-term per `C00950`; ~90-day retention per 30-31 Dec 2026 listings and Zenodo `10.5281/zenodo.22262408`, expected removal ~late March 2027), the dated Jan 2026 SMC file, the annually updated Open Data Barcelona CSV (gated on canonical `1780-2025` rows), and `4` GHCN-Daily `TMAX` files (gated on canonical `1961-2014` digests). On HTTP 404 expiry, it falls back automatically to live `ghcnm.tavg.latest` under declared tolerances (`+/-0.05 C` viewer/D/steps/harmonic, `+/-0.06 C` LOPO, `+/-0.10 C/cen` paired slopes; annual residuals, `J`, `1982` step, and `v1` rules printed with build date).

## Results

In `1833-1861` (`n=29`), Meteocat minus `C7_F` averaged `-1.47 C` with an equal-bin first-harmonic range of `1.60 C` (5-yr block bootstrap 95% CI `[1.34, 1.86] C` for the harmonic range; calendar-day peak near `Jan 6`). Single-break scans through `2020` estimate steps of `+1.31 C` (`1862`, `C4_F`, `n=185`), `+1.63 C` (`1858`, `C7_F`, `n=188`), and `+1.66 C` on raw `C7_U` (`n=188`; 5-yr circular block-perm `p = 0.0005`, conditional on that scan; consecutive-winter steps preserve all cuts and directions). In refitted 6-panel calendar sign-flip tests (`N=2000`), exceedances at blocks `3, 5, 10, 15` yr are 0 (add-one p = 0.0005) vs `E6_F` and `7, 46, 272, 485` (add-one `p = 0.004` to `0.243`) vs `C4_F`. The paired `1835-2020` `Meteocat - C7_F` slope gap (`n=180`) is `+0.75 C/century` (post-1862 `n=159`: `+0.37`).

For Fabra (`1926-2014`), `Meteocat - QCU` shifts phase by `156.3` degrees across the missing `1982` row (`1998-2014` max monthly mean `0.02 C`, `111/203` months `> 0.02 C`, max `0.22 C` in `2007-12`). In this archived build, `QCF - QCU` stays flat at `+0.41 C` across `1910-12` to `1998-01` (`965` matched months; the same plateau appears in several October and December 2026 NOAA builds while other builds switch to different adjustment solutions), so aligned `1926-2014` `F minus U` slopes (`n=81`) differ by `-0.0074 C/century` (`0.0000` on `n=80` without `1998`), leaving `1926-1981` `D` (`n=51`) at `+0.89 C` (`Ebre`) and `+0.61 C` (`Lisbon`). V1 tested `Ebre` (`D > 0.65`, `J > 0.40`, `p < 0.001`, `|slope| > 1 C/century`). Applied retrospectively to `Lisbon`, D = +0.612 and J = +0.384 C missed D > 0.65 C and J > 0.40 C while meeting p < 0.001 and |slope| > 1 C/century (observed p = 0.00086, slope -1.12 C/century); v2 dropped `J` and slope cutoffs, kept Ebre `D > 0.65` and `p < 0.001`, adopted exploratory Lisbon `D > 0.50` and `p < 0.005`, and required aligned no-1998 slope agreement in both panels (providing no independent confirmation). Omitting Marseille reduces `D` to `+0.70 C` (`Ebre`) and `+0.36 C` (`Lisbon`). Across 18 sampled October-December 2026 NOAA builds, seasonal `D` stayed at `-1.47` to `-1.44 C` (`C7_F`), `+0.85` to `+0.91 C` (`Ebre`), and `+0.60` to `+0.64 C` (`Lisbon`) with all `v2` rules holding, whereas annual residuals (`-0.50` to `+0.15 C` Ebre, `-0.48` to `+0.06 C` Lisbon), summer `J`, the `1982` step, and `v1` outcomes varied with build date. Winter `1983-1997` vs `1961-1981` daily `TMAX` (`n=21/15` pre/post) rises across all three Fabra pairs (`+0.66` / `+0.57` / `+0.60 C`; 5-yr block-perm `x6` `p = 0.021` for Perpignan and `0.006` for Airport vs `0.120` for Ebre; ensemble `+0.61 C`, Welch 95% CI `[0.43, 0.79]`).

## Discussion

These conditional comparisons do not prove which archive adjustments caused either residual or establish a calibrated true-trend reversal. Fabra's NOAA daily file lacks `TMIN`, `TMAX` also shifts in September-October, single-panel block tests assume exchangeability, and four literature routes remain open. Inspecting SMC pre-HOMER vectors, 1848-1869 parallel Barcelona registers, NOAA internal PHA logs, and RACAB's 1981-1983 and 1997-1998 subdaily logs is needed to separate processing from instrumental causes.
