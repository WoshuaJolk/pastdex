---
id: "smith-and-the-devil-001"
name: "The Smith and the Devil (ATU 330)"
batch_count: null
short_description: "We could not tell whether the smith’s bargain with the Devil dates to the Bronze Age"
claim: "Our simplified test could not establish whether Proto-Indo-European speakers knew ATU 330 (candidate null result, estimates of 0.50 to 0.59). Without the neighbour check, 2 of 275 recorded tales reached the published 87% estimate for the smith, compared with about 4 per run in 56 simulations without inheritance."
claim_type: "null-result"
kind: "null-result"
topic: "ideas"
subjects:
- "Folk tales"
- "Indo-European (culture)"
categories:
- "text-analysis"
- "language-comparison"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We studied the history of a story using published tables of which tales collectors recorded in each community."
human_remains: false
exposes_living_people: false
tested_on: "We held nothing out. We used all 275 recorded tales and tested the method on invented tales as a control."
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
- "ATU 330"
summary_rows:
- label: "Records"
  value: "275 tales in 50 communities"
- label: "Published benchmark"
  value: "87% chance that Proto-Indo-European speakers knew the tale"
- label: "Our estimate for the smith"
  value: "0.50 to 0.59 as we varied how often communities could gain or lose a tale."
- label: "Control"
  value: "In all 56 runs without inheritance, at least one invented tale reached 87%."
- label: "Main weakness"
  value: "We used one language tree and skipped the authors’ check for borrowing between neighbours in this comparison."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/smith-and-the-devil-001/comparison.csv", "rows": "row", "value": ["value", "comparison"], "range": ["low", "high"]}
    x_label: "Tales per run (bars: range over 56 runs)"
    rows:
      - "Clustered on the tree"
      - "Clustered and at least 50%"
      - "Clustered and at least 87%"
    series:
      - label: "Invented tales, mean"
        values: [54, 21, 4]
        low: [32, 12, 1]
        high: [82, 31, 8]
      - label: "Recorded tales"
        values: [97, 20, 2]
  table:
    columns:
    - "Test"
    - "Recorded tales"
    - "Invented tales, mean per run"
    - "Range over 56 runs"
    rows:
    - - "Clustered on the tree"
      - "97"
      - "54"
      - "32 to 82"
    - - "Clustered and at least 50%"
      - "20"
      - "21"
      - "12 to 31"
    - - "Clustered and at least 87%"
      - "2"
      - "4"
      - "1 to 8"
    mark:
    - 1
    - 3
    caption: "Each set began with 275 tales. The percentages give the estimated chance that Proto-Indo-European speakers knew a tale. Both thresholds apply only to tales that clustered on the tree. We skipped the neighbour check for both recorded and invented tales. The means are rounded."
reproduce:
  command: null
  files:
    - path: findings/code/smith-and-the-devil-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Sara Graça da Silva and Jamshid J. Tehrani (2016), Comparative phylogenetic analyses uncover the ancient roots of Indo-European folktales, article and supplementary tables. Bouckaert et al. (2012), Indo-European language tree from Phlorest. The separate worldwide comparison used a copy of Yuri Berezkin and E. Duvakin’s catalogue of mythological motifs on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Sara Graça da Silva and Jamshid J. Tehrani (2016), Comparative phylogenetic analyses uncover the ancient roots of Indo-European folktales, article and supplementary tables. Bouckaert et al. (2012), Indo-European language tree from Phlorest. The separate worldwide comparison used a copy of Yuri Berezkin and E. Duvakin’s catalogue of mythological motifs on 2026-12-23."
  release: ""
  license: "Da Silva and Tehrani’s tables carry a CC BY licence. Bouckaert et al.’s tree from Phlorest (licence not recorded in our notes). Berezkin and Duvakin’s catalogue copy (licence not recorded in our notes). We report only derived results."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Da Silva and Tehrani (2016), article and supplementary tables on the ancestry of Indo-European folktales."
  - "Ross et al. (2013), study of population structure and the geography of a European folktale, search summary only."
  - "Bortolini et al. (2017), study of folktale diffusion using genomic data, search summary only."
  - "d’Huy et al. (2017), paper on bias in datasets used to study how folktales spread."
  - "Kim et al. (2024), study of the regional grouping of mythological traditions worldwide, abstract and introduction only."
  result: "Da Silva and Tehrani studied the smith’s tale and checked for borrowing between neighbours. They estimated an 87% chance that Proto-Indo-European speakers knew it. The short search found no earlier worldwide comparison of distant language relatives with local neighbours that accounted for collecting effort. It left open whether anyone had run the same simulations. The notes do not specify search languages or coverage of print sources."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Our simplified test could not establish whether “The Smith and the Devil” dates to the Bronze Age. Even tales we invented could look that old.

## Introduction

A blacksmith promises the Devil his soul for the power to weld anything to anything. Then he welds the Devil to a tree. Versions of the bargain appear from India to Scandinavia.

In 2016, Sara Graça da Silva and Jamshid J. Tehrani asked whether speakers of Proto-Indo-European knew this tale. This language is the ancestor of all Indo-European languages. One analysis put the chance close to even. Another put it at 87%.

Communities can pass down tales as their languages grow apart. Speakers of related languages also tend to live near each other and can swap stories.

## Methods

We used the authors’ records of 275 tales in 50 communities. We looked for tales that clustered on the language family tree more than chance would suggest. For each of those tales, we estimated the chance that speakers at the root knew it.

We planned the control in advance. We ran 56 simulations with invented tales and no inheritance. Nearby communities were more likely to share a tale. We allowed for differences in how many stories collectors recorded.

For the table, we limited the rates of gaining and losing a tale to 0.1 each per 1,000 years. The authors checked whether inheritance explained patterns better than borrowing from neighbours. We skipped that step for both sets of tales.

## Results

We found 97 recorded tales clustered on the tree. The authors found 100. The simulations gave 32 to 82 per run.

Only 2 of the 97 reached 87%. Every simulation had at least one such tale, with about 4 per run on average. The smith’s estimate ranged from 0.50 to 0.59 as we varied the rate limit. At high limits, estimates tended towards 50%.

## Discussion

The extra clustering could reflect inheritance. Our simulations may also miss barriers to travel. Beyond 3,000 km, sharing fell more sharply in the real records.

We used one tree to trace tales back in time. The authors used 1,000. In a separate test, our quicker version of their neighbour check favoured inheritance for fewer tales. The authors may have reasons for their choices that we missed. We have not contacted them.

In a separate worldwide comparison, our first test picked out story details common across whole continents. We designed a stricter test after seeing that result. It found no clear examples. It missed nearly every invented detail even when all were inherited.

AI read the sources and drafted this entry. No specialist has checked it. The next test is to run the full 2016 method on the invented tales and count how many still reach 87%.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/folktale-roots/>.
