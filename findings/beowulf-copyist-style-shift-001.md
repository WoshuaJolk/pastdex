---
id: "beowulf-copyist-style-shift-001"
name: "Beowulf"
batch_count: null
short_description: "Common spelling accounts for much of Beowulf’s style shift at the copyist change"
claim: "In a comparison of three-character groups from lines 1-1939 and 1940-3182, Beowulf’s difference score fell from 0.27 as spelled to 0.11 after common spelling variants were merged, below the 0.13 largest within-poem score among five long poems. This is a candidate explanation for the copyist-linked shift and weakens one argument for two poets, but it cannot determine the number of poets."
claim_type: "new discovery"
kind: "null-result"
topic: "language"
subjects:
- "Late Old English (Anglo-Saxon language)"
- "Old English (culture or style)"
- "Epic poems"
- "Manuscripts (documents)"
categories:
- "text-analysis"
- "language-comparison"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns a published poem and corpus counts, not a physical object."
human_remains: false
exposes_living_people: false
tested_on: "No texts or words were held aside for a blind test, so there were no explained items. Controls comprised four known joins and five long poems, and Judith was compared with 18 other texts."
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
- "Oxford Text Archive item 1936"
summary_rows:
- label: "Text compared"
  value: "Beowulf lines 1-1939 and 1940-3182"
- label: "As spelled"
  value: "0.27 difference score"
- label: "Variants merged"
  value: "0.11 difference score"
- label: "Within-poem control"
  value: "0.13 largest score in 5 long poems"
- label: "Main weakness"
  value: "Five long poems make a thin yardstick, and the test cannot count poets"
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/beowulf-copyist-style-shift-001/comparison.csv", "rows": "row", "value": ["value", "comparison", "comparison_2"]}
    x_label: "Difference in style (0 = the same habits)"
    rows:
      - "Letter groups as spelled"
      - "Letter groups, variants merged"
      - "Consonants only"
      - "Small words"
    series:
      - label: "Beowulf, at the copyist change"
        values: [0.27, 0.11, 0.05, 0.1]
      - label: "Within one poem (control)"
        values: [0.13, 0.13, 0.14, 0.25]
      - label: "Closest different poems"
        values: [0.16, 0.15, 0.1, 0.21]
  table:
    columns:
    - "Comparison"
    - "Beowulf score"
    - "Within-poem control"
    - "Closest different poems"
    rows:
    - - "Letter groups as spelled"
      - "0.27"
      - "0.13"
      - "0.16"
    - - "Letter groups, variants merged"
      - "0.11"
      - "0.13"
      - "0.15"
    - - "Consonants only"
      - "0.05"
      - "0.14"
      - "0.10"
    - - "Small words"
      - "0.10"
      - "0.25"
      - "0.21"
    mark:
    - 1
    - 2
    - 3
    - 4
    caption: "Difference scores are compared within each row. Zero means the same habits. The control is the largest gap between halves of five long poems."
reproduce:
  command: null
  files:
    - path: findings/code/beowulf-copyist-style-shift-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "The Anglo-Saxon Poetic Records, Oxford Text Archive item 1936, accessed 2026-12-23, CC BY-NC-SA 3.0. Replication code and notebook cited in the report, accessed 2026-12-23, licence not recorded in our notes."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "The Anglo-Saxon Poetic Records, Oxford Text Archive item 1936, accessed 2026-12-23, CC BY-NC-SA 3.0. Replication code and notebook cited in the report, accessed 2026-12-23, licence not recorded in our notes."
  release: ""
  license: "The Anglo-Saxon Poetic Records carry CC BY-NC-SA 3.0. The replication code and notebook have licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Neidorf and colleagues, 2019 quantitative study, read for the earlier one-poet result."
  - "Plecháč and colleagues’ arXiv preprint 1910.12927 and replication notebook, checked for the earlier split near the copyist change and for spelling normalization."
  result: "The closest earlier work was Plecháč and colleagues’ analysis, which had already merged two spelling pairs and found a split near the copyist change. The notes do not show that this within-poem control comparison was already published. The 2021 reply by Krieger and colleagues and Beowulf Unlocked were not read, so relevant earlier discussion could be missing."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
The two halves of Beowulf differ most where the manuscript changes copyist, but common spelling choices account for much of that gap. After spelling variants were merged, the difference was within the range seen between halves of five other long Old English poems, so the test leaves the number of poets open.

## Introduction
A 2019 study favoured one poet and found Beowulf stylistically uniform. Later counts split it near the change of handwriting. Plecháč’s team had already merged two spelling pairs and still saw a split. We ask whether the remaining difference exceeds ordinary variation within one poem. The corpus is the Anglo-Saxon Poetic Records, Oxford Text Archive item 1936.

## Methods
Lines 1-1939 were compared with lines 1940-3182. We counted three-character groups in stretches of about 80 lines and calculated a score. Zero means the same habits. The main control was the largest half-to-half difference in five long poems. Four known joins were checked first, including Genesis A and Genesis B. The first rule used shorter poems and failed for one uneven poem. After seeing the controls, we changed to long poems before testing Beowulf. Consonants, small words, metre, spelling merges, passage grouping, and a Judith comparison were follow-ups. No passage was newly transcribed or translated. An AI drafted this entry. No specialist checked it.

## Results
As spelled, the Beowulf score was 0.27. The five-poem maximum was 0.13. After spelling variants were merged, Beowulf was 0.11, below that control. Consonants only gave 0.05, and small words gave 0.10. The strongest as-spelled break fell between 1890 and 1960 on eight grids. With merged spelling, it moved to between 1860 and 2170 and weakened. Merging ð with þ removed most of the shift. Merging io with eo added little. Adding y with i brought the result inside the single-poem range. The dragon section did not stand out. Elene and Juliana, both attributed to Cynewulf, differed more in all four rows. Judith was inconclusive. These are observed counts. The source-preservation idea is an inference.

## Discussion
The result weakens one argument for two poets, but it cannot count poets. Earlier authors may have reasons we cannot see, and we have not contacted them. Five long poems are a thin control. The Paris Psalter makes the unmerged break less unusual. Andreas and Elene, usually assigned to different poets, were nearly as close, so similar poets could pass. The first rule failed. We chose the long-poem rule after seeing the controls. Clustering still often cut near line 1900, though it must cut somewhere. A line-by-line, expert-checked scansion of several long poems is the clearest next check because metre is harder for a copyist to change.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/beowulf-poet/>.
