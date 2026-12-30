---
id: linear-a-integers-001
name: "Linear A tablet corpus, Linear A Explorer"
short_description: "Nearly every lone sign preceded a number in the test sample, leaving little way to tell signs apart"
claim: "In a held-out test of 19 Linear A signs selected at Hagia Triada, 21 of 22 selected singletons and 74 of 76 other singletons preceded integers. With tablet totals fixed, even the smallest attainable individual tail probability was 1/7, above the threshold of 0.05/19."
claim_type: null-result
kind: null-result
topic: language
subjects: ["Minoan", "Linear A", "Tablets (information artifacts)"]
categories: ["sign-analysis", "text-analysis"]
status: candidate
vouched_by: null
location: none
region: null
provenance: no-object
provenance_note: "A statistical test of a published electronic corpus, with no claim about the origin or reading of any particular artefact. The database draws on published editions including Godart and Olivier's GORILA. Individual custody histories were not reconstructed."
human_remains: false
exposes_living_people: false
tested_on: "All 218 tablet records outside Hagia Triada were reserved. Of these, 67 faces with 235 eligible positions contributed. The selected signs preceded 39 of 175 integers with eligible predecessors. No meaning or phonetic value was inferred."
discoverer: "@yunidev-uk"
discovered_date: "2026-12-29"
viewer: table
viewer_data:
  table:
    columns: ["Signs", "Training", "Other sites", "Rest of class there"]
    rows:
      - ["Alone", "125/130", "21/22", "74/76"]
      - ["End of group", "92/110", "18/27", "62/110"]
    mark: [1]
    caption: "Times followed by an integer divided by usable occurrences. Training used Hagia Triada alone. The last two columns compare selected and unselected signs on the same set of other sites."
identifiers: ["Linear A Explorer", "Hagia Triada Linear A tablets"]
observed_dates: ["2026-12-29", "2026-12-30"]
summary_rows:
  - {label: "Test sample", value: "54 inferred tablets from 12 site codes"}
  - {label: "Signs passing individually", value: "0 of 19"}
reproduce:
  command: "python3 findings/code/linear-a-integers-001/replay.py"
  files:
    - {path: "findings/code/linear-a-integers-001/replay.py", label: "Rebuild the test from the pinned corpus with Python 3.11 or later"}
    - {path: "findings/code/linear-a-integers-001/counts.csv", label: "Sign list, counts, exact tests and smallest possible probabilities"}
  data_inputs: "LinearAInscriptions.js at mwenge/lineara.xyz commit 9c81beba669a4ffec3f5b29d4e7748d02c060eff. The script checks the download hash and reads the data without running JavaScript."
credit:
  observed_by: "Louis Godart and Jean-Pierre Olivier, GORILA. Digital groups from Robert Hogan's Linear A Explorer."
  measured_by: "OpenAI Codex for @yunidev-uk"
  found_by: "@yunidev-uk with OpenAI Codex"
data:
  source: "https://github.com/mwenge/lineara.xyz/tree/9c81beba669a4ffec3f5b29d4e7748d02c060eff"
  release: "9c81beba669a4ffec3f5b29d4e7748d02c060eff"
  license: "Source code carries a copyright disclaimer. It does not establish reuse rights for editions or photographs. SigLA data and drawings are CC BY-NC-SA 4.0."
  usage_rules: "Original script and aggregate statistics only. No images, complete texts or SigLA records attached."
known_check:
  date: "2026-12-30"
  sources:
    - "Pastdex index and pull requests, SigLA and the Linear A Explorer corpus"
    - "Salgarella and Castellan, SigLA (2020), https://sigla.phis.me/paper.html"
    - "Kevin Brown, Linear A Before Language, https://doi.org/10.5281/zenodo.23001103"
    - "OpenAlex and DataCite records for Linear A, held-out tests, logograms and numerals. Web searches in English, French and Italian."
    - "OpenAlex W7253285338, W7161013738 and W2741134522, checked by title and abstract. The broader Explorer search also returned unrelated physics and software papers."
  result: "The earlier positional observation and proposals to predict numerical context are known. Brown describes a model using multiple features and includes fractions. We found no prior report of this specific fixed-count test across sites. Metadata and abstract searches cannot establish priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
In a set of Linear A accounts, an apparently promising rule predicted a number after a lone sign 21 times out of 22. Other lone signs did even better, so learning which signs to choose added little in this sample.

## Introduction
[Earlier work on SigLA](https://sigla.phis.me/paper.html) describes how a sign representing a whole word can stand just before a number. [Kevin Brown](https://doi.org/10.5281/zenodo.23001103) proposed predicting numerical context from several features. We asked a narrower question. Could the identity of a lone sign or the last sign of a longer group predict an integer at other sites?

## Methods
Before inspecting the results, we chose Hagia Triada for training and reserved every other site in [Linear A Explorer](https://github.com/mwenge/lineara.xyz/tree/9c81beba669a4ffec3f5b29d4e7748d02c060eff). We ignored dividers and line wraps, counted only complete groups followed by an integer or another complete group, and skipped marked damage and isolated fractions. Within each class, a sign needed six occurrences on at least four tablets, an integer rate of at least 75% and a rate above the class average.

We calculated the exact chance of at least as many hits if integer positions were reassigned within each tablet and class. We grouped faces by identifier stem. Each class had a threshold of 0.025. Individual signs needed a probability at most 0.05 divided by 19 and hits at two or more other sites.

## Results
Ten lone signs and nine endings qualified. Only one test tablet allowed the lone-sign hit count to vary, and seven allowed variation for endings. The two probabilities were 0.50 and 0.84. Neither class passed after a fixed shuffle either. In an easier control, four conventional commodity signs preceded integers in 14 of 15 cases against 161 of 220 for all other groups, including longer ones.

A follow-up on 30 December 2026 gave each individual sign the most favorable arrangement possible with the same tablet totals. Even the best case, AB118, could reach only five hits in six positions, with probability 1/7.

## Discussion
The individual test could never pass on these data. Group boundaries chosen by editors and the exclusion of fractions may help explain the high baseline. Restricting the test to faces where the raw and grouped sequences agree after removing separators did not change the conclusion. Codex checked sample photographs and [SigLA](https://sigla.phis.me/about.html) records, with no independent human review. More tablets containing both selected and comparison signs in varied contexts could make this test informative.
