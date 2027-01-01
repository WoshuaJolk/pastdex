---
id: "voynich-manuscript-001"
name: "Voynich Manuscript (Beinecke MS 408)"
batch_count: null
short_description: "A test of Voynich writing could not reliably tell unfamiliar ciphers from nonsense"
claim: "Three-way balanced accuracy on 1,000-word comparison passages fell from 95% with familiar methods to 71% with held-out methods, below the preset 80% threshold. The test gave no reliable verdict on cipher versus nonsense in the Voynich manuscript, and its preference shifted when we grouped signs differently."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Late Medieval"
- "Scripts (writing)"
- "Codices (bound manuscripts)"
categories:
- "text-analysis"
- "sign-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns patterns in comparison texts and in the running paragraphs of Zandbergen and Landini’s Voynich transcription, version 3b. It uses no physical features of the book."
human_remains: false
exposes_living_people: false
tested_on: "We held out 529 comparison passages of 1,000 words each. These included Arabic and French texts, four kinds of cipher and four ways to make nonsense. The test correctly classified 389 passages. It got 207 of 209 ordinary language passages right, 91 of 160 cipher passages and 91 of 160 nonsense passages. We claim no reading. None of the six Voynich page groups had a known answer to score."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: comparison
images:
  cutout: "findings/assets/voynich-manuscript-001/page-34r.webp"
  cutout_label: "Page 34r. Beinecke Library, Yale"
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "Yale University, Beinecke Rare Book & Manuscript Library, MS 408"
summary_rows:
- label: "Question"
  value: "Can word and letter patterns distinguish a cipher from nonsense?"
- label: "Unfamiliar methods"
  value: "Balanced accuracy was 71%. The pass mark was 80%."
- label: "Where the test failed"
  value: "It identified 57% of cipher passages and 57% of nonsense passages. Each category needed 60%."
- label: "Main weakness"
  value: "We wrote most of the rules for making examples. Two rules we held out resembled ones used in training."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/voynich-manuscript-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Balanced accuracy (%)"
    unit: "%"
    mark: [1, 2]
    rows:
      - "Familiar methods"
      - "Unfamiliar methods"
      - "Same unfamiliar passages, labels shuffled"
    series:
      - label: "Accuracy"
        values: [95, 71, 35]
  table:
    columns:
    - "Test passages"
    - "Training labels"
    - "Balanced accuracy"
    rows:
    - - "Familiar methods"
      - "Correct"
      - "95%"
    - - "Unfamiliar methods"
      - "Correct"
      - "71%"
    - - "Same unfamiliar passages"
      - "Shuffled"
      - "35%"
    mark:
    - 1
    - 2
    caption: "The test sorted 1,000-word comparison passages with known answers. Balanced accuracy gives equal weight to ordinary language, cipher and nonsense. We set the pass mark at 80% in advance. Shuffling the training labels averaged 35%, close to three-way chance."
reproduce:
  command: null
  files:
    - path: findings/code/voynich-manuscript-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We obtained the data on 2026-12-23. We used René Zandbergen and Gabriel Landini’s Voynich transcription, version 3b, dated 2025-05-13. Daniel E. Gaskell and Claire L. Bowern’s collection supplied meaningful texts and volunteer gibberish. Luke Lindemann and Claire Bowern’s collection supplied historical texts and Wikipedia samples. We used Michael A. Greshko’s tables from The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext (Cryptologia, 2025). We also used sample text from Torsten Timm and Andreas Schinner’s supporting materials."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We obtained the data on 2026-12-23. We used René Zandbergen and Gabriel Landini’s Voynich transcription, version 3b, dated 2025-05-13. Daniel E. Gaskell and Claire L. Bowern’s collection supplied meaningful texts and volunteer gibberish. Luke Lindemann and Claire Bowern’s collection supplied historical texts and Wikipedia samples. We used Michael A. Greshko’s tables from The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext (Cryptologia, 2025). We also used sample text from Torsten Timm and Andreas Schinner’s supporting materials."
  release: ""
  license: "For Zandbergen and Landini’s transcription and the Lindemann and Bowern collections, licence not recorded in our notes. We used them locally. Gaskell and Bowern’s code and volunteer gibberish carry a modified MIT licence. For their meaningful texts, licence not recorded in our notes. Greshko’s project description specifies a modified MIT licence. Both modified licences require citation of the original studies. The Timm and Schinner materials carry an MIT licence."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Daniel E. Gaskell and Claire L. Bowern, Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text (2022). We read the full paper."
  - "Claire L. Bowern and Daniel E. Gaskell, Enciphered after all? Word-level text metrics are compatible with some types of encipherment (2022). We read the full paper."
  - "Luke Lindemann and Claire Bowern, Character Entropy in Modern and Historical Texts: Comparison Metrics for an Undeciphered Manuscript. We read only the abstract."
  - "Michael A. Greshko’s Naibbe project. We read the description and code."
  - "Torsten Timm and Andreas Schinner, A possible generating algorithm of the Voynich Manuscript. We read the description of the supporting materials."
  result: "Gaskell and Bowern came closest. They compared Voynich writing with meaningful texts and volunteer gibberish. They studied ciphers separately. Timm and Schinner had already described similar neighbouring words. We found no earlier paper testing unfamiliar cipher or nonsense recipes, but the search was limited. We have no record of checks in other languages or print-only sources. We make no claim of priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Our test could not reliably tell unfamiliar ciphers from nonsense in passages with known answers. On the Voynich manuscript itself, the answer changed when we counted the signs differently.

## Introduction

The Voynich manuscript is an illustrated book from the early 15th century. There is no agreed reading. On the first page (folio 1r), line 9 of the transcription starts with *daiin*. The letters stand for marks on the page. Count each letter separately and you get five signs. Count *iin* as one and you get three.

## Methods

We trained a computer to sort 1,000-word passages by clues such as word length and repeated letters. It could choose ordinary language, a cipher (a message hidden by a rule) or nonsense. We kept some languages, four kinds of cipher and four ways to make nonsense out of training.

We averaged the three success rates so each category counted equally. This gives balanced accuracy. We set a pass mark of 80% overall and at least 60% in each category. For the main control, we shuffled the training labels and tested the computer on the same held-out passages.

For the manuscript, an AI read only the running paragraphs of René Zandbergen and Gabriel Landini’s Voynich transcription, version 3b. No specialist checked the analysis. We grouped pages by section, handwriting and writing variety. We kept the program fixed and counted signs two ways.

## Results

Balanced accuracy fell from 95% with familiar methods to 71% with unfamiliar ones. Shuffling the labels gave 35% on average. With correct labels, the program recognised 99% of ordinary language passages but only 57% of cipher passages and 57% of nonsense passages. It mistook 24% of the cipher and nonsense passages for ordinary language. Our limit was 20%.

With separate letters, the program favoured a cipher in five of six Voynich page groups. With groups like *ch*, *sh* and *iin* counted as single signs, it favoured nonsense in all six. Neither result tells us what the writers intended.

## Discussion

We used one transcription and wrote most of the rules for making examples. Two rules we held out resembled familiar ones. Different versions of some historical works appeared in both training and testing.

After seeing the results, we checked whether more training methods helped. We also decided to examine similar neighbouring words. Torsten Timm and Andreas Schinner had already described this pattern. On the star pages and some plant pages, neighbours were more often identical or one sign apart than after shuffling words within each page. The bathing pages showed little difference. Meaningful lists can also contain many repeats.

The key check is to repeat the test with methods devised independently by others. Keep the answers hidden until scoring and use the same pass marks.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/voynich/>.
