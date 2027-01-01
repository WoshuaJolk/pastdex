---
id: "islamic-textiles-and-ornament-001"
name: "Textiles from Islamic lands and Arab and Seljuk ornament"
batch_count: null
short_description: "Only 2 of 108 cloth patterns from Islamic lands seemed to line up after a sixth or a third of a turn"
claim: "An AI found 2 tentative matches for threefold or sixfold symmetry in 108 cloth patterns from Islamic lands. Published tables give 259 matches in 714 Arab and Seljuk designs, but this candidate difference may partly reflect the choice of motifs."
claim_type: "confirmation"
kind: "technique"
topic: "craft"
subjects:
- "Islamic (culture or style)"
- "Textiles (visual works)"
- "Seljuk"
- "Architectural ornament"
- "Velvet (fabric weave)"
categories:
- "manuscript-imaging"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns how often patterns occur across samples. It uses counts from museum photographs and published tables of ornament and textile designs."
human_remains: false
exposes_living_people: false
tested_on: "No museum items were held out. In a separate blind control, the AI identified the correct turn for 44 of 51 computer-made patterns."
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
- "Cleveland Museum of Art 1918.225"
- "Cleveland Museum of Art 1918.30.b"
- "Cleveland Museum of Art 1920.1623"
summary_rows:
- label: "Cloth from Islamic lands"
  value: "2 tentative matches in 108 patterns, both on velvet with gold discs"
- label: "Cloth from elsewhere"
  value: "1 match in 160 patterns"
- label: "Arab and Seljuk ornament"
  value: "259 of 714 designs in the published tables, mostly from buildings"
- label: "Blind control"
  value: "The AI found all 15 matches and gave 3 false alarms in the other 36 patterns."
- label: "Main weakness"
  value: "Many cloth designs show upright plants or animals. Almost all the published ornament is geometric."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/islamic-textiles-and-ornament-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Patterns that line up after a third or sixth of a turn (%)"
    unit: "%"
    mark: [1]
    rows:
      - "Cloth from Islamic lands (2 of 108)"
      - "Cloth from elsewhere (1 of 160)"
      - "Arab and Seljuk ornament (259 of 714)"
      - "Sindhi block prints (0 of 71)"
    series:
      - label: "Patterns"
        values: [1.9, 0.6, 36.3, 0]
  table:
    columns:
    - "Sample"
    - "Patterns"
    - "Third or sixth of a turn"
    - "What to watch for"
    rows:
    - - "Cloth from Islamic lands"
      - "108"
      - "2 (1.9%)"
      - "Both tentative"
    - - "Cloth from elsewhere"
      - "160"
      - "1 (0.6%)"
      - "Same blind test"
    - - "Arab and Seljuk ornament"
      - "714"
      - "259 (36.3%)"
      - "Mostly from buildings"
    - - "Sindhi block prints"
      - "71"
      - "0"
      - "One printing tradition"
    - - "Cloth from Islamic lands"
      - "17"
      - "2"
      - "Partial turns only, both tentative"
    - - "Arab and Seljuk ornament"
      - "709"
      - "259 (37%)"
      - "Partial turns only"
    - - "Sindhi block prints"
      - "56"
      - "0"
      - "Partial turns only"
    - - "Controls with either symmetry"
      - "15"
      - "15 detected"
      - "Answers hidden"
    - - "Controls with neither symmetry"
      - "36"
      - "3 false alarms"
      - "Answers hidden"
    mark:
    - 1
    - 2
    - 3
    - 5
    - 6
    - 9
    caption: "A match means the whole design lines up after the turn. The AI counted near matches on museum cloth. The partial turn rows include only designs from each sample that line up before a full turn. We combined Erbudak and Onat’s figures for ornament. Hann recorded the block prints."
reproduce:
  command: null
  files:
    - path: findings/code/islamic-textiles-and-ornament-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Open access photographs from the Cleveland Museum of Art and the Metropolitan Museum, sampled 2026-12-23. Mehmet Erbudak and Selim Onat, ornament symmetry tables for their 2020 study (arXiv 2011.10973). Michael Andrew Hann, Classification and Analysis of Regular Geometric Patterns with Particular Reference to Textiles, University of Leeds doctoral thesis (1991), appendices 1 to 5. We consulted the tables and thesis on 2026-12-23. We made the controls and labelled the photographs that day. The first two Cleveland numbers identify the velvets. The third identifies the match from elsewhere."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Open access photographs from the Cleveland Museum of Art and the Metropolitan Museum, sampled 2026-12-23. Mehmet Erbudak and Selim Onat, ornament symmetry tables for their 2020 study (arXiv 2011.10973). Michael Andrew Hann, Classification and Analysis of Regular Geometric Patterns with Particular Reference to Textiles, University of Leeds doctoral thesis (1991), appendices 1 to 5. We consulted the tables and thesis on 2026-12-23. We made the controls and labelled the photographs that day. The first two Cleveland numbers identify the velvets. The third identifies the match from elsewhere."
  release: ""
  license: "Cleveland Museum of Art images are CC0. The Metropolitan Museum listed the works as public domain. Metropolitan Museum photographs, licence not recorded in our notes. Erbudak and Onat’s tables, licence not recorded in our notes. Hann’s thesis, licence not recorded in our notes. Our labels and controls, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Michael Andrew Hann’s 1991 Leeds thesis, textile symmetry tables and discussion of Sindhi block printing."
  - "Brian Wichmann, Symmetry in Islamic Geometric Art (2020), counts from a pattern book and site photographs."
  - "Mehmet Erbudak and Selim Onat’s 2020 study and accompanying count sheets, including Arab and Seljuk designs."
  - "Mehmet Erbudak and Armen Kyurkchyan, Symmetry in Armenian Mediaeval Ornaments (2022), counts by symmetry class."
  result: "Hann came closest. The tables show few threefold or sixfold patterns in several textile samples. The author suggested comparing Sindhi block prints with local tiles. The author also found broadly similar symmetries in woven and resist-dyed Japanese cloth. Wichmann’s counts varied by source. The search did not establish priority. We did not read Symmetries of Culture or a 2025 preprint on nine civilisations. Access to the preprint was blocked. The notes record no multilingual search."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Among 108 cloth patterns from Islamic lands, only 2 were possible matches after a third or a sixth of a turn. In a published sample of Arab and Seljuk ornament, 36% showed one of these symmetries.

## Introduction

Trace the gold discs on a piece of velvet. Turn the tracing around one disc. Do its neighbours line up again? If the smallest turn that works is a sixth, the pattern has sixfold symmetry. If it takes a third, the symmetry is threefold.

Michael Andrew Hann’s 1991 tables showed few such patterns in several cloth samples. The author suggested comparing Sindhi block prints with local tiles. Before seeing the museum photographs, we predicted similarly low rates on cloth from Islamic lands and elsewhere.

## Methods

We drew random samples from the Cleveland Museum of Art and the Metropolitan Museum. Access to the Metropolitan Museum’s images ended early, so most pieces came from Cleveland. We shuffled the photographs and hid each piece’s origin. One AI judged patterns that repeated across and down. It ignored colour and counted near matches.

Too few museum tiles qualified. We used Erbudak and Onat’s published tables of ornament instead. Most designs came from buildings. The AI read the tables. No specialist checked its readings or image labels.

The main control was a blind test on 51 computer-made patterns with known symmetries. We blurred and distorted them to mimic photographs.

## Results

Both possible matches were velvets with gold discs. The AI marked both as nearly sixfold. It found one match in 160 cloth patterns from elsewhere. It marked 89 of 268 cloth labels as uncertain. We counted 259 matches in 714 designs from the ornament tables.

The AI judged the turn correctly on 44 of 51 controls, just above the 85% target. It found all 15 examples of either symmetry. It also flagged 3 of the 36 patterns with neither symmetry.

## Discussion

Those false alarms matter when both velvet matches are uncertain. Many cloth designs showed upright plants or animals. Among cloth patterns from Islamic lands, 84% needed a full turn. Almost all the ornament was geometric. The choice of subject could explain part of the gap.

After seeing the results, we kept designs that matched before a full turn. That left 17 cloth patterns from Islamic lands, including the same two tentative matches. Among the remaining ornaments, 37% matched. Evidence for a difference was weak. Of Hann’s 71 Sindhi block prints, 56 could turn partway. None matched after a third or a sixth of a turn. That covers one printing tradition.

To test whether the craft matters, one person could judge geometric designs on cloth, tiles and wood from the same city and century.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/pattern-symmetry/>.
