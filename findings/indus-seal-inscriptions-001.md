---
id: "indus-seal-inscriptions-001"
name: "Indus seal inscriptions"
batch_count: null
short_description: "A test for Indus writing scored 49% on short samples, about as well as guessing"
claim: "With whole families of collections held out in turn, nine sign measures gave 49% balanced accuracy across 18 comparison collections trimmed to the first 3 to 5 signs (chance 50%, shuffling labels by family, p = 0.43). This null result leaves the linguistic status of the Indus seal inscriptions unresolved."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Harappan"
- "Seals (artifacts)"
- "Inscriptions"
- "Cuneiform"
categories:
- "sign-analysis"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns a statistical test on published collections of sign sequences. The Indus sequences came from a volunteer transcription of the ICIT database."
human_remains: false
exposes_living_people: false
tested_on: "No Indus reading was claimed. No Indus words or texts were held out for decipherment, so none were explained. For classification, each of the 18 comparison collections was held out with its entire family in turn, using samples of 120 examples per collection. The 49% score gives equal weight to the two groups."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: comparison
images:
  cutout: "findings/assets/indus-seal-inscriptions-001/example-seal.webp"
  cutout_label: "An example seal. Cleveland Museum of Art 1973.160, CC0"
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers: []
summary_rows:
- label: "Control"
  value: "11 collections of writing and 7 labelled not writing"
- label: "Sample"
  value: "120 examples per collection, first 3 to 5 signs"
- label: "Score"
  value: "49% against 50% for guessing and an 85% pass mark"
- label: "Missed example"
  value: "The test classed Ur III seal inscriptions as badges."
- label: "Main weakness"
  value: "Only 18 collections were tested, and the status of the Pictish symbols is disputed."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/indus-seal-inscriptions-001/comparison.csv", "rows": "row", "value": ["value", "comparison", "comparison_2"]}
    x_label: "Accuracy (%)"
    unit: "%"
    mark: [1]
    rows:
      - "First 3 to 5 signs (main test)"
      - "Last 3 to 5 signs"
      - "No further trimming"
    series:
      - label: "Accuracy"
        values: [49, 53, 63]
      - label: "Chance"
        values: [50, 50, 50]
      - label: "Pass mark"
        values: [85, 85, 85]
  table:
    columns:
    - "Signs used per example"
    - "Accuracy"
    - "Chance"
    - "Pass mark"
    rows:
    - - "First 3 to 5 (main test)"
      - "49%"
      - "50%"
      - "85%"
    - - "Last 3 to 5"
      - "53%"
      - "50%"
      - "85%"
    - - "No further trimming"
      - "63%"
      - "50%"
      - "85%"
    mark:
    - 1
    caption: "Each test drew 120 examples from each of the same 18 comparison collections. Accuracy averages the success rates for writing and badges equally. Some examples were already excerpts."
reproduce:
  command: null
  files:
    - path: findings/code/indus-seal-inscriptions-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Collections used on 2026-12-23 included the public ICIT transcription of Indus inscriptions and the Cuneiform Digital Library Initiative catalogue and texts for Mesopotamian seals and bricks. Other writing came from Linear B word transcriptions, the Chinese Names Corpus (Chinese and Japanese names), Chinese Xinhua idioms, Chinese Poetry (Tang verse) and Latin and Māori Bible texts. The comparison symbols came from Richard Sproat’s collections (totem poles, Pictish stones, weather icons and emoticons), the SCA armorial, Lichess chess openings and The Session tune openings in ABC notation."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Collections used on 2026-12-23 included the public ICIT transcription of Indus inscriptions and the Cuneiform Digital Library Initiative catalogue and texts for Mesopotamian seals and bricks. Other writing came from Linear B word transcriptions, the Chinese Names Corpus (Chinese and Japanese names), Chinese Xinhua idioms, Chinese Poetry (Tang verse) and Latin and Māori Bible texts. The comparison symbols came from Richard Sproat’s collections (totem poles, Pictish stones, weather icons and emoticons), the SCA armorial, Lichess chess openings and The Session tune openings in ABC notation."
  release: ""
  license: "The ICIT transcription repository uses GPL-3.0. For the transcription data themselves, licence not recorded in our notes. Sproat’s collections and the Chinese Names Corpus use Apache 2.0. Chinese Poetry uses MIT. Lichess chess openings use CC0 1.0. The SCA armorial permits private copies and derivatives for personal use and prohibits passing on altered data. For the Cuneiform Digital Library Initiative, Linear B transcriptions, Chinese Xinhua, Latin and Māori Bible texts and The Session, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Richard Sproat (2014), A statistical comparison of written language and nonlinguistic symbol systems. Excerpts and the accompanying symbol collections were checked."
  - "Ashish Nair (2026), How Non-Linguistic Is the Indus Sign System? A Synthetic-Baseline Scorecard. This preprint compares Indus signs with simulated and real symbol systems."
  - "Yadav and colleagues (2010), Statistical analysis of the Indus script using n-grams. Excerpts of this study of recurring sign sequences were checked."
  result: "Sproat came closest. The author found overlap in how predictable signs were in writing and other symbol systems. Other measures scored about 80% on longer texts, and repetition still gave some separation with texts limited to six signs. Rao and colleagues (2009) and Farmer, Sproat and Witzel (2004) were known only through other papers. The search did not cover the full Sproat or Yadav articles, and no wider multilingual search is documented."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A test for writing on Indus seals mistook chess moves for writing and real writing on Mesopotamian seals for badges. Its score of 49% on comparison collections leaves open whether the Indus signs record speech.

## Introduction

The signs beside a one-horned bull on an Indus seal might spell out words or identify an office like a badge. Can sign order tell us which?

Rajesh Rao and colleagues found that one Indus sign helped predict the next about as well as in written languages. Richard Sproat showed that other symbol systems could fall in the same range. We asked whether combining several clues would help.

## Methods

Our main control used 18 comparison collections. We labelled 11 as writing. We called the other seven, including weather symbols and chess openings, badges. We held out a whole family of related collections each time we trained the test. To test Mesopotamian seals, we withheld all writing in the wedge-shaped script called cuneiform, even inscriptions on bricks.

We repeatedly drew 120 examples per collection and kept the first three to five signs so length would give little away. A chess move counted as a sign. We averaged nine measures across samples, including sign repetition and how predictable the next sign was.

The score gave equal weight to success rates for writing and badges. Guessing would score 50%. We required at least 85%. We also shuffled the labels among families. To pass, the test had to match or beat its real score in fewer than 5% of those trials.

## Results

The test scored 49%. About 43% of shuffled trials did as well or better. The test missed writing on seals from Mesopotamia’s Ur III period. Using the last three to five signs raised the score to 53% and changed the verdict on the Indus seals from writing to badges. With no further trimming, the score was 63%.

We therefore cannot rely on either verdict.

## Discussion

With only 18 collections, a disputed label could matter. We counted Pictish stone symbols as badges, though scholars disagree. Short excerpts may hide patterns that other measures could detect in longer texts.

We used a volunteer’s transcription of the Indus signs. It may count variants of a sign separately. The compiler may have reasons for those distinctions that we cannot see. We have not contacted the compiler or the cited authors.

We planned the checks with endings and untrimmed examples in advance. After seeing results, we compared how much cities differed in Mesopotamia and the Indus region. We also compared object types within towns. Neither comparison can settle the question of writing.

The clearest check would be a longer Indus inscription paired with the same message in a language we can read.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/indus-script/>.
