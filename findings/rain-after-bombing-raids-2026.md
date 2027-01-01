---
id: "rain-after-bombing-raids-2026"
name: "USAF THOR WWII bombing raids and ECA&D European daily rain"
batch_count: null
short_description: "Matched downwind-vs-upwind test on WWII bombing raids finds no support for the 1871 'rain follows battles' hypothesis"
claim: "Testing 429 frozen (258 de-duplicated) WWII bombing raid cell-days of 1,000+ recorded tons from the USAF THOR database against ECA&D daily European station rain 25 to 300 km away yields a pre-registered verdict of INCONCLUSIVE (UNDERPOWERED), with downwind stations 20.0% drier (95% CI -36.0% to -2.2%), upwind stations 13.4% drier (-30.8% to +6.3%), and downwind minus upwind -6.6% (-18.3% to +8.0%), giving no support to Edward Powers' 1871 claim that heavy bombardment brings rain."
claim_type: "null-result"
kind: "null-result"
topic: "ideas"
subjects:
- "Military records"
- "Meteorology"
- "Weather diaries"
categories:
- "documents"
- "historical-maps"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study cross-matches public USAF THOR WWII mission records, ECA&D blended daily European station precipitation, and NOAA-CIRES-DOE 20th Century Reanalysis V3 winds."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out for decipherment. Pre-registered synthetic power checks injected a +10% rain signal into 16 shifted calendars (detected in 1/16; 13/16 required about +35%), causing the study to report INCONCLUSIVE (UNDERPOWERED) under its frozen rule."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-12"
viewer: comparison
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "DOI: 10.5281/zenodo.25134832"
- "USAF THOR WWII Database (THOR_WWII_DATA_CLEAN.csv)"
- "ECA&D blended daily precipitation"
summary_rows:
- label: "Pre-registered verdict"
  value: "INCONCLUSIVE (UNDERPOWERED)"
  dim: "Power check needed ~+35% rain for 13/16 detection"
- label: "Downwind 4-day rain (frozen)"
  value: "-20.0% (-36.0 to -2.2)"
  dim: "429 raid cell-days (1,000+ recorded tons)"
- label: "Upwind 4-day rain (frozen)"
  value: "-13.4% (-30.8 to +6.3)"
  dim: "Both sides ~25% drier on raid day (fair-weather selection)"
- label: "Downwind minus upwind"
  value: "-6.6% (-18.3 to +8.0)"
  dim: "De-duplicated (n = 258): -7.7% (-23.1 to +10.5)"
- label: "Specialist review"
  value: "None yet (2 blind AI referee rounds, ACCEPT)"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/rain-after-bombing-raids-2026/comparison.csv", "rows": "row", "value": ["value", "comparison"], "range": ["low", "high"]}
    x_label: "Change in rain (%, bars: range in the table)"
    unit: "%"
    line: {"at": 0, "label": "No change"}
    mark: [3]
    rows:
      - "Downwind, raid day + 3 days"
      - "Upwind, raid day + 3 days"
      - "Downwind relative to upwind"
    series:
      - label: "Frozen exposure (n = 429)"
        values: [-20, -13.4, -6.6]
        low: [-36, -30.8, -18.3]
        high: [-2.2, 6.3, 8]
      - label: "De-duplicated (n = 258)"
        values: [-17, -9.7, -7.7]
  table:
    columns:
    - "Station group (25-300 km)"
    - "Frozen exposure (n = 429)"
    - "De-duplicated (n = 258)"
    rows:
    - - "Downwind (raid day + 3 days)"
      - "-20.0% [-36.0, -2.2]"
      - "-17.0% [-33.1, +2.2]"
    - - "Upwind (raid day + 3 days)"
      - "-13.4% [-30.8, +6.3]"
      - "-9.7% [-29.5, +14.4]"
    - - "Downwind relative to upwind"
      - "-6.6% [-18.3, +8.0]"
      - "-7.7% [-23.1, +10.5]"
reproduce:
  command: "sh run_all.sh"
  files:
    - path: findings/code/rain-after-bombing-raids-2026/comparison.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/rain-after-bombing-raids"
  data_inputs: "USAF THOR WWII mission database (THOR_WWII_DATA_CLEAN.csv), ECA&D blended daily station precipitation (Klein Tank et al. 2002), and NOAA-CIRES-DOE 20th Century Reanalysis V3 winds (Slivinski et al. 2019)."
credit:
  observed_by: "US Air Force (THOR), KNMI and national meteorological services (ECA&D), and NOAA-CIRES-DOE 20CRv3"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "USAF THOR WWII database, ECA&D blended daily precipitation, and NOAA-CIRES-DOE 20CRv3."
  release: "v1.0.0 (DOI 10.5281/zenodo.25134832)"
  license: "Repository text, code, and figures are CC BY 4.0; ECA&D raw series remain under ECA&D non-commercial research terms and are not redistributed."
  usage_rules: "Only summary contrast intervals are reported here; full scripts and event-level derived means are archived at Zenodo DOI 10.5281/zenodo.25134832."
known_check:
  date: "2026-12-12"
  sources:
  - "Edward Powers (1871), War and the Weather"
  - "Discovery Board (November 2026) American Civil War test on reanalysis precipitation"
  result: "An earlier Civil War test used reanalysis rain; we found no prior test of 'rain follows battles' combining WWII bombing tonnage, observed daily station gauges, and a downwind-vs-upwind wind-sector contrast."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In 1871 Edward Powers argued that heavy artillery bombardment triggers rainfall, prompting US Congress to fund explosive rain-making trials. Testing heavy World War II bombing raids across Europe against observed daily rain gauges downwind and upwind finds no increase in rainfall, though statistical power is limited to large effects.

## Introduction

The 19th-century belief that concussive battles bring rain has rarely been tested with high-tonnage bombardment logs and observed daily station precipitation. Heavy WWII bombing raids (1,000+ recorded tons) provide orders of magnitude more explosive energy than 19th-century artillery and can be paired with wind-sector downwind and upwind rain gauges to control for synoptic weather selection.

## Methods

We matched USAF THOR WWII bombing raids (1,000+ recorded tons) with ECA&D blended daily European precipitation stations 25 to 300 km away, classifying stations as downwind or upwind using NOAA-CIRES-DOE 20th Century Reanalysis V3 winds. Four-day rainfall (raid day plus the next 3 days) was compared against matched calendar days at the same stations under a frozen protocol (`FREEZE.txt`), alongside a post-hoc de-duplicated raid series (`FREEZE_AMENDMENTS.txt` A1) and 16 calendar-shifted synthetic power injections.

## Results

The pre-registered power check failed (an injected +10% rainfall increase was detected in only 1 of 16 shifted calendars, with 13/16 requiring roughly +35%), so the frozen verdict is INCONCLUSIVE (UNDERPOWERED). Across 429 frozen raid cell-days, downwind stations were 20.0% drier (95% CI -36.0% to -2.2%), upwind stations were 13.4% drier (-30.8% to +6.3%), and the downwind-minus-upwind contrast was -6.6% (-18.3% to +8.0%). De-duplicating repeated THOR mission rows (n = 258) gave -17.0% downwind, -9.7% upwind, and -7.7% (-23.1% to +10.5%) downwind minus upwind. Both downwind and upwind stations were roughly 25% drier on the raid day itself, consistent with bombing raids being flown in clear weather.

## Discussion

This test cannot rule out a small rainfall effect below roughly +20 to +35%, nor does it show that raids suppressed rain; it simply provides no support for bombardment-induced rainfall. THOR tonnages are recorded sums rather than independently validated ordnance totals. Pooling hourly synoptic radar/station records across additional theaters or matching on pre-raid cloud cover and barometric pressure would tighten the confidence interval. AI agents (Claude) ran the analysis under Ricardo Pinho's direction, and a blind clean-room AI referee independently reproduced the numbers across two rounds (`ACCEPT`, Zenodo DOI 10.5281/zenodo.25134832).
