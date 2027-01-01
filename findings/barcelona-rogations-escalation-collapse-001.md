---
id: barcelona-rogations-escalation-collapse-001
name: "Barcelona Pro Pluvia Rogation Ceremonies (1521-1825) and Catalan Coast Drought Archive"
batch_count: null
short_description: "In Zenodo 4695362, Barcelona drought ceremonies above Level 1 fall from 83.6% to 28.0% in 1758-1813."
claim: "In Zenodo 4695362 (1521-1825, 165 active Barcelona drought years), 7 of 25 drought-ceremony years in 1758-1813 are coded above Level 1 (28.0%), against 117 of 140 (83.6%) in the rest of 1521-1825 (OR = 13.08, Fisher p = 6.30e-08; unsupervised two-break scan-adjusted p = 0.0005 at blocks 1 and 3, 0.0035 at block 5; rebound to 6/7 = 85.7% in 1814-1825). The data's authors previously reported a homogeneity break at 1756 in a related rogation-based rainfall index (Barriendos, Pena and Martin-Vide 1998). In the same workbook, Barcelona's truly public Levels 3-5 fell after 1714 (p = 0.59 across 1758), Barcelona's 1786-1825 rain gauge was wetter in 1786-1813 than 1814-1825 (574 vs 436 mm/yr, Welch p = 0.021), and changes in climate, liturgical practice, and archival recording are not separated by the tabulated counts alone."
claim_type: candidate archive analysis
kind: event
topic: ideas
subjects:
  - Catalan (culture or style)
  - Archival registers
  - Public records
  - Climatology
  - Datasets
categories:
  - documents
  - text-analysis
status: candidate
vouched_by: null
location: none
region: null
provenance: documented
provenance_note: "Public digitized historical archives distributed via Zenodo DOI 10.5281/zenodo.4695362 (Mariano Barriendos, CC BY 4.0, companion dataset to Gorostiza, Marti-Escayol and Barriendos 2021, compiled from AHCB and ACCB municipal and cathedral acts across Catalonia and Spain), NOAA NCEI Study 19419 / DOI 10.25921/rjm6-mq74 (Cook et al. 2015 Old World Drought Atlas, US Government public domain), and Open Data Barcelona (Ajuntament de Barcelona, CC BY 4.0)."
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
observed_dates: ["2026-12-31", "2027-01-01"]
identifiers:
  - "Zenodo 10.5281/zenodo.4695362"
  - "NOAA NCEI Study 19419 (DOI 10.25921/rjm6-mq74)"
  - "Open Data BCN PrecipitacionsBCNDesDe1786"
summary_rows:
  - label: "Blind 2-break interval (1521-1825)"
    value: "1758-1813 (7/25 = 28.0% vs 117/140 = 83.6%)"
    dim: "OR=13.08, Fisher p=6.30e-08; scan-adj p=0.0005 (blk 1,3) / 0.0035 (blk 5); 1714-1825 scan p=0.045"
  - label: "Liturgical tiers & 1814-1825 rebound"
    value: "Driven by Level 2 (Santa Madrona); L3-5 fell in 1714"
    dim: "L1 -27% (0.66 to 0.48/yr, MW p=0.27); NdII -89% (24.6 to 2.7 d/yr); L3-5 across 1758 p=0.59"
  - label: "Peers & instrumental gauge (1786-1825)"
    value: "BCN 0.32x vs peers 0.61-3.15x; rain 574 vs 436 mm/yr"
    dim: "Shared droughts (>=2 Cat peers): BCN L2+ drops 63.9% to 20.0% of years; gauge Welch p=0.021"
  - label: "CATAV zero-run sensitivity (1601-1843)"
    value: "349/1,701 slots (20.5%) in >=10-yr zero runs"
    dim: "Especially Girona 1619-1645 & 1652-1679; code 0 mixes no-data/normal; gap-free masking removes 70-82%"
viewer_data:
  plot:
    made_from: {"file": "findings/code/barcelona-rogations-escalation-collapse-001/barcelona_rogation_escalation_by_window.csv", "x": "window_midpoint_year", "y": ["escalation_pct", "any_prayer_pct"]}
    mode: "scatter"
    x_label: "15-Year Window Midpoint (CE)"
    y_label: "Percent (%)"
    highlight_x: [1758, 1813]
    series:
      - label: "Barcelona Level 2-5 share (% of active drought years)"
        style: points
        points:
          [[1533, 88.9], [1548, 100.0], [1563, 100.0], [1578, 83.3], [1593, 100.0], [1608, 87.5], [1623, 90.0], [1638, 90.0],
           [1653, 90.0], [1668, 50.0], [1683, 88.9], [1698, 87.5], [1713, 77.8], [1728, 55.6], [1743, 100.0], [1758, 40.0],
           [1773, 50.0], [1788, 14.3], [1803, 33.3], [1818, 77.8]]
      - label: "Barcelona any-drought ceremony (% of all years)"
        style: points
        points:
          [[1533, 60.0], [1548, 46.7], [1563, 73.3], [1578, 40.0], [1593, 40.0], [1608, 53.3], [1623, 66.7], [1638, 66.7],
           [1653, 66.7], [1668, 66.7], [1683, 60.0], [1698, 53.3], [1713, 60.0], [1728, 60.0], [1743, 20.0], [1758, 66.7],
           [1773, 53.3], [1788, 46.7], [1803, 20.0], [1818, 60.0]]
reproduce:
  command: "python3 findings/code/barcelona-rogations-escalation-collapse-001/reproduce_pastdex_finding.py --fetch-providers"
  files:
    - path: findings/code/barcelona-rogations-escalation-collapse-001/barcelona_rogation_escalation_by_window.csv
      label: "20 uniform 15-year windows (1526-1825) of Barcelona Level 2-5 share and any-drought ceremony rates (CC BY 4.0 derived summary)"
    - path: findings/code/barcelona-rogations-escalation-collapse-001/reproduce_pastdex_finding.py
      label: "Pure-stdlib live provider retrieval, Excel/OWDA/rain parsing, and full statistical verification script (MIT; zero third-party packages or redistributed raw tables)"
  repo: null
  data_inputs:
    - "Barriendos (2021) Zenodo DOI 10.5281/zenodo.4695362 (CC BY 4.0; immutable): yearly-drought-indices-barcelona.xlsx and yearly-weighted-drought-indices-catalan-coast.XLS"
    - "Cook et al. (2015) Old World Drought Atlas, NOAA NCEI Study 19419 / DOI 10.25921/rjm6-mq74 (US Gov Public Domain; static 2015 archive): owda-xy.txt and owda.txt"
    - "Open Data Barcelona PrecipitacionsBCNDesDe1786.csv (CC BY 4.0; updated annually in place, canonically gated on 1786-2025 rows)"
credit:
  observed_by: "Barcelona municipal and cathedral scribes (1521-1825), Catalan and Spanish municipal/ecclesiastical chapters, Francesc Salva i Campillo and successors (1786-2025), and European dendrochronologists"
  measured_by: "Mariano Barriendos (Zenodo 4695362; Gorostiza, Marti-Escayol and Barriendos 2021), Servei Meteorologic de Catalunya / Open Data BCN (Prohom et al. 2015), and Edward R. Cook et al. (2015 OWDA)"
  found_by: "David Jimenez Alba (@noemascope)"
data:
  source: "Zenodo 10.5281/zenodo.4695362 (CC BY 4.0), NOAA NCEI Study 19419 OWDA (Public Domain), and Open Data Barcelona (CC BY 4.0)"
  release: "Zenodo v1 (2021-04-15) / OWDA 2015 / Open Data BCN 1786-2025"
  license: "Native PastDex licensing: MIT (script) and CC BY 4.0 (20-row derived window summary CSV); zero upstream raw tables are redistributed"
  usage_rules: "Users retrieve immutable upstream files directly via --fetch-providers (pure Python 3 standard library, zero external packages). Open Data BCN precipitation is gated on canonical 1786-2025 rows so future yearly appends never break verification."
known_check:
  date: "2027-01-01"
  sources:
    - "PastDex dexes-org/pastdex commit 0339d982a44ffd0d42beab18cdded5124f783ae7 (99 findings, 0 open PRs): 0 rogation entries"
    - "Prior literature reviewed and credited: Barriendos, Pena and Martin-Vide (1998, Investigaciones Geograficas 20:99-118, DOI 10.14198/INGEO1998.20.01) reported a homogeneity break at 1756 in a related Barcelona rogation-based rainfall index; Gorostiza, Marti-Escayol and Barriendos (2021, Climate of the Past 17:913-927) accompanies Zenodo 4695362; Barriendos (1999, Scripta Nova 53) defines the five levels; Dominguez-Castro et al. (2010, CP 6:553-562) limits homogeneity guarantees to 1600-1750; Tejedor et al. (2019, CP 15:1647-1664) lists Barcelona source boundaries; Joan Bada (Pedralbes) documents 1759-1788 diocesan rogations"
    - "Live Crossref, arXiv, and web checks; paywalled monographs (Martin-Vide and Barriendos 1995; Barriendos 2005) and original AHCB/ACCB manuscripts remain open"
  result: "Bounded novelty for the explicit Level 1 vs Level 2-5 split (83.6% to 28.0%) within Zenodo 4695362; Barriendos et al. (1998) previously noted a 1756 break in a related composite index"
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In Mariano Barriendos's public Barcelona drought-prayer dataset (Zenodo `4695362`, `1521-1825`, accompanying Gorostiza, Marti-Escayol and Barriendos 2021), `83.5%` of active drought years before `1758` (`111/133`) included ceremonies above Level 1, mainly Level 2 (display of Santa Madrona's relic on the cathedral high altar). From `1758` to `1813`, that share drops to `28.0%` (`7/25`), before returning to `85.7%` (`6/7`) in `1814-1825`. The data's authors previously noted a break at `1756` in a related rainfall index (Barriendos, Pena and Martin-Vide 1998), and Barcelona's own rain gauge was wetter in `1786-1813` (`574 mm/yr`) than `1814-1825` (`436 mm/yr`). Climate, church practice, and archival recording are not separated by the tabulated counts alone.

## Methods & Results

We verified the exact `IMCS = 1*L1 + 2*L2 + 3*L3 + 4*L4 + 5*L5` identity across all `305` Barcelona years (`1521-1825`, `0` discrepancies; the companion `.XLS` extends through `1849` with only `3/24` active years in `1826-1849`, then switches to millimetre rainfall from `1850`, filtered via `v < 50.0`). On the `165` active years, an unsupervised two-break scan (`min_len = 15`) selects `1758-1813` (`|Z| = 5.923`): `P(L2-L5 | IMCS > 0)` falls from `83.6%` (`117/140`) outside to `28.0%` (`7/25`) inside (`OR = 13.08`, Fisher `p = 6.30e-08`; `2,000`-trial global scan `p = 0.0005` at blocks `1` and `3`, `0.0035` at block `5`; restricted `1714-1825` scan `p = 0.045`, direct `16/22` vs `7/25` `p = 0.0034`). Relic-exposure days (`NdII`) drop `-89%` (`24.6` to `2.7` d/yr, `p = 5.81e-10`), while `L1` falls `27%` (`0.66` to `0.48`/yr, Welch `p = 0.068`, MW `p = 0.271`, no significant drop). Per Barriendos (1999), both `L1` and `L2` took place inside the churches, whereas truly public outside processions (`L3-L5`) fell after `1714` (`30/111 = 27.0%` in `1521-1713`, `2/22 = 9.1%` in `1714-1757`, `1/25 = 4.0%` in `1758-1813`; `p = 0.59` across `1758`).

**Controls & limits:** Across `1601-1825`, Barcelona's total index ratio (`0.32x`) sits below nine Iberian peers (total index only, no level split; `0.61x` Toledo and `0.63x` Vic to `3.15x` La Seu d'Urgell, `0/9` significant drops; DiD `t = -5.96`). In droughts shared by `>= 2` other Catalan cities, Barcelona's `>= L2` share fell from `63.9%` to `20.0%` of years (`P(L2-L5 | any)`: `84.9%` to `30.4%`, `p = 1.76e-06`; `L1` `63.9%` vs `65.7%`, any ceremony `75.3%` vs `65.7%`). Summer `OWDA` tree rings do not correlate with Barcelona (`r = -0.04, p = 0.53`). Over `1786-1825` (`28/56` window years), Barcelona rainfall was wetter in `1786-1813` (`574 mm/yr`, `213 mm` Jan-May) than `1814-1825` (`436 mm/yr`, `155 mm` Jan-May; Welch `p = 0.021` / `0.060`), with rain-controlled regressions (`p = 0.057-0.118`; `0.10-0.14` HC3) and dry-year tables (`1/4` vs `4/5` below `350 mm`, Fisher `p = 0.10-0.24`) suggestive rather than decisive. In the 7-city composite `CATAV` (`max diff = 2.22e-16`), `349/1,701` (`20.5%`) slots lie in `>= 10`-year zero runs (notably Girona `1619-1645` and `1652-1679`, `p <= 3.0e-07`). Because the companion file `monthly-drought-index-barcelona.xls` defines `0` as "No data. Normal conditions", long zero runs may mix missing records with quiet years, though gap-free resampling shows mechanical masking also removes `70%-82%` of genuine shifts.

## Discussion

Source boundaries overlap the break: municipal *Acords* begin in `1714`, cathedral *Exemplaria* end in `1814` (Tejedor et al. 2019, Table 2), Dominguez-Castro et al. (2010) limit homogeneity guarantees to `1600-1750`, `L2-L5` without recorded `L1` falls from `24/95` pre-`1714` to `2/29` post-`1714` (`p = 0.038`), and Joan Bada's diocesan registers record major `1764`/`1788` and minor `1774` rogations coded lower in Zenodo `4695362` (adjusted `9/26`, `p = 9.7e-07`). Original AHCB and ACCB manuscripts are needed to settle the cause.
