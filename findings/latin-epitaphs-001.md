---
id: "latin-epitaphs-001"
name: "Latin Inscriptions in Space and Time (LIST), v1.2"
batch_count: null
short_description: "Roman tombstones that count the days still show signs of rounding adult ages to multiples of five"
claim: "For ages 23 to 62 in Latin epitaphs, the Duncan-Jones rounding score was 21 (95% range 18 to 25) for 1,678 ages with days and 51 (50 to 53) for 8,912 ages in years alone. This candidate result supports Laes’s observation, though agreement with hand-recorded years fell short of the 97% target at 96.8%."
claim_type: "confirmation"
kind: "technique"
topic: "lives"
subjects:
- "Roman (ancient Italian culture or period)"
- "Latin (language)"
- "Epitaphs"
- "Roman numerals"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "The counts come from published tombstone texts and reveal no grave locations."
provenance: "no-object"
provenance_note: "The claim concerns ages in the published LIST dataset. LIST combines Latin inscription texts from the Heidelberg and Clauss-Slaby collections."
human_remains: false
exposes_living_people: false
tested_on: "No texts were held out. The study counts recorded ages and proposes no new reading."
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
- "Zenodo 10473706"
summary_rows:
- label: "Ages studied"
  value: "23 to 62 years"
- label: "Days included"
  value: "The years appear rounded in about one case in five."
- label: "Years alone"
  value: "About half the ages appear rounded."
- label: "Main weakness"
  value: "Without independent birth and death dates, we cannot tell which ages were accurate."
- label: "Reading check"
  value: "The program matched 96.8% of comparable hand-recorded years. The target was 97%."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/latin-epitaphs-001/comparison.csv", "rows": "row", "value": ["value"], "range": ["low", "high"]}
    x_label: "Rounding score (bars: 95% range)"
    mark: [1, 3]
    rows:
      - "Age down to the day"
      - "Years and months, no days"
      - "Years alone"
      - "“More or less”"
    series:
      - label: "Score"
        values: [21, 27, 51, 66]
        low: [18, 21, 50, 60]
        high: [25, 32, 53, 71]
  table:
    columns:
    - "How age was recorded"
    - "Ages"
    - "Rounding score"
    - "95% range"
    rows:
    - - "Down to the day"
      - "1,678"
      - "21"
      - "18 to 25"
    - - "Years and months, no days"
      - "679"
      - "27"
      - "21 to 32"
    - - "Years alone"
      - "8,912"
      - "51"
      - "50 to 53"
    - - "“More or less”"
      - "441"
      - "66"
      - "60 to 71"
    - - "Modern birth and death dates"
      - "4,902 total"
      - "−2, −1 and +1"
      - "About ±3 around each score"
    mark:
    - 1
    - 3
    caption: "Ages 23 to 62. Some inscriptions give several ages. If ages are evenly spread, 20% end in 0 or 5 and the score is 0. A smaller share gives a negative score. If all end in 0 or 5, the score is 100. The Wikidata scores follow birth years 1880, 1900 and 1915 in that order."
reproduce:
  command: null
  files:
    - path: findings/code/latin-epitaphs-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Latin Inscriptions in Space and Time (LIST) v1.2, Zenodo 10473706. It includes texts from Heidelberg (EDH) and Clauss-Slaby (EDCS) and hand-recorded ages from Heidelberg. The control used Wikidata birth and death dates on 2026-12-23 for people born in 1880, 1900 and 1915."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Latin Inscriptions in Space and Time (LIST) v1.2, Zenodo 10473706. It includes texts from Heidelberg (EDH) and Clauss-Slaby (EDCS) and hand-recorded ages from Heidelberg. The control used Wikidata birth and death dates on 2026-12-23 for people born in 1880, 1900 and 1915."
  release: ""
  license: "LIST v1.2 is licensed under CC BY 4.0. For EDH and EDCS separately, licence not recorded in our notes. Wikidata data are CC0 1.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "R. P. Duncan-Jones, Age-rounding, Illiteracy and Social Differentiation in the Roman Empire, Chiron 7 (1977). This study compares rounding by region, sex and rank."
  - "Christian Laes, Latin Inscriptions and the Life Course. Regio III (Bruttium and Lucania) as a Test Case, Arctos 46 (2012). This study compares ages and day counts in southern Italian inscriptions."
  result: "W. Levison and A. Mocsy studied age rounding before Duncan-Jones. Christian Laes came closest in 2012. That study found round years alongside day counts in southern Italy. The limited search found no earlier estimate across the Roman Empire for ages given to the day. We did not read W. Scheidel’s Digit Preference in Age Records from Roman Egypt (1996) or Mediterranean Timescapes by Ray Laurence and F. Trifilò in full. Either may give a similar estimate. The search languages were not recorded."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Some Roman tombstones give a person’s age down to the day. For adults aged 23 to 62 on these stones, we estimate that someone rounded the years to a multiple of five in about one case in five.

## Introduction

Christian Laes found that epitaphs in southern Italy often paired round years with day counts. The author suggested that people might remember birthdays but lose track of years. How common were round years in a larger sample?

## Methods

An AI used a program to read ages from published Latin inscriptions in LIST. No specialist checked these readings. We counted identical texts from the same place once. We analysed ages marked “more or less” separately.

Of the ages from 23 to 32, only 25 and 30 end in 0 or 5. If deaths were evenly spread, these ages would account for 20%. We averaged the shares across ten-year groups from 23 to 62, giving each group equal weight. The Duncan-Jones score is zero at 20% and reaches 100 when every age ends in 0 or 5.

Our main control used ages calculated from modern birth and death dates in Wikidata. We also tested simulated ages. We left some lists unchanged and rounded 20% or 50% of the ages in others.

## Results

Where stones gave days, 25% of ages from 23 to 32 ended in 0 or 5. The share rose to 37% at 33 to 42 and 44% at 43 to 52. It fell slightly at 53 to 62, a group with just 153 ages.

The 1,678 ages with days scored 21 (95% range 18 to 25). The 8,912 ages in years alone scored 51 (50 to 53). Modern scores were near zero. The estimates for simulated ages came close to the shares we rounded.

## Discussion

We compared cases where the program and Heidelberg each gave one age. The program matched the hand-recorded years in 96.8% of cases. We went ahead despite missing our 97% target. In most disagreements we examined, Heidelberg and Clauss-Slaby gave different numbers for the same stone. The editors may have reasons we cannot see. We have not contacted the authors or editors.

We ran about 40 follow-up checks. We chose many after seeing the main result. One compared Roman numerals of equal length. Where stones gave days, 35 outnumbered 31, but 55 barely outnumbered 51. Carvers may have preferred shorter numerals.

Day counts also show signs of rounding. Among counts from 1 to 29, 30% were multiples of five, against 17% if evenly spread. Families who paid for these stones may have differed from other Romans. We cannot tell how many knew their age. Someone might round a known age or be wrong without rounding. To check individual ages, we would need independent birth and death dates for the same people.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/roman-ages/>.
