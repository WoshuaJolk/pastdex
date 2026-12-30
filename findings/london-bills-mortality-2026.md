---
id: "london-bills-mortality-2026"
name: "London Weekly Bills of Mortality (1647-1845)"
batch_count: null
short_description: "Pre-registered changepoint audit of 180 London Bill years tests when major killers fell relative to medical fixes"
claim: "Applying a frozen piecewise-linear BIC changepoint rule to 180 usable years of the London Weekly Bills of Mortality (1647-1845, 329,666 weekly cause counts), smallpox shows a steep decline onset at 1796 (90% CI 1789-1801, matching vaccination in 1798 and after 1721/1763 inoculation), fevers declined before the 1802 London Fever Hospital (1790, CI 1699-1795), and apparent dropsy (1830) and childbed (1834) declines vanish when the 1832-1845 Unknown label is removed."
claim_type: "confirmation"
kind: "event"
topic: "lives"
subjects:
- "Bills of mortality"
- "Burial registers"
- "Plagues"
categories:
- "documents"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The analysis uses transcribed weekly cause-of-death counts from Smith, Davenport & Newton (2020), UK Data Service SN 854104, and RRCHNM Death by Numbers (chnm/bom), without physical manuscript examination."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. Six pre-registered validation controls were run (C2, C5, C6 passed; C1 and C4 failed; C3 not run), and the result is disclosed as failed-validation under the frozen protocol."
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
- "DOI: 10.5281/zenodo.25129011"
- "UK Data Service SN 854104 (doi:10.5255/UKDA-SN-854104)"
summary_rows:
- label: "Series audited"
  value: "180 bill years (1647-1845)"
  dim: "9,950 weekly bills; 329,666 cause counts"
- label: "Smallpox decline onset"
  value: "1796 (90% CI 1789-1801)"
  dim: "AT 1798 vaccination; AFTER 1721 & 1763 inoculation"
- label: "Fevers decline onset"
  value: "1790 (90% CI 1699-1795)"
  dim: "BEFORE 1802 London Fever Hospital in all runs"
- label: "Dropsy & childbed"
  value: "No decline before 1830s"
  dim: "1830/1834 drops vanish without Unknown label (S5)"
- label: "Validation controls"
  value: "Failed-validation (C1, C4 failed)"
  dim: "C4 shows +-7-8 yr ramp resolution limit"
- label: "Specialist review"
  value: "None yet (1 blind AI referee round)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/london-bills-mortality-2026/london_bills_decades.csv", "x": "decade", "line": ["smallpox_pct", "fevers_pct", "convulsions_pct"]}
    mode: "scatter"
    x_label: "Decade"
    y_label: "Share of non-plague burials (%)"
    series:
      - label: "Smallpox"
        style: line
        points:
          [[1760, 10.6], [1770, 10.2], [1780, 8.7], [1790, 9.2], [1800, 7.2], [1810, 4.3], [1820, 3.4], [1840, 1.0]]
      - label: "Fevers"
        style: line
        points:
          [[1760, 14.7], [1770, 12.3], [1780, 12.6], [1790, 10.1], [1800, 9.4], [1810, 5.6], [1820, 4.8], [1840, 2.4]]
      - label: "Convulsions"
        style: line
        points:
          [[1760, 26.0], [1770, 26.5], [1780, 23.7], [1790, 21.9], [1800, 19.5], [1810, 17.6], [1820, 13.4], [1840, 7.1]]
reproduce:
  command: "src/fetch_data.sh && .venv/bin/python src/build_series.py && src/run_all.sh"
  files:
    - path: findings/code/london-bills-mortality-2026/london_bills_decades.csv
      label: Decade burial shares in the chart
  repo: "https://github.com/rpinho/london-bills-mortality-2026"
  data_inputs: "Smith, Davenport & Newton (2020), London weekly bills of mortality 1644-1849, UK Data Service SN 854104 (doi:10.5255/UKDA-SN-854104), and RRCHNM Death by Numbers (github.com/chnm/bom) for control C6."
credit:
  observed_by: "London parish searchers and Company of Parish Clerks (1647-1845); transcribed by Smith, Davenport & Newton (2020)"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "UK Data Service SN 854104 (London weekly bills of mortality, 1644-1849) and RRCHNM Death by Numbers (chnm/bom)."
  release: "v1.0 (DOI 10.5281/zenodo.25129011)"
  license: "Source transcription SN 854104 is CC BY-NC-SA 4.0; text is CC BY 4.0; code is MIT; derived tables are CC BY-NC-SA 4.0."
  usage_rules: "Only derived decade burial shares are attached here. Full scripts and sensitivity outputs are archived at Zenodo DOI 10.5281/zenodo.25129011."
known_check:
  date: "2026-12-12"
  sources:
  - "Davenport, Schwarz & Boulton (2011) on adult smallpox decline in London"
  - "Krylova & Earn (2020) on gradual London smallpox decline from ca. 1770"
  - "Loudon (1992) on lying-in hospital maternal mortality"
  result: "Headline causes in the London Bills are well studied; this entry is a uniform pre-registered changepoint re-test across 13 cause groups with explicit recording-artifact controls, not a claim of first discovery."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We applied a single pre-registered changepoint test across two centuries of London's weekly Bills of Mortality (1647 to 1845) to check when major killers began falling relative to credited medical interventions. Only smallpox's steep drop aligns with its credited fix (1798 vaccination), fevers were already falling before the 1802 fever hospital, and apparent dropsy and childbed declines in the 1830s are recording artifacts caused by a surge in "Unknown" burials.

## Introduction

The weekly London Bills of Mortality record burial counts by cause across 9,950 transcribed weeks from 1644 to 1849. Because cause labels were reorganized in 1819 to 1820 and 1832 and an "Unknown" category grew to 29 to 42% of non-plague burials in 1840 to 1845, apparent declines can reflect bookkeeping changes rather than real mortality shifts. We froze one uniform changepoint rule before computing any trends and tested 13 cause groups against credited medical dates.

## Methods

Using Smith, Davenport & Newton (2020, UKDS SN 854104), we kept 180 bill years with at least 40 weekly cause reports (1647 to 1845) and modeled the log share of non-plague burials with continuous piecewise-linear trends of 0 to 3 knots (at least 15 years apart, selected by BIC) and 1,000 moving-block bootstrap replicates (8-year blocks). Five sensitivity runs varied knot spacing, plague inclusion, decline threshold, time range (1670 to 1829), and removal of "Unknown" from the denominator (S5). Six pre-registered controls checked plague timing (C1, C2), four known label-change dates (C4, C5), and transcription agreement against RRCHNM's Death by Numbers (C6: 99.9% match across 801 cells).

## Results

Smallpox's steep decline begins at 1796 (90% CI 1789 to 1801; 1792 in S5), matching 1798 vaccination and coming after 1721 and 1763 inoculation, though the onset is sensitive to the 1796 peak year (18.5% of burials) and BIC prefers one knot over two by only 1.2 units. Fevers begin declining at 1790 (CI 1699 to 1795; 1787 in S5), preceding the 1802 London Fever Hospital in every sensitivity run. Dropsy (1830) and childbed (1834) show no decline before the 1830s, and both apparent drops disappear in S4 (stopping at 1829) and S5 (removing "Unknown"); convulsions' 1777 onset also disappears in S5. Controls C1 (only 4 usable pre-1665 years) and C4 (0/4 exact knots within +-3 years, instead bracketing each relabelling as a 15-year ramp) failed, so the study is classified as failed-validation.

## Discussion

Because control C4 showed that abrupt changes are dated as ramps starting 7 to 8 years early, onset estimates carry roughly +-7 to 8 years of resolution uncertainty and cannot separate gradual pre-1798 smallpox easing from post-1798 vaccination. Cause shares are compositional, lack age breakdowns, and depend on lay parish searchers rather than physicians. Re-running age-specific parish register series with births as the maternal-mortality denominator would settle the inoculation and childbed questions. AI agents (Claude) wrote the code and text under Ricardo Pinho's direction, and one blind AI referee round audited the release (Zenodo DOI 10.5281/zenodo.25129011); no human historian has reviewed it yet.
