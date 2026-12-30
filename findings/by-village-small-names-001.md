---
id: "by-village-small-names-001"
name: "Domesday villages and GB1900 map names"
batch_count: null
short_description: "Map names near villages ending in -by could not tell us where Vikings farmed."
claim: "Near -by villages, the estimated odds of a Norse word were 0.69 times those near villages with English endings (0.54 to 0.88, p = 0.01). We report a null result because the test detected a simulated 1.3-fold rise in odds in only 48% of trials, below the required 80%."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Viking"
- "Norse (ancient)"
- "English (language)"
- "Historical maps"
categories:
- "language-comparison"
- "historical-maps"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The comparison uses place names from the published Hull Domesday Project data and GB1900 map labels."
human_remains: false
exposes_living_people: false
tested_on: "We held out no texts, map labels or words. We propose no new reading."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: "table"
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers: []
summary_rows:
- label: "Villages"
  value: "482 in the -by group, 217 in the -thorpe group and 2,445 with English endings"
- label: "Coverage"
  value: "Yorkshire, Lincolnshire, the East Midlands and East Anglia"
- label: "Relative odds of a Norse word"
  value: "0.69 for -by versus English endings (0.54 to 0.88)"
- label: "Time gap"
  value: "About 800 years between Domesday Book and the maps"
- label: "Main weakness"
  value: "The test detected a simulated 1.3-fold rise in odds in 48% of trials. It needed to reach 80%."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Comparison or check"
    - "Result"
    - "Interval or benchmark"
    - "What it means"
    rows:
    - - "-by, 20 km squares"
      - "Odds ratio 0.69"
      - "0.54 to 0.88, p = 0.01"
      - "Lower estimated odds than for English endings"
    - - "-by, 10 km squares"
      - "Odds ratio 0.77"
      - "0.55 to 1.09"
      - "The interval includes equal odds"
    - - "-by, omitting the five squares that pulled the estimate down most"
      - "Odds ratio 0.82"
      - "No interval reported"
      - "Smaller gap in a check chosen after seeing the result"
    - - "-thorpe group, 20 km squares"
      - "Odds ratio 0.91"
      - "0.60 to 1.30"
      - "The interval includes equal odds"
    - - "Simulated 1.3-fold rise in odds"
      - "Detected in 48% of trials"
      - "At least 80%"
      - "The test missed too many known changes"
    - - "Shuffled endings with no change added"
      - "5% false alarms"
      - "At most 8%"
      - "Within the planned limit"
    - - "Norse share of scored map names"
      - "Yorkshire 50%, Lincolnshire 34.7%"
      - "Hampshire 1.9%, Wiltshire 1.7%, Sussex 5.7%"
      - "The word list picked up broad regional differences"
    mark:
    - 1
    - 2
    - 5
    caption: "An odds ratio below 1 means lower estimated odds of a Norse word than near villages with English endings. A ratio of 1 means equal odds. The county shares include all village endings."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "J. J. N. Palmer, George Slater and the University of Hull, Hull Domesday Project data via T. Hotham, England in 1086, Drawn (2026), DOI 10.5281/zenodo.24045205. GB1900 map names via GB-STAMP, S. Gadd and World Historical Gazetteer. Natural England, Provisional Agricultural Land Classification. Ordnance Survey, OS Terrain 50. We accessed these sources on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "J. J. N. Palmer, George Slater and the University of Hull, Hull Domesday Project data via T. Hotham, England in 1086, Drawn (2026), DOI 10.5281/zenodo.24045205. GB1900 map names via GB-STAMP, S. Gadd and World Historical Gazetteer. Natural England, Provisional Agricultural Land Classification. Ordnance Survey, OS Terrain 50. We accessed these sources on 2026-12-23."
  release: ""
  license: "Hull Domesday data, CC BY-NC-SA 4.0. GB1900 via GB-STAMP, CC BY 4.0. Natural England Provisional Agricultural Land Classification, Open Government Licence. Ordnance Survey OS Terrain 50, Open Government Licence."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Helhoard’s quotation of Cecily Clark (1992) on Scandinavian village names."
  - "Pages describing work by Cullen, Jones and Parsons (2011) on thorps and soils."
  - "A page describing Boulton’s work (2023) on place names and soils in East Anglia."
  result: "The closest comparison was Clark’s suggestion that sites with purely Scandinavian -by names generally looked less promising than those with English names. We saw Clark’s words only in quotation and read only descriptions of the two books. This brief search cannot establish whether anyone has already compared nearby map names in the same way."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
We expected more Norse words in local names near villages ending in -by. They seemed less common there, but the test missed too many known differences to tell us where Vikings farmed.

## Introduction
A Yorkshire stream might be called a beck or a brook. We counted beck as Norse and brook as English. If Norse speakers farmed around villages such as Selby, did their words survive in nearby place names?

## Methods
We studied villages recorded in Domesday Book in 1086 across Yorkshire, Lincolnshire, the East Midlands and East Anglia. The sample included 482 villages in the -by group, 217 in the -thorpe group and 2,445 with English endings.

We used GB1900 labels from maps made around 1900. We matched each label to the nearest Domesday place within 2.5 km. We tried to exclude labels that repeated village names. We grouped words with similar meanings, including carr and marsh for wet ground and garth and croft for enclosed plots.

The odds of a Norse word are the number of Norse matches divided by the number of English matches. We compared villages within squares 20 km across. We allowed for regional word use, farmland grade, elevation and how uneven the ground was.

Our main control tested whether we could detect a known change. We shuffled village endings within each square. For villages now marked -by, we switched some English matches to Norse ones to simulate a 1.3-fold rise in the odds. We required detection in at least 80% of trials.

## Results
We revised the test twice before looking at the -by result. The first version detected the change in only 12% of trials. The second found a difference even between -ley and other English endings. The final version passed the checks on English endings. It detected the change in only 48% of trials.

Around -by villages the estimated odds were 0.69 times those around neighbours with English endings. The range of plausible values was 0.54 to 0.88. In squares 10 km across, the estimate rose to 0.77. The range of 0.55 to 1.09 included equal odds.

## Discussion
We could have missed a real local difference. After seeing the result, we tried four ways to filter labels. Estimates ranged from 0.68 to 0.77. We also dropped the five squares that pulled the estimate down most. That raised it to 0.82.

A dialect boundary could run through a square. Over roughly 800 years, words like beck may have spread among English speakers. Some names with English endings may have Norse first parts.

A better test would compare dated medieval field names parish by parish, keeping mixed names separate. Charters and English Place-Name Society county surveys could supply those names.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/viking-names/>.
