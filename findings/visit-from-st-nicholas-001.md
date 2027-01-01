---
id: "visit-from-st-nicholas-001"
name: "A Visit from St. Nicholas (Troy Sentinel, 1823)"
batch_count: null
short_description: "Lexical stylometry favors Henry Livingston Jr. over Clement Clarke Moore, but open-set tests verify neither"
claim: "In a two-author comparison across 63 undisputed poems (31 Moore, 32 Livingston), lexical stylometry places the 1823 A Visit from St. Nicholas closer to Henry Livingston Jr. (Cosine Delta 300 MFW margin 0.31, LOPO 88.9%; char n-gram SVM 0.72, LOPO 96.8%). However, open-set General Impostors testing rejects both authors (impostors win 66.8% of 1,000 trials, Livingston 33.2%, Moore 0%), prosody alone favors Moore (Livingston score 0.36), and permutation p-values vary from 0.010 to 0.210 (primary 300 MFW p = 0.072), leaving authorship unresolved."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "American English (language)"
- "Poems"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns the wording and meter of the 1823 Troy Sentinel text of A Visit from St. Nicholas compared with Clement Clarke Moore's 1844 printed Poems, manuscript transcriptions of Henry Livingston Jr., and 26 poems by 10 19th-century contemporaries."
human_remains: false
exposes_living_people: false
tested_on: "We claim no attribution. We ran leave-one-poem-out cross-validation on 63 undisputed poems (31 by Clement Clarke Moore, 32 by Henry Livingston Jr.) and 1,000 open-set General Impostors trials against 26 poems by 10 19th-century contemporaries. Head-to-head lexical accuracy reached 88.9% to 96.8%, but open-set recall for Livingston was 46.9% and neither author passed open-set verification on the disputed 545-word poem."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-24"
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
- "Troy Sentinel, 23 December 1823 (A Visit from St. Nicholas)"
- "Clement C. Moore, Poems (New York: Bartlett & Welford, 1844)"
summary_rows:
- label: "Disputed text"
  value: "545 words, 56 lines (Troy Sentinel, 1823 CE)"
- label: "Head-to-head lexical tests"
  value: "Favor Livingston (Cosine Delta LOPO 88.9%, SVM LOPO 96.8%)"
- label: "Open-set impostors (1,000 trials)"
  value: "Impostors 66.8%, Livingston 33.2%, Moore 0% (neither verified)"
- label: "Prosody and meter only"
  value: "Favors Moore (Livingston score 0.36, LOPO 85.7%)"
- label: "Permutation test (5,000 draws)"
  value: "p = 0.072 at 300 MFW (range 0.010 to 0.210 across 100-500 MFW)"
- label: "Specialist review"
  value: "None yet (3-agent cross-lab AI audit completed)"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/visit-from-st-nicholas-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Known poems assigned correctly (%)"
    unit: "%"
    rows:
      - "Cosine Delta: points to Livingston"
      - "Character n-grams: points to Livingston"
      - "Prosody and meter: points to Moore"
    series:
      - label: "Correct"
        values: [88.9, 96.8, 85.7]
  table:
    columns:
    - "Test family"
    - "Known-poem LOPO"
    - "1823 poem result"
    - "Interpretation"
    rows:
    - - "Cosine Delta (300 MFW)"
      - "88.9% (56 of 63)"
      - "Livingston (margin 0.31)"
      - "Closed-set lexical lean"
    - - "Character n-gram SVM"
      - "96.8% (61 of 63)"
      - "Livingston (score 0.72)"
      - "Survives OCR spacing cleanup"
    - - "Prosody and meter only"
      - "85.7% (54 of 63)"
      - "Moore (Liv score 0.36)"
      - "Contradicts lexical tests"
    - - "General Impostors (1,000 trials)"
      - "88.9% head-to-head"
      - "Impostors 66.8%, Liv 33.2%, Moore 0%"
      - "Neither author verified"
    - - "Permutation null (300 MFW)"
      - "5,000 label shuffles"
      - "p = 0.072 (z = 1.81)"
      - "Sensitive to vocab size (0.010-0.210)"
    mark:
    - 3
    - 4
    - 5
    caption: "Leave-one-poem-out (LOPO) accuracy covers 31 Moore and 32 Livingston poems. Open-set General Impostors tests against 26 poems by 10 19th-century contemporaries (all deceased before 1895) reject both candidates."
reproduce:
  command: null
  files:
    - path: findings/code/visit-from-st-nicholas-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "1823 Troy Sentinel text of A Visit from St. Nicholas (545 words); 31 poems (21,258 words) from Clement C. Moore, Poems (New York: Bartlett & Welford, 1844, Archive.org poemsmoor00moorrich, excluding the disputed poem); 32 poems (6,398 words) from Henry Livingston Jr. manuscript transcriptions (henrylivingston.com, 1775-1788); 26 impostor poems (11,844 words) by 10 19th-century poets from Wikisource."
credit:
  observed_by: "Archive.org (Moore 1844), henrylivingston.com transcriptions, and Wikisource"
  measured_by: "AI agents (Claude and GPT-6.3), directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents"
data:
  source: "Archive.org (Clement C. Moore, Poems, 1844), henrylivingston.com (Henry Livingston Jr. manuscript transcriptions), and Wikisource (1823 Troy Sentinel text and 26 poems by 10 19th-century poets)."
  release: ""
  license: "Underlying 18th- and 19th-century poems are public domain; Wikisource texts are CC BY-SA 4.0; henrylivingston.com transcriptions have no explicit open license recorded and are not redistributed here."
  usage_rules: "Only summary metrics from our audit are published here. Source texts keep their own terms."
known_check:
  date: "2026-12-24"
  sources:
  - "Don Foster, Author Unknown (2000), arguing for Henry Livingston Jr. on lexical and metrical grounds."
  - "MacDonald P. Jackson, Who Wrote 'The Night Before Christmas'? (2016), analyzing phoneme and lexical patterns for Livingston."
  - "Stephen Nissenbaum (1996) and Seth Kaller, documenting Clement Clarke Moore's 1844 claim and manuscript witnesses."
  result: "Previous studies argued for Livingston or Moore using closed two-author comparisons or qualitative evidence. Our audit tests whether the lexical preference for Livingston survives open-set impostor verification, permutation testing across vocabulary sizes, OCR cleanup, and meter-only controls. Search was limited to English-language secondary literature."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In a two-author comparison, most word and character stylometry tests place the 1823 poem *A Visit from St. Nicholas* closer to Henry Livingston Jr. than to Clement Clarke Moore. When tested against contemporary impostor poets and pure meter, however, neither author is verified and authorship remains unresolved.

## Introduction

*A Visit from St. Nicholas* ("'Twas the night before Christmas") first appeared anonymously in the *Troy Sentinel* on 23 December 1823. Clement Clarke Moore included it in his 1844 *Poems*, while descendants of Henry Livingston Jr. and later stylometrists (Don Foster, MacDonald P. Jackson) attributed it to Livingston. We tested whether modern computational stylometry can settle the dispute when strict negative controls and open-set verification are enforced.

## Methods

We assembled 31 undisputed poems by Moore (21,258 words from his 1844 *Poems* on Archive.org, excluding the disputed poem), 32 poems by Livingston (6,398 words from manuscript transcriptions dated 1775 to 1788), and 26 impostor poems (11,844 words) by 10 19th-century contemporaries from Wikisource. Every poet in the corpus died in the 19th century. We evaluated five test families using strict leave-one-poem-out (LOPO) cross-validation with fold-specific vocabularies: Cosine Delta (100 to 500 most frequent words), character n-gram SVM and logistic regression (after cleaning OCR spacing artifacts), meter and prosody features, 1,000-trial General Impostors open-set verification, and 5,000-draw label-permutation tests.

## Results

In closed head-to-head tests, lexical models consistently leaned toward Livingston: Cosine Delta at 300 most frequent words favored Livingston by a 0.31 margin (LOPO accuracy 88.9%, 56 of 63 poems), and character n-gram SVM gave Livingston a 0.72 score (LOPO 96.8%, 61 of 63). Removing 733 OCR spacing artifacts in Moore's text did not reverse the SVM lean.

Three controls undercut any attribution claim. First, in 1,000 open-set General Impostors trials on the 545-word poem, impostors won 66.8% of trials, Livingston 33.2%, and Moore 0% (Livingston open-set recall on known poems was only 46.9%). Second, meter and prosody alone favored Moore (Livingston score 0.36, LOPO 85.7%), and Moore's *The Pig and the Rooster* ranked as the single closest individual poem once a wrapped couplet line was rejoined. Third, two-sided permutation p-values for the Cosine Delta margin depended on vocabulary size: 0.210 (100 words), 0.030 (200 words), 0.072 (primary 300 words), and 0.010 (500 words).

## Discussion

Author identity in this corpus is confounded with historical period and textual source: Livingston's texts come from 1775 to 1788 manuscript transcriptions, while Moore's come from an 1844 printed edition. Length matching is also incomplete because only one Livingston poem reaches 545 words, and genre stress-testing (Moore's light verse vs Livingston's non-light verse) dropped accuracy near chance (0.51). A decisive stylometric test would require newly transcribed, period-matched light verse by both authors from the 1810s to 1820s, alongside archival provenance evidence.

AI agents (Claude and GPT-6.3) ran the stylometry and a three-agent cross-lab adversarial review under Ricardo Pinho's direction. No human literary historian has reviewed this entry yet.
