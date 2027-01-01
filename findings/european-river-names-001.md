---
id: "european-river-names-001"
name: "European river names in OpenStreetMap"
batch_count: null
short_description: "Random word beginnings showed much the same preference for long European rivers as six proposed roots"
claim: "Across seven European regions, the adjusted match rate for six proposed Old European roots was 2.19 times as high for long rivers as for short streams. The median ratio for 5,000 random lists was 2.17, a null result for this exploratory spelling test."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "European"
- "Toponymy"
- "Historical linguistics"
- "Slavic (language)"
- "Databases"
categories:
- "text-analysis"
- "language-comparison"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "This study of published names involves no physical object. It uses OpenStreetMap waterways and GeoNames stream and settlement names."
human_remains: false
exposes_living_people: false
tested_on: "We held out no names for the exploratory comparison by length. We counted spelling matches only. We claim no readings or word origins."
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
identifiers: []
summary_rows:
- label: "Proposed roots"
  value: "al, alb, drav, kar, sal, var"
- label: "Short streams"
  value: "332 matches in 69,080 names"
- label: "Long rivers"
  value: "26 matches in 2,513 names"
- label: "Chance comparison"
  value: "Nearly half the random lists equalled or exceeded the proposed roots’ ratio."
- label: "Main weakness"
  value: "Counting word beginnings also missed a known Slavic presence in eastern Germany."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/european-river-names-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Rate on long rivers ÷ rate on short rivers"
    mark: [1]
    rows:
      - "Six proposed Old European roots"
      - "Median of 5,000 random lists"
    series:
      - label: "Ratio"
        values: [2.19, 2.17]
  table:
    columns:
    - "Word beginnings"
    - "Long rate ÷ short rate"
    rows:
    - - "Six proposed Old European roots"
      - "2.19"
    - - "Median of 5,000 random lists"
      - "2.17"
    mark:
    - 1
    - 2
    caption: "For each list, we divided the match rate for long rivers by the rate for short streams in OpenStreetMap. We added half a match to each group before calculating rates to avoid division by zero. Random lists kept the same vowel and consonant patterns and ending rules."
reproduce:
  command: null
  files:
    - path: findings/code/european-river-names-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "© OpenStreetMap contributors, named waterways from Geofabrik extracts dated 2026-12-23. GeoNames, stream and settlement names used on 2026-12-23. German Wikipedia contributors, Alteuropäische Hydronymie, consulted on 2026-12-23 for the roots and endings."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "© OpenStreetMap contributors, named waterways from Geofabrik extracts dated 2026-12-23. GeoNames, stream and settlement names used on 2026-12-23. German Wikipedia contributors, Alteuropäische Hydronymie, consulted on 2026-12-23 for the roots and endings."
  release: ""
  license: "OpenStreetMap (ODbL). GeoNames (CC BY 4.0). German Wikipedia (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Carsten Peust (2015), How Old Are the River Names of Europe? A Glottochronological Approach, Linguistik online 70. We read the full study."
  - "English Wikipedia articles on river names and language history (Old European hydronymy, Vasconic substrate hypothesis and Hydronym)."
  - "German Wikipedia article Alteuropäische Hydronymie, a summary of Hans Krahe’s proposal."
  - "Search summary of Jacob King’s 2008 Edinburgh doctoral thesis, Analytical Tools for Toponymy: Their Application to Scottish Hydronymy."
  result: "The closest work we found was King’s. A search summary says King compared watercourse size with the language of names in Scotland. We could not open the thesis. Peust found Greek or Latin records for 92 large European rivers. King estimated that 87% of those names survived for 2,000 years. Our limited search found no earlier comparison across countries or test of Krahe’s proposal with random roots. Either may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Six word beginnings proposed as traces of a lost language matched the names of long European rivers about twice as often as those of short streams. Random beginnings typically gave much the same result.

## Introduction

Hans Krahe proposed that many European river names came from a shared language he called Old European. According to a thesis summary, Jacob King studied how Scottish river names relate to river size. If long rivers keep older names, might they preserve more traces of Old European?

## Methods

We chose this comparison after seeing earlier results. We used modern OpenStreetMap names from England, Wales, Germany, France, Poland, Czechia and Spain. We removed common words such as “river” and kept single words of 3 to 14 letters. For each spelling in a region, we counted only the longest waterway.

A root is the basic part of a word. A German Wikipedia summary of Krahe’s work lists *al*, *alb*, *drav*, *kar*, *sal* and *var*. Our rule required a root followed by an allowed ending. We counted doubled letters once, so *Saale* became *Sale* and matched *sal* plus *e*.

Our main control used 5,000 random lists of six beginnings from European waterway names. We kept the vowel and consonant patterns and the ending rules.

## Results

Among streams at least 1 km but under 10 km long, 332 of 69,080 names matched. For waterways recorded at 30 km or more, 26 of 2,513 names matched. We added half a match to each count to avoid division by zero. The adjusted match rate for long rivers was 2.19 times that for short streams. The middle ratio for random lists was 2.17. Nearly half reached or exceeded 2.19.

We expected Europe to have the highest ratio in a separate GeoNames test. The match rate for stream names was 1.31 times that for settlement names in Europe. Southeast Asia had a higher ratio of 1.44.

## Discussion

A later check found that long rivers tend to have shorter names. That leaves fewer letters to break the ending rule.

Counting beginnings also missed a known Slavic presence in eastern Germany. Six beginnings common in Polish and Czech stream names matched just one of 593 eastern names and three of 1,278 western names. A test of letter patterns failed at first. It passed on fresh data after we excluded names ending in common German words for waterways.

The length comparison can neither identify nor rule out Old European. Krahe may have had reasons for grouping names that our simplified rule misses. We have not contacted the authors or Wikipedia contributors. An AI read the sources. No specialist checked its work.

The next test should repeat the random comparison on the earliest recorded spellings, with rules fixed in advance.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/river-names/>.
