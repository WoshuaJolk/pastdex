---
id: "ludii-chess-rules-001"
name: "Ludii games database 1.3.14"
batch_count: null
short_description: "The rules of 51 chess games suggest a shared history but leave the birthplace of chess open"
claim: "Only the midpoint method passed the control on 25 western games, with the two accepted answers sharing about 32% of first-place credit on repeated draws. Across all 51 games, the leader earned about 20%, a null result for identifying the ancestral game and its birthplace."
claim_type: "null-result"
kind: "null-result"
topic: "ideas"
subjects:
- "Rules (instructional materials)"
- "Medieval (European)"
- "Japanese (culture or style)"
- "Indian (South Asian)"
- "English (language)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The comparison uses published descriptions of play in the Ludii games database. Many draw on H. J. R. Murray’s A History of Chess (1913)."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. The 25 western games used for the control were part of the full set of 51."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: "table"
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
- label: "Rules compared"
  value: "34 features of 51 traditional chess games dated from about 840 to 1931 CE"
- label: "Family resemblance"
  value: "102 rule changes on the best tree found, against 147 for the best of 200 shuffles"
- label: "Western control"
  value: "One of three methods passed. The two accepted games together earned about 32% of first-place credit on repeated draws."
- label: "All 51 games"
  value: "Shogi led when each feature counted once. On repeated draws, a version of Chaturanga led with about 20% of the credit."
- label: "Main weakness"
  value: "Nearly half the games were western. Most eastern rules were recorded after 1700 CE, long after the games diverged."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Games tested"
    - "Method"
    - "Result"
    rows:
    - - "25 western games"
      - "Dates and rule differences"
      - "Missed both accepted games"
    - - "25 western games"
      - "Closest to others on average"
      - "Nigerian chess won narrowly"
    - - "25 western games"
      - "Midpoint of the longest path"
      - "Medieval chess just ahead of Shatranj"
    - - "25 western games"
      - "Midpoint after repeated draws"
      - "Shatranj and medieval chess shared about 32% of first-place credit"
    - - "Simulated families of 30 games"
      - "Midpoint"
      - "Ancestor first or tied for first in 23% to 30% of trials"
    - - "Simulated families of 30 games"
      - "One random choice"
      - "About a 3% chance of picking the ancestor"
    - - "All 51 games"
      - "Midpoint, each feature once"
      - "Shogi recorded around 1230 CE"
    - - "All 51 games"
      - "Midpoint after repeated draws"
      - "Two-player Chaturanga led with about 20% of first-place credit"
    mark:
    - 1
    - 2
    - 3
    - 4
    - 8
    caption: "The western test accepted Shatranj or medieval European chess. For each Ludii sample, we drew 1,000 sets of 34 features, allowing repeats. Tied games split credit. In simulations, a tie counted as a full success if it included the ancestor."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Digital Ludeme Project, Ludii games database 1.3.14, English rule descriptions and dates. The Ludii repository supplied the starting positions for the piece comparison."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Digital Ludeme Project, Ludii games database 1.3.14, English rule descriptions and dates. The Ludii repository supplied the starting positions for the piece comparison."
  release: ""
  license: "The Ludii repository uses CC BY-NC-ND 4.0. For the database release, licence not recorded in our notes. Only aggregate results are shown."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Alex R. Kraaijeveld, Origin of Chess – A Phylogenetic Perspective, Board Games Studies 3 (2000). This English study of chess family trees was read in full."
  - "Michael Mark, The Beginnings of Chess (2007). This English survey of early textual evidence was read in part."
  result: "Kraaijeveld’s study came closest. The study compared 40 games on 109 features. It tried different ancestors and judged how well each tree fit the historical record. Kraaijeveld favoured an ancestor resembling Chaturanga and left its birthplace open. The study did not test whether the rules could identify a known ancestor. The author may have had reasons for that choice that we cannot see. Mark judged India the likeliest birthplace on sparse evidence. We have not contacted either author. Two other sites blocked access, one on chess variants and one on board game studies. The notes record no search in other languages."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

The rules of 51 traditional chess games suggest a common ancestor but leave its birthplace open. Even on a branch with a known ancestor, only one of three methods passed our test.

## Introduction

In Shatranj, the old Persian and Arab game, an elephant can jump over another piece. In Xiangqi, Chinese chess, that piece blocks the elephant. Gaining or losing the jump counts as one change on a family tree. How can we tell which came first?

In 2000, Alex Kraaijeveld compared trees built from different starting games. Kraaijeveld favoured an ancestor resembling Chaturanga but left its birthplace open.

## Methods

An AI read the English rule descriptions in Ludii and recorded 34 features, including how pieces move. No specialist checked that reading.

We looked for the tree that needed the fewest rule changes. For comparison, we shuffled each feature separately among games, leaving gaps in place.

Our main control used 25 western games that historical accounts trace to Shatranj. Before building any trees, we agreed to accept Shatranj or medieval European chess in first place. They matched on every feature we could compare.

One method assumed that games recorded later would differ more from the ancestor. Another chose the game most like the others on average. The third built a tree with longer branches for larger differences. It chose the game nearest the midpoint of the longest path.

To vary the weight of each rule, we drew 34 features at random, replacing each after drawing it. We repeated this 1,000 times and split credit for ties.

## Results

The best tree we found needed 102 changes. The best of 200 shuffles needed 147.

Only the midpoint method passed the western control. Medieval chess came just ahead of Shatranj. Together they earned about 32% of first-place credit across repeated draws.

Counting each feature once across all 51 games, the method picked Japanese Shogi recorded around 1230 CE. Across repeated draws, al-Biruni’s two-player Chaturanga led with about 20%. We could compare only 14 of its 34 features.

## Discussion

Shared rules could reflect common ancestry or borrowing. We chose Shatranj and Xiangqi knowing their pieces lined up alike. Familiarity with chess history may have influenced how we recorded the rules. Nearly half the games were western. Most eastern rules were recorded after 1700 CE.

After seeing the full result, we checked Xiangqi’s rank and ran simple simulations. Xiangqi ranked 49th of 51. Even the ancestral game could rank near the bottom if one distant branch gave rise to most other games.

Other methods might do better. A dated account of play from a known place before about 600 CE could help locate early chess.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/chess-origins/>.
