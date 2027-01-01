---
id: "barnatt-stone-circle-catalogue-001"
name: "The Design and Distribution of Stone Circles in Britain, volume 2, Appendix 1 (White Rose eTheses 14854)"
batch_count: null
short_description: "Widths of 170 British stone circles show no clear sign of a precise shared yard or its double"
claim: "Among 170 British stone circles selected because a catalogue search found no mention of Alexander Thom, diameters showed no significant clustering at multiples of his 0.829 m megalithic yard or its double. Simulations without a shared unit matched or beat the fit in 38% of trials for the yard and 9% for its double, both above the preset 2.5% cutoff."
claim_type: "null-result"
kind: "null-result"
topic: "craft"
subjects:
- "Prehistoric"
- "Megaliths"
- "Metrology"
- "Site plans"
categories:
- "documents"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "We compare published widths to test a unit of length without identifying any individual site."
provenance: "no-object"
provenance_note: "We tested a proposed unit of length using published measurements in John Barnatt’s catalogue and the comparison dataset by Victor Reijs and Thomas Gough."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. We tested all 170 selected diameters together."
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
- "White Rose eTheses 14854, volume 2, Appendix 1"
- "DANS DOI 10.17026/AR/KNJACQ"
summary_rows:
- label: "Sample"
  value: "170 British stone circles with diameters from 3 to 60 m"
- label: "Simulations that matched or beat the fit"
  value: "38% for the yard and 9% for the double yard"
- label: "Cutoff for each test"
  value: "Below 2.5%"
- label: "Main weakness"
  value: "Where a ring had two different widths, the median gap was 1.1 m. Averaging could hide a carefully measured span."
- label: "What the test could miss"
  value: "With 25 cm of random error, the test detected the yard in only 62% of trials even when every simulated circle used it."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/barnatt-stone-circle-catalogue-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Simulations that matched or did better (%)"
    unit: "%"
    mark: [1, 2]
    rows:
      - "170 circles, yard (0.829 m)"
      - "170 circles, double yard (1.658 m)"
      - "170 circles, best fit (0.63 m)"
      - "Thom’s 57 records, yard"
      - "Thom’s 57 records, double yard"
      - "Scotland, double yard (exploratory)"
      - "England and Wales, double yard (exploratory)"
      - "Longer width, yard (exploratory)"
      - "Shorter width, yard (exploratory)"
    series:
      - label: "Simulations"
        values: [38, 9, 12, 6.5, 6, 3, 44, 19, 4]
  table:
    columns:
    - "Sample"
    - "Length tested"
    - "Simulations matching or better"
    rows:
    - - "170 catalogue circles"
      - "Yard (0.829 m)"
      - "38%"
    - - "170 catalogue circles"
      - "Double yard (1.658 m)"
      - "9%"
    - - "170 catalogue circles"
      - "Best fit from 0.6 to 3 m (0.63 m)"
      - "12%"
    - - "Thom’s 57 diameter records"
      - "Yard"
      - "6.5%"
    - - "Thom’s 57 diameter records"
      - "Double yard"
      - "6%"
    - - "Scotland (79 circles, exploratory)"
      - "Double yard"
      - "3%"
    - - "England and Wales (exploratory)"
      - "Double yard"
      - "44%"
    - - "Longer width (exploratory)"
      - "Yard"
      - "19%"
    - - "Shorter width (exploratory)"
      - "Yard"
      - "4%"
    mark:
    - 1
    - 2
    caption: "Each percentage shows how often simulations without a shared unit matched or beat the observed fit. The highlighted tests each needed less than 2.5%. The search across lengths compared the best fit in each set and needed less than 5%."
reproduce:
  command: null
  files:
    - path: findings/code/barnatt-stone-circle-catalogue-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "John Barnatt (1987), The Design and Distribution of Stone Circles in Britain, University of Sheffield PhD thesis, volume 2, Appendix 1, White Rose eTheses 14854. Victor Reijs and Thomas Gough (2024), Size of some UK based stone circles, DANS Data Station Archaeology, DOI 10.17026/AR/KNJACQ. Both consulted on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "John Barnatt (1987), The Design and Distribution of Stone Circles in Britain, University of Sheffield PhD thesis, volume 2, Appendix 1, White Rose eTheses 14854. Victor Reijs and Thomas Gough (2024), Size of some UK based stone circles, DANS Data Station Archaeology, DOI 10.17026/AR/KNJACQ. Both consulted on 2026-12-23."
  release: ""
  license: "Barnatt’s thesis, licence not recorded in our notes. Reijs and Gough, CC BY-NC-SA 4.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "John Barnatt (1987), The Design and Distribution of Stone Circles in Britain, chapter 2. We read his discussion of earlier tests, including his 1984 work with Gordon Moir."
  - "Wikipedia, “Megalithic yard”. We read its summary of work by D. G. Kendall, P. R. Freeman and Heggie."
  result: "Barnatt’s review was the closest match. Moir found strong support in the circles Thom used to estimate the yard. The case weakened in the larger sample. Barnatt found no support for a shared yard. Kendall reportedly found a similar regional split in Thom’s data in 1974. The sources checked were in English. We did not read the original works by Kendall, Freeman or Heggie."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We found no clear sign that builders used a precise shared yard or its double across 170 British stone circles. Uneven rings could hide a measure used more loosely.

## Introduction

Alexander Thom proposed a megalithic yard of 0.829 metres. Imagine stretching a tape marked in those yards across a circle. If builders counted out whole yards, the far side should fall near a mark.

Gordon Moir found strong support in the circles Thom used to estimate the yard. The case weakened as more circles came in. John Barnatt, who worked with Moir, concluded that the evidence did not support a shared yard.

## Methods

We selected circles 3 to 60 metres across. We kept entries where our search found no mention of Thom. Thom may still have surveyed some. We used plans Barnatt rated good or flagged as somewhat uncertain. We averaged the widths when he gave two. AI read the catalogue and extracted measurements. No specialist checked that reading.

D. G. Kendall’s test gives more weight to widths closer to whole multiples of a length. Our main control was thousands of simulated sets of widths with no shared unit. We copied the general spread of sizes and modelled rounding to half a metre or a tenth of a metre.

We set the rule in advance. For either length to pass, fewer than 2.5% of simulations had to match or beat the observed fit.

## Results

For the yard, 38% of simulations did at least as well. For the double yard, 9% did. Neither passed. A planned search from 0.6 to 3 metres also failed. Widths clustered most strongly at half-metre intervals.

In separate controls with a 5% cutoff, false alarms ranged from 3% to 6%. We then built a yard into every simulated circle and added 25 centimetres of random error. With the 2.5% cutoff, we detected it only 62% of the time.

## Discussion

Modern rounding could explain the half-metre pattern. We could compare surveyors’ measurements for only nine circles. Surveyors may have had reasons we cannot see for choosing particular spans. We have not contacted the authors.

Where rings had two different widths, the typical gap was 1.1 metres. Averaging could hide a carefully measured span. Builders might also have paced out distances.

After seeing the results, we compared regions and tried each width separately. Four of 22 overlapping checks fell below 5%. In Scotland, 3% of simulations matched or beat the double yard’s fit. Lengths of 1.82 and 2.24 metres fit better there.

A stronger test would use new laser surveys of well-preserved, nearly round Scottish circles, including excavated stone sockets where available. Set the rule in advance and test the double yard once.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/stone-age-ruler/>.
