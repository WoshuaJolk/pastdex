---
id: "cwi-database-of-go-games-001"
name: "Database of Go games (CWI)"
batch_count: null
short_description: "A Go program rated 12 of 74 once-common corner moves close to its best choice in both tests"
claim: "KataGo scored 74 Go corner moves common before 1868 but rare in 1950–2015. Of the 14 that met both limits on median loss, 12 passed again on fresh boards from 1950–2015 and remain candidates for further study."
claim_type: "new discovery"
kind: "technique"
topic: "ideas"
subjects:
- "Japanese (culture or style)"
- "Records (documents)"
- "Databases"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns moves recorded in the public Database of Go games hosted by CWI."
human_remains: false
exposes_living_people: false
tested_on: "No games were held out in advance for scoring. The retest used 12 positions per move from games unused in that move’s first test. Of the 14 initial successes among the 74 moves, 12 passed again. Across the wider list, 43 of 65 passed again."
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
- label: "Game records"
  value: "Of 92,441 distinct games, 2,195 were classed as earlier than 1868. Nearly all of those were Japanese."
- label: "Passed both tests"
  value: "Of 74 moves that became rare, 14 passed the first test and 12 passed both."
- label: "Typical loss in the first test"
  value: "KataGo estimated a loss of 0.8 points for the old moves and 0.4 for the later favourites across the 74 cases."
- label: "Random moves"
  value: "Random moves failed in all 228 cases on the first test and all 125 on the retest."
- label: "Main weakness"
  value: "KataGo judged both tests. A few tenths of a point can change a verdict."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/cwi-database-of-go-games-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Moves that passed (%)"
    unit: "%"
    mark: [1]
    rows:
      - "Nearly forgotten (14 of 74, then 12 of 14)"
      - "Wider list (65 of 228, then 43 of 65)"
      - "Random empty spots (0 of 228, then 0 of 125)"
    series:
      - label: "First test"
        values: [18.9, 28.5, 0]
      - label: "Retest"
        values: [85.7, 66.2, 0]
  table:
    columns:
    - "Moves"
    - "First test"
    - "Retest"
    rows:
    - - "Nearly forgotten"
      - "14 of 74 passed"
      - "12 of 14 passed again"
    - - "Wider list, including the 74"
      - "65 of 228 passed"
      - "43 of 65 passed again"
    - - "Random empty spots"
      - "0 of 228 passed"
      - "0 of 125 passed"
    mark:
    - 1
    caption: "Both tests used positions from CWI’s 1950–2015 games. We retested all 74 moves and all other moves that passed. The first two rows show how many initial successes passed again. The last row covers every case in each round."
reproduce:
  command: null
  files:
    - path: findings/code/cwi-database-of-go-games-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Database of Go games, public collection hosted by CWI, downloaded 2026-12-23. KataGo 1.19.0 with the KataGo training network b28c512nbt-s9974176512-d5063665568."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Database of Go games, public collection hosted by CWI, downloaded 2026-12-23. KataGo 1.19.0 with the KataGo training network b28c512nbt-s9974176512-d5063665568."
  release: ""
  license: "The CWI page says the games are in the public domain. The compiler claims no rights in the collection. The network uses the KataGo Neural Network License. For the KataGo software, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Minkyu Shin and colleagues (2023), Superhuman Artificial Intelligence Can Improve Human Decision Making by Increasing Novelty (arXiv 2303.07462), a study of professional Go moves."
  result: "Earlier work assessed old masters’ overall accuracy. Shin and colleagues reported more new moves after 2016. The search found no earlier study of which once-common moves still scored well after falling out of use. We did not search Japanese, Chinese or Korean literature. Earlier work may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Some Go moves common before 1868 became rare in games played from 1950 to 2015. KataGo, a modern Go program, twice rated 12 of 74 such moves close to its best choice.

## Introduction

A lone black stone faces three white stones in one corner. Before 1868, Black played towards the centre in 4 of 20 recorded choices. In 1950–2015, players favoured a move near the edge. Nobody chose the old move in 105 chances.

We learned secondhand that Cui Can used KataGo to compare players’ accuracy across eras. We asked what individual moves cost.

## Methods

We matched corner patterns nine lines across and nine down in the first 100 moves of games from CWI. We grouped mirror images and treated the next player as Black.

Before 1868, at least two players had to choose the move across at least three games. It had to account for at least 10% of choices in that pattern. We required at least 30 choices in 1950–2015. A 1% limit on the later share left 28 moves. Before scoring, we raised the limit to 3% and required a fall to a fifth or less of the old share.

KataGo compared each move with the later favourite on eight whole boards from 1950–2015. Loss meant points given up against the best move KataGo found. We averaged the middle two losses after sorting. To pass, this typical loss could be at most 0.5 points and at most 0.25 points above the favourite’s.

The 74 qualifying moves belonged to a wider set of 228 whose share fell at least threefold. Our control was a random empty spot nobody in the sample had chosen in that pattern. We also scored moves on early boards.

## Results

Of the 74, 14 passed. After seeing the scores, we retested all 74 and every other move that passed. KataGo searched more deeply on 12 fresh boards per move. Of the 14, 12 passed again. Others passed only on retest. Across the wider set, 43 of 65 passed again. No random choice passed either round.

In the opening example, the old move beat the edge move on all 12 fresh boards. Its typical loss was 0.4 points against 1.5. On boards from before 1868, its typical loss exceeded the limit.

## Discussion

These 12 moves merit another look. KataGo alone judged both rounds. Small scoring errors could change the results. Famous players are overrepresented. Some early games lack dates. Stones outside the corner could change the best move. Early players moving second got no compensation points.

For the 74 moves, approval did not clearly predict renewed popularity since 2018. The link in the wider set weakened when we required more recent examples.

A strong player and an independent program should check the candidates using more early games.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/old-go/>.
