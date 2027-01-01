---
id: "dream-of-the-red-chamber-001"
name: "Dream of the Red Chamber (紅樓夢)"
batch_count: null
short_description: "Word use shifts near chapter 80 in the 1791 edition, but authorship remains open"
claim: "The planned test peaked after chapter 18 and gave no verdict on a second writer. In a later test, the previously reported shift after chapter 80 scored 2.69 for sharpness, below the peak in a quarter of the 20 novels credited to one writer."
claim_type: "confirmation"
kind: "same-maker"
topic: "language"
subjects:
- "Qing (dynastic styles and periods)"
- "Chinese (language)"
- "Chinese characters (writing system)"
- "Novels"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study compares word use in published Chinese Wikisource transcriptions. It concerns the text across chapters and editions."
human_remains: false
exposes_living_people: false
tested_on: "We used the split after chapter 80 in the 1791 edition of Dream of the Red Chamber. We held out each chapter in turn, along with up to two chapters on either side. The test placed 116 of 120 held-out chapters on the correct side. It missed chapters 11, 67, 83 and 85. A separate sharpness test held out 10 chapters on each side of each split and scored the groups as a whole. We claim no new reading."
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
- label: "Why chapter 80?"
  value: "The earlier manuscripts stop there. The printed novel continues for 40 chapters."
- label: "Planned test"
  value: "The largest difference came after chapter 18. The test gave no verdict on a second writer."
- label: "Sharpest change"
  value: "The later test put the sharpest shift after chapter 79 in the 1791 edition."
- label: "Chapter check"
  value: "The test placed 116 of 120 held-out chapters on the correct side of the split after chapter 80."
- label: "Main weakness"
  value: "We chose the sharpness test after seeing the first result. A quarter of the 20 comparison novels had a sharper break somewhere."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/dream-of-the-red-chamber-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Sharpness of the style shift"
    mark: [2]
    rows:
      - "998 places in 20 novels (median)"
      - "After chapter 80, 1791 edition"
      - "42 joins between seven sequels (median)"
    series:
      - label: "Score"
        values: [0.65, 2.69, 7.72]
  table:
    columns:
    - "Where we tested"
    - "Sharpness score"
    - "Compared with chapter 80"
    rows:
    - - "998 places in 20 novels"
      - "0.65 (median)"
      - "About 99% scored lower"
    - - "After chapter 80, 1791 edition"
      - "2.69"
      - "Where the early copies end"
    - - "42 joins between seven sequels"
      - "7.72 (median)"
      - "All scored higher"
    mark:
    - 2
    caption: "Higher scores mean sharper shifts. The median is the middle score. A quarter of the novels credited to one writer had a sharper break somewhere. A few joins between sequels by different writers scored lower under other settings. Texts from Chinese Wikisource."
reproduce:
  command: null
  files:
    - path: findings/code/dream-of-the-red-chamber-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Chinese Wikisource collection dated 2026-12-03. We used the 1791 Cheng-Jia (程甲本) and 1792 Cheng-Yi (程乙本) editions of Dream of the Red Chamber and a mixed manuscript transcription (脂硯齋重評石頭記). The wider study included 21 novels credited to one writer, eight Red Chamber sequels, Water Margin and its continuations. Four sequels also appear among the 21 novels."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Chinese Wikisource collection dated 2026-12-03. We used the 1791 Cheng-Jia (程甲本) and 1792 Cheng-Yi (程乙本) editions of Dream of the Red Chamber and a mixed manuscript transcription (脂硯齋重評石頭記). The wider study included 21 novels credited to one writer, eight Red Chamber sequels, Water Margin and its continuations. Four sequels also appear among the 21 novels."
  release: ""
  license: "The novels are in the public domain. Chinese Wikisource markup is licensed under CC BY-SA 4.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Xianfeng Hu, Yang Wang and Qiang Wu, “Multiple Authors Detection: A Quantitative Analysis of Dream of the Red Chamber” (arXiv 1412.6211), an English-language study of chapter style and review of earlier authorship studies. Read directly."
  result: "Hu, Wang and Wu reported a break after chapter 80 and singled out chapter 67. They considered whether someone finished Cao Xueqin’s drafts. Their review says B. C. Chan (1981) and Guo-qiang Li and Rui-fang Li (2006) favored one author after comparing blocks of 40 chapters. Chan also compared another novel. In our counts, the first and last blocks had a correlation of 0.98. A pair of sequels by different writers also reached 0.98. We read about the older studies only through that review. Their authors may have had reasons the review omits. We have not contacted the authors. The notes record no wider search of Chinese-language or print-only scholarship."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In the 1791 edition of *Dream of the Red Chamber*, the character 的 appears more often after chapter 80 and 皆 much less often. A second writer is one candidate explanation for this shift, but word counts alone cannot settle who wrote the ending.

## Introduction

The handwritten copies that circulated before the first printing stopped at chapter 80. The printed book continues for 40 more chapters. Its editors said they had obtained some of Cao Xueqin’s working papers.

Hu, Wang and Wu had already found a change in style after chapter 80. How often does a change this sharp occur in other novels credited to one writer?

## Methods

We counted 74 common Chinese characters in each chapter of the 1791 edition. Using one edition avoided a change of source at chapter 80. We chose characters with grammatical roles to limit the influence of names and places.

The planned test looked for the largest difference in word use across a split. A later test measured how sudden the change was. We set aside the 10 chapters on each side of a split. We used more distant chapters to learn which characters favored each side. The better those patterns separated the groups we held out, the higher the sharpness score.

Our main control covered 998 places in 20 novels credited to single authors. We also paired seven sequels by different writers. We joined the end of one to the start of another in both orders.

## Results

The planned test peaked after chapter 18 at 0.88. The score after chapter 80 was 0.60, within the range for novels credited to one writer.

The sharpness test peaked after chapter 79. The score after chapter 80 was 2.69. About 99% of the comparison places scored lower. Yet a quarter of the novels had a sharper break somewhere. All 42 sequel joins scored higher under these settings. A few scored lower under other settings.

We also held out each chapter and its neighbors in turn. The test placed 116 of 120 chapters on the correct side of the split after chapter 80.

## Discussion

The manuscripts gave us a reason to test chapter 80 in advance. We chose the sharpness and individual chapter tests only after the planned test gave no verdict on a second writer.

Nearby splits share many of the same chapters. Some books may have several authors. Differences in transcription could make the sequel joins look sharper.

Another writer may have composed the ending or revised Cao’s drafts. Cao’s own style could also have changed. A dated manuscript of chapters 81–120 from before 1791 would help distinguish these possibilities.

AI read the published transcriptions. No specialist has checked this analysis.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/red-chamber/>.
