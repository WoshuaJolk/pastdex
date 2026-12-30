---
id: greek-papyri-wording-dates-001
name: "Greek documentary papyri from Papyri.info"
batch_count: null
short_description: "Dating Greek papyri by their wording works less well on loosely dated texts than tests suggest"
claim: "A wording model agreed with the catalogue century for 38% of 4,276 loosely dated Greek papyri without date words, against 57% for comparable securely dated ones weighted to the same centuries (difference 19 points, 95% range 15 to 22). No new date is proposed."
claim_type: null-result
kind: null-result
topic: language
subjects:
  - Documentary papyri
  - Ancient Greek (culture or style)
categories:
  - text-analysis
status: candidate
vouched_by: null
location: none
region: null
provenance: no-object
provenance_note: "The claim is about published digital transcriptions and catalogue dates as a set, not about any single papyrus."
human_remains: false
exposes_living_people: false
tested_on: "153 publication volumes (3,967 securely dated texts) kept aside: the model put 77% in the right century. With shuffled dates it managed 34 to 37%. No reading of any text is claimed."
discoverer: "Cătălin (@carpati360)"
discovered_date: "2026-12-30"
viewer: data-plot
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
  - label: "Loosely dated texts"
    value: "38% agree with the catalogue century"
  - label: "Comparable securely dated texts"
    value: "57% in the right century"
  - label: "Specialist review"
    value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/greek-papyri-wording-dates-001/century-agreement.csv", "x": "mid_century_year", "y": ["secure_percent", "loose_percent"]}
    mode: "scatter"
    x_label: "Middle of century (BCE is negative)"
    y_label: "Right century (%)"
    series:
      - label: "Securely dated, no date words"
        style: points
        points:
          [[-250, 36], [-150, 47], [-50, 40], [50, 51], [150, 91], [250, 56], [350, 55], [450, 36],
           [550, 39], [650, 24], [750, 0]]
      - label: "Loosely dated, no date words"
        style: points
        points:
          [[-250, 16], [-150, 32], [-50, 26], [50, 45], [150, 80], [250, 26], [350, 24], [450, 13],
           [550, 18], [650, 6], [750, 8]]
reproduce:
  command: "python3 findings/code/greek-papyri-wording-dates-001/rerun.py <idp.data checkout> <output folder>"
  files:
    - path: findings/code/greek-papyri-wording-dates-001/century-agreement.csv
      label: The numbers in the chart
    - path: findings/code/greek-papyri-wording-dates-001/rerun.py
      label: Model, tests and every number quoted
    - path: findings/code/greek-papyri-wording-dates-001/pap_parse.py
      label: Reads the texts and catalogue dates
    - path: findings/code/greek-papyri-wording-dates-001/results.json
      label: Output of the script
  repo: null
  data_inputs: "github.com/papyri/idp.data, commit 9a67344ce1a229ae35cd16bd204d4e82514f63de"
credit:
  observed_by: "Editors of the Duke Databank of Documentary Papyri and the Heidelberger Gesamtverzeichnis (HGV)"
  measured_by: "Claude (AI), run for the discoverer"
  found_by: "Cătălin, with Claude (AI)"
data:
  source: "Papyri.info: Duke Databank texts and HGV dates"
  release: "idp.data commit 9a67344, 29 December 2026"
  license: "CC BY 3.0 (texts)"
  usage_rules: "Credit the Duke Databank of Documentary Papyri and HGV"
known_check:
  date: "2026-12-30"
  sources:
    - "Web searches in English, German and French"
    - "Pavlopoulos et al. 2023, ACL, Dating Greek Papyri with Text Regression"
    - "arXiv 2409.13870, language model for papyri and inscriptions"
    - "arXiv 2609.37755, Repushko and Chepel"
    - "Pavlopoulos et al. 2024, Machine Learning 113, Explainable dating of Greek papyri images (doi 10.1007/s10994-024-06589-w)"
    - "Pastdex findings list"
  result: "No study found that makes this comparison for dating by wording. The closest, Pavlopoulos et al. 2024, dated literary papyri from images and tried 11 loosely dated ones: 87% of their lines fell within the two-century range given by experts."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
Computers can date Greek papyri from Egypt by their wording, and they do well when tested on papyri whose dates are already known. On papyri that experts could place only within a century, the same method agrees with the experts much less often, so its test scores should not be taken as its accuracy on undated texts.

## Introduction
Many papyri carry no date, and editors often estimate one from the handwriting. Earlier studies trained models to date papyri from their text and reported average errors of about 22 to 55 years. A 2024 study of handwriting in images also tried its model on 11 loosely dated literary papyri, and 87% of their lines fell within the two centuries that experts had given. We asked, on a larger scale and for wording, whether test scores carry over to the texts that most need dating.

## Methods
We used 36,448 Greek texts from Papyri.info with at least 100 surviving letters. We removed editors' restorations, dating formulas and all names, then trained a model on the remaining words of 16,239 securely dated texts (a range of 10 years or less). We tested it on whole publication volumes it had not seen, on shuffled dates, and on 5,634 texts that the catalogue places in a single century. A best guess counts as right if it falls in the correct century, with 5 years' grace.

## Results
On volumes kept aside, the median error was 15.5 years and 77% of guesses fell in the right century. With shuffled dates, 34 to 37% did. Loosely dated texts reached 39%.

Part of that gap has a simple cause: most loosely dated texts contain no date words, and such texts are harder. We therefore compared only texts without date words and weighted both groups to the same centuries. The securely dated ones reached 57% and the loosely dated ones 38%. That is a gap of 19 points (95% range 15 to 22). For the 2nd century CE the two groups are closer, at 91% and 80%.

## Discussion
The catalogue is not a perfect yardstick. Many of its century dates rest on handwriting, so some disagreements may be its errors and not the model's. The two groups may also differ in type of document, length and damage, which we did not match. The comparison with loosely dated texts was added after the first tests, and the one without date words during the final rerun. Only one kind of model was tried, and no papyrologist has reviewed this. The deciding check would be loosely dated papyri that later received a firm date from independent evidence.
