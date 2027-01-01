---
id: "asjp-word-lists-001"
name: "The ASJP Database, version 21"
batch_count: null
short_description: "Sound clues from other regions gave a mean word matching score of 58.7%, against 50% by chance"
claim: "In a two-choice matching test, sound clues from other regions scored 58.7% across 373 equally weighted language families, against 50% by chance. This candidate result draws on much of the same data that Blasi and colleagues used to report sound preferences in 2016."
claim_type: "confirmation"
kind: "language-link"
topic: "language"
subjects:
- "Spoken languages"
- "Language families"
- "Words (language-related concepts)"
- "Phonology"
- "Databases"
categories:
- "language-comparison"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns sounds and meanings in published ASJP word lists. It involves no physical object."
human_remains: false
exposes_living_people: false
tested_on: "We held out each region in turn. We learned from families with no lists there and tested word pairs in families assigned to that region. The score beat chance in 6 of 6 held-out regions. Across 373 families it averaged 58.7%, with half credit for ties. In separate tests, the clues helped identify 13 of 40 meanings, including “tongue” and “knee”, after allowing for repeated tests. No new reading is claimed."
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
- "ASJP Database v21"
- "doi:10.5281/zenodo.16736409"
summary_rows:
- label: "Word lists"
  value: "ASJP list of 40 basic meanings"
- label: "Matching score"
  value: "58.7% averaged across 373 families, against 50% by chance"
- label: "Regional scores"
  value: "57.6% to 60.8% across six regions"
- label: "Shuffled meanings"
  value: "50.1% on average, at most 51.3% in 20 tries"
- label: "Main weakness"
  value: "The data overlap with the 2016 study. Nearby families can share words, which may make the estimated 95% range of 57.3% to 60.0% too narrow."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/asjp-word-lists-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Matching score (%)"
    unit: "%"
    line: {"at": 50, "label": "Chance"}
    mark: [1]
    rows:
      - "All 373 families"
      - "Mean of 20 shuffles"
      - "Best shuffle"
      - "Africa"
      - "Australia"
      - "North America"
      - "Papua-Pacific"
      - "Eurasia"
      - "South America"
    series:
      - label: "Matching score"
        values: [58.7, 50.1, 51.3, 60.8, 60.8, 59.1, 58, 57.9, 57.6]
  table:
    columns:
    - "Test or comparison"
    - "Matching score"
    rows:
    - - "All 373 families"
      - "58.7%"
    - - "Chance"
      - "50%"
    - - "Mean of 20 shuffles"
      - "50.1%"
    - - "Best shuffle"
      - "51.3%"
    - - "Africa"
      - "60.8%"
    - - "Australia"
      - "60.8%"
    - - "North America"
      - "59.1%"
    - - "Papua-Pacific"
      - "58.0%"
    - - "Eurasia"
      - "57.9%"
    - - "South America"
      - "57.6%"
    mark:
    - 1
    caption: "Each family counted equally. Ties earned half a point. We learned the clues outside each test region. The shuffle scores combine all regions. Some shuffles also met the planned rule for a positive result."
reproduce:
  command: null
  files:
    - path: findings/code/asjp-word-lists-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Søren Wichmann and colleagues (eds.), The ASJP Database, version 21 (2025), CLDF release, doi:10.5281/zenodo.16736409."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Søren Wichmann and colleagues (eds.), The ASJP Database, version 21 (2025), CLDF release, doi:10.5281/zenodo.16736409."
  release: ""
  license: "CC BY 4.0"
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Damián E. Blasi and colleagues (2016), Sound–meaning association biases evidenced across thousands of languages, a comparative study of basic vocabulary in PNAS, doi:10.1073/pnas.1605782113."
  - "Frederic Blum (2025), Over-representation of phonological features in basic vocabulary doesn't replicate when controlling for spatial and phylogenetic effects, a reanalysis of a different study using Lexibank, arXiv 2512.07543."
  result: "Blasi and colleagues came closest. They reported 74 links, including “l” in words for “tongue”. We could test 67. Of those, 61 pointed the same way with an absolute z-score above 1.96. Only 30 pointed the same way in every region. The two analyses share much of the same data, so this is a check of the method. Blum found that most links in a different study faded after accounting for geography and ancestry. The notes record reading these two papers. They do not establish whether anyone had already tried this regional test."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We used sound clues from other regions to match two words to two meanings. The score averaged 58.7% across language families and beat the 50% expected by chance in all six regions.

## Introduction

Imagine hearing two unfamiliar words, one for “tongue” and one for “knee”. Only one has an “l” sound. Which would you pick for “tongue”?

In 2016, Blasi and colleagues reported that “l” was unusually common in words for “tongue”. We asked how well clues like this work together far from where we learned them.

## Methods

We set the main rules before seeing the results. We used ASJP word lists covering 40 basic meanings and skipped words marked as borrowed. We paired different words from the same list with the same pattern of consonants and vowels. We paired body parts with body parts and actions with actions to limit clues from word endings.

We assigned each family to the region with the most lists for that family. For each test region, we learned only from families with no lists there. We counted which sounds occurred unusually often or rarely for each meaning. We added up the clues for both possible matches and chose the higher score. Ties earned half a point.

We averaged scores within each list, then within each family. Each family with at least three pairs counted equally. For the main control, we shuffled meanings among words of the same shape within each list.

To pass, the whole estimated 95% range had to exceed 50%. At least five of the six regions also had to score above 50%.

## Results

Across 373 families, the score was 58.7%. The estimated 95% range was 57.3% to 60.0%. Regional scores ranged from 57.6% to 60.8%. The 20 shuffles averaged 50.1%. Some shuffles also passed the rule. The best shuffle scored 51.3%.

We found “l” in 30% of words for “tongue” and 13% of other words of the same shape in the same list. Tested separately, “eye” scored 48% and “ear” scored 50%.

## Discussion

Much of the material overlaps with the 2016 study. Neighbouring families can share words, so treating them as independent probably makes the range too narrow. Borrowing, baby talk or ease of pronunciation could contribute. The test cannot date the patterns or establish common ancestry.

After seeing the main result, we learned outside the Americas and tested there, then reversed the direction. We also tried families with only one to three lists. Scores stayed above chance. The next check is to repeat the same test with hundreds of meanings from independently collected Lexibank lists.

An AI read the analysis and drafted this account. No specialist checked it.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/sounds-of-things/>.
