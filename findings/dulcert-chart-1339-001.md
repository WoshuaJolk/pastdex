---
id: "dulcert-chart-1339-001"
name: "Angelino Dulcert’s sea chart of 1339 CE, BnF GE B-696 (RES)"
batch_count: null
short_description: "On Dulcert’s sea chart, nearby places tended to need similar corrections"
claim: "Among 104 landmarks on Dulcert’s chart, the within-region score for differences in position errors was 1.64 times as high for pairs 400–800 km apart as for pairs 0–100 km apart. This exploratory result offers candidate confirmation of Nicolai’s observation that nearby places can share similar map errors."
claim_type: "confirmation"
kind: "technique"
topic: "craft"
subjects:
- "Late Medieval"
- "Latin (language)"
- "Nautical charts"
- "Cartography (discipline)"
categories:
- "historical-maps"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "documented"
provenance_note: "The Bibliothèque nationale de France holds the chart in its Cartes et plans department. The scan record lists Auguste Lesouëf (1829–1906 CE) as a former owner but gives no date for the library’s acquisition."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. We used all 104 landmarks on one chart. We later repeated the test without six doubtful identifications."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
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
- "Bibliothèque nationale de France, Cartes et plans, GE B-696 (RES)"
- "BnF btv1b52503220z"
summary_rows:
- label: "Sample"
  value: "104 places on one chart from 1339 CE"
- label: "Pairs 0–100 km apart"
  value: "12.5 km difference score"
- label: "Pairs 400–800 km apart"
  value: "20.5 km difference score"
- label: "Ratio of far to near scores"
  value: "1.64 on the chart. The middle 90% of ratios with independent errors ran from 0.84 to 1.13."
- label: "Separate check"
  value: "Our sailing simulation failed to reproduce Nicolai’s estimates in all three regions tested."
- label: "Main weakness"
  value: "We chose the regional test after seeing the pattern across the whole chart."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/dulcert-chart-1339-001/comparison.csv", "rows": "row", "value": ["value", "comparison", "comparison_2"]}
    x_label: "Disagreement between corrections (km)"
    rows:
      - "0–100 km apart"
      - "100–200 km apart"
      - "200–400 km apart"
      - "400–800 km apart"
    series:
      - label: "Dulcert’s chart"
        values: [12.5, 17.1, 19.3, 20.5]
      - label: "Independent errors"
        values: [18.9, 18.8, 18.6, 18.2]
      - label: "Sailing model"
        values: [12.6, 15.9, 18.3, 19.4]
  table:
    columns:
    - "Distance within a region"
    - "Dulcert’s chart (km)"
    - "Independent errors (km)"
    - "Sailing model (km)"
    rows:
    - - "0–100 km"
      - "12.5"
      - "18.9"
      - "12.6"
    - - "100–200 km"
      - "17.1"
      - "18.8"
      - "15.9"
    - - "200–400 km"
      - "19.3"
      - "18.6"
      - "18.3"
    - - "400–800 km"
      - "20.5"
      - "18.2"
      - "19.4"
    mark:
    - 1
    - 4
    caption: "Higher scores mean less agreement between corrections within a region. The two simulations show median scores. The best match used one voyage per leg and 10 km of drawing error. Our reconstruction failed a separate check against Nicolai’s estimates."
reproduce:
  command: null
  files:
    - path: findings/code/dulcert-chart-1339-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We used the Bibliothèque nationale de France scan of Dulcert’s 1339 CE chart via Wikimedia Commons (btv1b52503220z) and the Natural Earth 1:10m coastline on 2026-12-23. We also read Roelof Nicolai’s 2014 Utrecht University thesis (handle 1874/291367) and Tome Marelić’s 2026 study of the Carta Riccardiana (DOI 10.5194/hgss-17-83-2026)."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We used the Bibliothèque nationale de France scan of Dulcert’s 1339 CE chart via Wikimedia Commons (btv1b52503220z) and the Natural Earth 1:10m coastline on 2026-12-23. We also read Roelof Nicolai’s 2014 Utrecht University thesis (handle 1874/291367) and Tome Marelić’s 2026 study of the Carta Riccardiana (DOI 10.5194/hgss-17-83-2026)."
  release: ""
  license: "BnF scan and Natural Earth coastline are public domain. Marelić (2026) is CC BY 4.0. Nicolai (2014), licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Roelof Nicolai (2014), A critical review of the hypothesis of a medieval origin for portolan charts. We read chapters 5 to 9 and Appendix III of this Utrecht University doctoral thesis."
  - "Tome Marelić (2026), Hist. Geo Space Sci. 17, 83–112. We read the article on how the Carta Riccardiana may have been assembled."
  result: "We checked two studies in English. Nicolai came closest. Drawing on Waldo Tobler, the author described how map errors can grow less alike with distance (section 6.1.4, p. 173). We saw no use of this particular regional test on Dulcert’s chart in what we read. We could not read the papers by Nicolai (2024) and J. A. Gaspar (2023) that Marelić cited. We cannot say whether others have used this test."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

On Angelino Dulcert’s sea chart of 1339 CE, nearby places tended to need similar corrections to line up with a modern map. A mapmaker could pass a mistake from cape to cape by following sailors’ directions or by copying a coast in short stretches.

## Introduction

Suppose a mapmaker draws a cape too far west and uses it to place the next cape. Even perfect sailing directions would put both too far west.

Drawing on Waldo Tobler’s work, Roelof Nicolai described how map errors can grow less alike with distance. We looked for that pattern on a medieval sea chart called a portolan.

## Methods

We marked 104 places on a scan. We lined up the western, central and eastern Mediterranean and the Black Sea separately with a modern map. We could shift, turn, stretch and skew each region.

Picture an arrow from each chart position to its modern position. For each pair of places in the same region, we brought the arrow tails together and measured the gap between the tips. We pooled these pairs and grouped them by distance. For each group we squared the gaps, averaged them, took the square root and halved it. This score gives large gaps extra weight.

For the main control, we moved each point on accurate regional maps independently at random. We repeated the alignment and scoring. We also simulated linked voyages using Nicolai’s estimates of errors in direction and distance. AI read the studies and measured the scan. No specialist checked that work.

## Results

Scores rose with distance from 12.5 through 17.1 and 19.3 to 20.5 km. Dividing the last score by the first gave 1.64. The middle 90% of control ratios ran from 0.84 to 1.13. Leaving out six doubtful places gave 1.56 on the chart.

With one voyage per stretch, 10 km of drawing error gave the closest match. The chart’s ratio fell within the middle 90% of simulations with either 5 or 10 km of drawing error.

We set a separate test in advance. Could we reproduce Nicolai’s estimates of position errors? Our simulation fell short in all three regions. In the eastern Mediterranean we got about 30 km against the published figure of roughly 100 km.

## Discussion

We measured one chart and misidentified some places. We chose the regional test after seeing the pattern across the whole chart.

Nicolai may have had reasons for choices we could not reconstruct. We have not contacted the author. The medieval sailing guide in that study, the Compasso de Navegare, gives less precise directions and distances than our model assumes.

The pattern alone cannot tell us how Dulcert’s chart was made. To see whether copying could produce the same pattern, repeat the test on a chart known to have been copied from separate sheets.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/portolan-charts/>.
