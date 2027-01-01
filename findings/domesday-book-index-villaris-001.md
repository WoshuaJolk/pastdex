---
id: "domesday-book-index-villaris-001"
name: "Domesday Book (1086) and Index Villaris (1680)"
batch_count: null
short_description: "English villages with fewer households in 1086 CE were more likely to match Hull’s list of lost villages"
claim: "Among 7,422 English places with at least 10 households in 1086, those with roughly 1.8 times as many households had 0.48 times the adjusted odds of matching Hull’s list of lost villages (99% interval 0.40 to 0.56). This is a candidate confirmation of the long-standing view that smaller villages were more vulnerable to desertion."
claim_type: "confirmation"
kind: "event"
topic: "lives"
subjects:
- "Medieval (European)"
- "English (language)"
- "Surveys (documents)"
- "Directories"
categories:
- "documents"
- "historical-maps"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "The comparison uses published records for groups of English villages and reveals no individual village location."
provenance: "no-object"
provenance_note: "The claim concerns settlement history. It draws on published household estimates, place lists and maps, including Open Domesday and the digital edition of Index Villaris."
human_remains: false
exposes_living_people: false
tested_on: "We held nothing out of the main comparison. A later test held out groups of nearby places in turn. It scored all 7,422 places by risk and reported no count of individual losses explained. For map alignment, we held out 3,756 places. Of these, 723 fell within 700 m of an atlas settlement before alignment and 1,297 after. About 15% of randomly shifted points were that close."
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
- "Zenodo 10660024"
- "Zenodo 17122148"
summary_rows:
- label: "Places studied"
  value: "7,422 with at least 10 households in 1086"
- label: "Matches to Hull’s list"
  value: "661 places"
- label: "10 to 15 households"
  value: "14% matched Hull’s list"
- label: "Over 70 households"
  value: "About 3% matched Hull’s list"
- label: "Main weakness"
  value: "The 923 places that could not be located may have been especially likely to disappear."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/domesday-book-index-villaris-001/comparison.csv", "rows": "row", "value": ["value"], "range": ["low", "high"]}
    x_label: "Odds ratio (1 = equal odds, bars: 99% range)"
    line: {"at": 1, "label": "Equal odds"}
    mark: [1, 2, 3]
    rows:
      - "Hull’s list, 1.8× the households"
      - "Index Villaris, 1.8× the households"
      - "19th-century atlas, 1.8× the households"
      - "Hull’s list, heavy clay"
      - "Index Villaris, heavy clay"
      - "19th-century atlas, heavy clay"
    series:
      - label: "Odds ratio"
        values: [0.48, 0.63, 0.68, 0.8, 1.09, 1.12]
        low: [0.4, 0.57, 0.61, 0.55, 0.82, 0.87]
        high: [0.56, 0.69, 0.74, 1.13, 1.42, 1.44]
  table:
    columns:
    - "Sign of possible loss"
    - "About 1.8× as many households"
    - "Heavy clay vs other soils"
    rows:
    - - "Match to Hull’s list (1968 gazetteer with updates)"
      - "0.48 (0.40 to 0.56)"
      - "0.80 (0.55 to 1.13)"
    - - "No nearby name match in Index Villaris (1680)"
      - "0.63 (0.57 to 0.69)"
      - "1.09 (0.82 to 1.42)"
    - - "No 19th-century hamlet, village or town within 1.2 km in the atlas"
      - "0.68 (0.61 to 0.74)"
      - "1.12 (0.87 to 1.44)"
    mark:
    - 1
    - 2
    - 3
    caption: "The ratios compare odds after allowing for county and the other factors. A value of 1 means equal odds. Parentheses show 99% uncertainty ranges. All three clay ranges include 1. After we moved locations 40 km, about 9% of names still matched Index Villaris."
reproduce:
  command: null
  files:
    - path: findings/code/domesday-book-index-villaris-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Data used on 2026-12-23. Open Domesday place index and household counts by J. J. N. Palmer and team, University of Hull. University of Hull, Beresford’s Lost Villages, Lost Villages map layer based on the 1968 gazetteer by Beresford and Hurst with updates. John Adams, Index Villaris (1680), digital edition by Stephen Gadd and Alexis Litvine, version 2.0.4, Zenodo 10660024. Roberts, Wrathmell and Lowerre, Atlas of Rural Settlement in England. Historic England settlement locations from 19th-century Ordnance Survey maps. British Geological Survey, Soil Parent Material Model, 1 km, V1. AWS open terrain tiles, Terrarium elevation data. Itiner-e Roman roads, Zenodo 17122148."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Data used on 2026-12-23. Open Domesday place index and household counts by J. J. N. Palmer and team, University of Hull. University of Hull, Beresford’s Lost Villages, Lost Villages map layer based on the 1968 gazetteer by Beresford and Hurst with updates. John Adams, Index Villaris (1680), digital edition by Stephen Gadd and Alexis Litvine, version 2.0.4, Zenodo 10660024. Roberts, Wrathmell and Lowerre, Atlas of Rural Settlement in England. Historic England settlement locations from 19th-century Ordnance Survey maps. British Geological Survey, Soil Parent Material Model, 1 km, V1. AWS open terrain tiles, Terrarium elevation data. Itiner-e Roman roads, Zenodo 17122148."
  release: ""
  license: "Open Domesday lists CC BY-NC-SA. Hull’s Lost Villages website lists CC BY-NC-SA 4.0. For the map layer itself, licence not recorded in our notes. For Index Villaris our notes say CC BY 4.0. The edition includes CC BY-SA 4.0. The editors may have reasons we cannot see. We have not contacted them. Atlas settlement locations © Historic England, under its terms for personal and business use. The soil model uses the Open Government Licence. Contains British Geological Survey materials © UKRI. The notes list AWS open terrain tiles as open with attribution. For Itiner-e, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "University of Hull, Beresford’s Lost Villages, page on causes of desertion."
  - "University of Hull, Beresford’s Lost Villages, page on documentary sources."
  result: "Historians already regarded small villages as vulnerable. Hull says plague alone rarely emptied a village. Hull cites Jones (2010) on regional studies that found no clear link with poor soil. The brief search found no national comparison using an independent list of surviving places. The report names only two English pages on Hull’s site. It records no direct check of Jones, print sources or work in other languages. Earlier national studies may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In our sample, 14% of English villages with 10 to 15 households in 1086 CE matched the University of Hull’s list of lost villages. Among those with more than 70 households, about 3% matched.

## Introduction

Historians have long suspected that small villages were vulnerable. Searches for lost villages varied by county. Would the pattern hold in a directory of surviving places?

## Methods

We used Open Domesday estimates for 7,422 places with at least 10 households in 1086. We compared nine factors, including size, soil and distance to a market, while accounting for county differences.

We looked for similar names nearby on Hull’s list. John Adams’s 1680 directory, *Index Villaris*, gave us an independent check for missing names. We also looked in an atlas for a 19th-century hamlet, village or town within 1.2 km, regardless of name. An AI read published place names. No specialist checked its readings.

We changed the plan three times before testing for links. First we revised name matching, excluded tiny farms and added the atlas. Next we aligned the maps, which differed by about a kilometre. The compilers may have reasons we cannot see. We have not contacted them.

Our main control grouped simulated losses in random areas. With 95% uncertainty ranges, the test found too many false links with elevation, distance from Roman roads and the number of neighbours. The control passed with wider 99% ranges. We required a link in the same direction on Hull’s list and in at least one other check.

## Results

Only household count met that rule in the main sample. Smaller places matched Hull’s list more often. Places worth more per household matched the directory and atlas more often. The link between value and Hull’s list was uncertain. Including tiny farms revealed other links. Only size held up across all three checks.

After excluding all 661 matches to Hull’s list, we still found smaller places less often in the directory and atlas.

Of those 661 places, 464 had likely name matches in 1680. In 42 cases the directory listed only a country house.

## Discussion

Size alone cannot tell us why people left. We chose the subgroup and country house checks after seeing the results. The size pattern held in both north and south. Landlords may have cleared villages, or houses may have come later. We had no sheep data.

Editors sometimes divided household totals among places. The 923 places we could not locate may have been especially likely to disappear. Spelling changes can hide matches.

The clearest test would link the 1334 and 1377 tax records for surviving and lost villages to the 1517 enclosure inquiry. Did small villages shrink faster after the plague, or were they easier for landlords to clear?

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/lost-villages/>.
