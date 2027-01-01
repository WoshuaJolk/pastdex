---
id: "rigveda-hymns-001"
name: "Rigveda"
batch_count: null
short_description: "Partly repeated lines help match Rigveda hymns to poets’ traditional families"
claim: "Using rare word pairs in Rigveda hymns outside each family’s home book, we ranked the traditional family first for 12 of 28 poets or groups (about four expected by chance). The planned test of mean similarity supported this candidate link (p = 0.0017), but the result was inconclusive without partly repeated lines."
claim_type: "new discovery"
kind: "same-maker"
topic: "language"
subjects:
- "Vedic (culture or period)"
- "Sanskrit (language)"
- "Vedas"
- "Hymns"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "This comparison uses the Rigveda text in VedaWeb and poet credits in Sanskrit Wikisource hymn headings. It concerns wording across published texts."
human_remains: false
exposes_living_people: false
tested_on: "We held out 116 hymns or hymn sections from Books 1, 8, 9 and 10, all outside the relevant family’s home book. We combined the scores by poet or group. The traditional family ranked first for 12 of 28, including 7 of the 19 with no hymn in their home book. We claim no new reading."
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
- "Rigveda Books 2 to 8"
- "Rigveda 1.70.5"
- "Rigveda 7.10.5"
summary_rows:
- label: "Closest family match"
  value: "12 of 28 poets or groups, against about four by chance"
- label: "No hymn in the home book"
  value: "7 of 19 matched their traditional family most closely"
- label: "Control on 418 hymns"
  value: "Holding out hymns by the gods they address gave 35% accuracy, averaged across families, against 17% with shuffled labels."
- label: "Without partly repeated lines"
  value: "The mean similarity test was inconclusive in both checks (p = 0.10 to 0.11)."
- label: "Shuffling within metre"
  value: "Shuffling names among poets with similar rhythms weakened the result (p = 0.040 overall and p = 0.13 for the 19 with no hymn in their home book)."
- label: "Main weakness"
  value: "The index compilers may have used the same phrases to assign poets to families."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/rigveda-hymns-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Poets or groups"
    line: {"at": 4, "label": "Expected by guessing"}
    mark: [1]
    rows:
      - "Own family ranked 1st (closest)"
      - "2nd"
      - "3rd"
      - "4th"
      - "5th"
      - "6th"
      - "7th (least similar)"
    series:
      - label: "Found"
        values: [12, 6, 2, 2, 2, 3, 1]
  table:
    columns:
    - "Traditional family’s rank"
    - "Poets or groups"
    - "Expected by blind guessing"
    rows:
    - - "1st (closest)"
      - "12"
      - "4"
    - - "2nd"
      - "6"
      - "4"
    - - "3rd"
      - "2"
      - "4"
    - - "4th"
      - "2"
      - "4"
    - - "5th"
      - "2"
      - "4"
    - - "6th"
      - "3"
      - "4"
    - - "7th (least similar)"
      - "1"
      - "4"
    mark:
    - 1
    caption: "We ranked seven families by shared phrases in VedaWeb. We inferred family ties from Sanskrit Wikisource credits. Each poet or group counts once. The planned test measured average similarity. It was inconclusive after we removed partly repeated lines."
reproduce:
  command: null
  files:
    - path: findings/code/rigveda-hymns-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "VedaWeb Rigveda edition (2020), accessed 2026-12-23. We used University of Zurich word annotations, metrical text, hymn addressees and verse classifications. Poet credits came from the December 2026 Sanskrit Wikisource dump."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "VedaWeb Rigveda edition (2020), accessed 2026-12-23. We used University of Zurich word annotations, metrical text, hymn addressees and verse classifications. Poet credits came from the December 2026 Sanskrit Wikisource dump."
  release: ""
  license: "VedaWeb components carry CC BY 4.0 or CC BY-NC-SA 4.0 depending on the source. Sanskrit Wikisource carries CC BY-SA 4.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Four web searches for earlier tests of Rigveda poets’ family ties outside their home books."
  - "Hellwig, Scarlata and Widmer (2021), JAOS 141, on sound and ending variants across Rigveda books. Only the abstract was read."
  result: "The searches found no earlier test of family ties outside the home books. The closest study was by Hellwig, Scarlata and Widmer. They found little variation in sounds and word endings across most books after accounting for rhythm and content. We could not read the Heidelberg EJVS article or the WSC2025 PDF. A ZORA request timed out. The search languages were not recorded. Priority remains uncertain."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

For 12 of 28 Rigveda poets or groups, the closest match in phrasing was their traditional family, against about four expected by chance. Once we removed partly repeated lines, the link was too weak to distinguish from chance.

## Introduction

The Rigveda has ten books of Sanskrit hymns. We treated Books 2 through 8 as home books for seven families of poets. Did their phrasing carry over into other books?

Consider a line in Rigveda 1.70.5, credited to Parasara. In simplified spelling it has *agnih* where 7.10.5 has *abhavat*. The other words match. Tradition calls Parasara a grandson of Vasistha, whose family is linked to Book 7. We picked this example by eye.

## Methods

A later index names the poets. An AI read the credits in Sanskrit Wikisource headings and inferred family ties. No specialist checked this work.

In VedaWeb’s text we reduced words to dictionary forms, removed repeated lines and filtered out names. In the home books we also skipped verses that Oldenberg or Grassmann considered late.

To control for subject matter, we grouped hymns by the gods they address. We used the other groups to predict the book of each hymn in the group we held out. Of four methods, rare word pairs worked best. We chose that method before testing the outside hymns.

We ranked families by shared pairs of nearby words. We adjusted for collection size and phrasing common in the outside book. Our planned test averaged the traditional family’s score, counting each poet or group once. We then shuffled family names among them 20,000 times.

## Results

In the control on 418 hymns, accuracy averaged 35% across families, against 17% with shuffled labels. The method also beat chance when we held out one poet at a time in Books 5 and 8.

The traditional family ranked first for 12 of 28 poets or groups, including seven of the 19 with no hymn in their home book. Shuffles rarely matched or exceeded the observed average score (p = 0.0017 overall and p = 0.015 for the 19).

## Discussion

After seeing the results, we cut lines sharing three consecutive words with another hymn. The link became inconclusive. Control accuracy fell below our planned minimum. Cutting a similar share at random preserved the link in all 12 trials.

Shuffling names only among poets with similar rhythms gave an inconclusive result for the 19. No individual match held up after accounting for the number of tests.

Shared phrases cannot establish kinship or authorship. Poets could borrow phrases or learn them from a teacher. The index compilers may have used those same phrases to assign families. A fresh test could use poets who name their family in a hymn, hiding the names before scoring.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/rigveda-families/>.
