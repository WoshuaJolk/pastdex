---
id: "wwi-loss-bearings-2026"
name: "HMSO British Vessels Lost at Sea (1919) WWI bearings"
batch_count: null
short_description: "Late-war (1917-1918) WWI British loss bearings match magnetic north rather than true north across 209 UKHO controls"
claim: "Testing 209 WWI British merchant loss bearings (HMSO 1919, >= 5 nm from landmark) against publicly charted UKHO positions shows the pre-registered strong-identity rule is underpowered (n = 4, split 2-2; formal verdict NO DETECTABLE EFFECT), but across all 209 controls reading bearings as magnetic (IGRF-14, -13.6 to -20.3 deg) moves the plotted position closer in 71% of cases (p = 1.6e-9, median miss 2.8 vs 4.1 nm), driven by a sharp era split between 1914-1916 (43%, -1.6 deg offset) and 1917-1918 (76% and 84%, -16.4 and -17.3 deg, Fisher p = 5e-7)."
claim_type: "correction"
kind: "event"
topic: "trade"
subjects:
- "Mariners' compasses"
- "Records (documents)"
- "Military records"
categories:
- "documents"
- "historical-maps"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "No new or unrecorded site coordinates, candidate positions, or dive information are published; only aggregate bearing-offset statistics derived from already-public OGL v3 UKHO data."
provenance: "no-object"
provenance_note: "The study analyzes published archival loss bearings from HMSO (1919) as transcribed by naval-history.net against publicly released UKHO OGL v3 data via EMODnet WFS, GeoNames, and IGRF-14."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out for decipherment. Pre-registered rule tested on 4 strong-identity controls (2-2); exploratory magnetic vs true comparison tested on 209 controls plus an opposite-sign rotation placebo (8% win rate) and 578 unmatched losses."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "DOI: 10.5281/zenodo.25127803"
- "HMSO British Vessels Lost at Sea 1914-1918 (1919)"
summary_rows:
- label: "Pre-registered decision"
  value: "NO DETECTABLE EFFECT"
  dim: "Strong-identity subset had only n = 4 (2-2)"
- label: "All 209 UKHO controls"
  value: "71% closer as magnetic"
  dim: "p = 1.6e-9; median miss 2.8 vs 4.1 nm; placebo 8%"
- label: "1914-1916 (n = 54)"
  value: "43% closer (-1.6 deg offset)"
  dim: "Mixed: surveyed 68% magnetic vs filing-only 25%"
- label: "1917-1918 (n = 155)"
  value: "76% (1917) & 84% (1918)"
  dim: "Offsets -16.4 & -17.3 deg vs -16.2 & -16.7 deg IGRF"
- label: "Unmatched candidates"
  value: "0 reach 0.30 threshold"
  dim: "Max calibrated probability 17% at q = 0.31; none released"
- label: "Specialist review"
  value: "None yet (2 blind AI referee rounds)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/wwi-loss-bearings-2026/wwi_bearings_by_year.csv", "x": "year", "line": ["median_offset_deg", "mean_declination_deg"]}
    mode: "scatter"
    x_label: "Loss year (1915 = 1914-1916 pooled)"
    y_label: "Angle (degrees)"
    series:
      - label: "Median bearing offset (deg)"
        style: line
        points:
          [[1915, -1.6], [1917, -16.4], [1918, -17.3]]
      - label: "Mean IGRF-14 declination (deg)"
        style: line
        points:
          [[1915, -16.1], [1917, -16.2], [1918, -16.7]]
reproduce:
  command: "PY=python3 sh run_all.sh"
  files:
    - path: findings/code/wwi-loss-bearings-2026/wwi_bearings_by_year.csv
      label: Annual bearing offsets and IGRF-14 declination
  repo: "https://github.com/rpinho/wwi-loss-bearings-2026"
  data_inputs: "UKHO data via EMODnet Human Activities WFS (OGL v3), HMSO (1919) transcription via naval-history.net, GeoNames gazetteer, SRTM15+ V2.7 coast mask, and IGRF-14 geomagnetic declination via ppigrf."
credit:
  observed_by: "HMSO (1919), Don Kindell (naval-history.net), UKHO/EMODnet, GeoNames, and IAGA (IGRF-14)"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "HMSO (1919) British Vessels Lost at Sea, UKHO via EMODnet WFS (OGL v3), GeoNames (CC BY 4.0), SRTM15+ V2.7, and IGRF-14."
  release: "v1.0 (DOI 10.5281/zenodo.25127803)"
  license: "Code is MIT; text, figures, and derived tables are CC BY 4.0; UKHO source is OGL v3."
  usage_rules: "No site positions, candidate tables, or dive details are attached or published here. Full public scripts and calibration summaries are archived at Zenodo DOI 10.5281/zenodo.25127803."
known_check:
  date: "2026-12-12"
  sources:
  - "McCartney (2022), Echoes from the Deep, which systematically plotted HMSO bearings as true"
  - "UKHO charting conventions and naval-history.net HMSO 1919 transcription notes"
  result: "McCartney (2022) plotted HMSO bearings as true because the convention is rarely stated; we found no prior systematic quantitative test of magnetic vs true bearing offsets by war year using IGRF-14."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Most British merchant losses of World War I are recorded in the 1919 HMSO register as a distance and compass bearing from a coastal landmark, without stating whether the bearing is true or magnetic. Testing 209 linked UKHO control records shows that late-war (1917 to 1918) bearings closely match 1917 to 1918 magnetic declination (-16 to -17 degrees), whereas 1914 to 1916 records are a mixture.

## Introduction

Systematic historical inventories such as McCartney (2022) plotted HMSO (1919) range-and-bearing loss reports as true bearings because the archival convention is unstated. Because magnetic declination around Britain in 1914 to 1918 was roughly -14 to -20 degrees, confusing magnetic and true bearings shifts a plotted position by several nautical miles. We tested which convention fits observed UKHO control positions better without publishing any new site locations.

## Methods

We linked HMSO (1919) merchant loss reports (at least 5 nautical miles from their named GeoNames landmark) to sensor- or diver-detected UKHO records in the public EMODnet OGL v3 release (n = 209 controls) and computed each event's historical magnetic declination using IGRF-14. A frozen rule (`FREEZE.txt`) required a strong-identity subset to agree before declaring a confirmatory effect, alongside an opposite-sign rotation placebo and a calibrated matching test across 578 unmatched losses (withholding all candidate tables).

## Results

The pre-registered strong-identity subset contained only 4 controls (split 2-2), so the formal pre-registered verdict is NO DETECTABLE EFFECT. Across all 209 controls, however, applying IGRF-14 magnetic declination moves the plotted position closer in 71% of cases (p = 1.6e-9, median miss falling from 4.1 to 2.8 nm), while an opposite-sign placebo wins only 8%. Splitting by year reveals a sharp post-hoc transition (Fisher p = 5e-7): 1914 to 1916 losses (n = 54) are mixed (43% magnetic closer, median offset -1.6 deg vs -16.1 deg declination), whereas 1917 (n = 72, 76%, offset -16.4 deg) and 1918 (n = 83, 84%, offset -17.3 deg) track per-case IGRF-14 declination (-16.2 and -16.7 deg) better than a fixed -16 deg rotation (59%, Wilcoxon p = 0.016), reducing median 1917 to 1918 miss distance from 4.4 to 2.1 nm. Among 578 unmatched losses, no candidate reached the 0.30 reporting threshold (peak calibrated probability 17% at q = 0.31), and no candidate coordinates are released.

## Discussion

Because UKHO charting conventions for early- and late-war filings can themselves reflect how wartime reports were originally plotted, circularity through UKHO records cannot be ruled out in either period (even filing-only 1917 to 1918 records lean magnetic at 69%, n = 26). Checking primary Admiralty war diaries and Lloyd's casualty returns for the 1916 to 1917 convention shift would settle whether the change occurred in wartime reporting or post-war transcription. AI agents (Claude) ran the analysis under Ricardo Pinho's direction, and two blind AI referee rounds audited the study (Zenodo DOI 10.5281/zenodo.25127803); no human maritime historian has reviewed it yet.
