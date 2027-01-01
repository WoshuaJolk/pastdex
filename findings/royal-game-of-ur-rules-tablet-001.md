---
id: "royal-game-of-ur-rules-tablet-001"
name: "Royal Game of Ur rules tablet (British Museum, BM 33333B)"
batch_count: null
short_description: "If four birds had to start on plain squares, the marks favour counting from the wide end"
claim: "If houses 5, 6, 7 and 10 had to be unmarked, the wide end is the stronger candidate for entry in the later game of Twenty Squares. Of the eight paths through 16 squares, each path from the wide end fits at least 38 of 39 records and each from the tail fits nine."
claim_type: "confirmation"
kind: "technique"
topic: "lives"
subjects:
- "Seleucid"
- "Babylonian"
- "Cuneiform"
- "Akkadian (language)"
- "Tablets (information artifacts)"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The comparison uses a published translation and published board descriptions. Finkel reports that the tablet was found at Babylon around 1880 and that the British Museum bought it shortly afterwards."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. We saw the translation and the board descriptions before choosing the test. We claim no new reading of the tablet."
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
- "BM 33333B"
summary_rows:
- label: "Tablet"
  value: "Babylon, 177–176 BC"
- label: "Numbered starts"
  value: "Storm-bird 5, Raven 6, Rooster 7 (restored), Eagle 10"
- label: "Paths compared"
  value: "Eight paths through 16 squares on the later board"
- label: "Best fit"
  value: "Three paths from the wide end avoid listed marks at all four starts in all 39 records."
- label: "Main weakness"
  value: "The tablet never says the four birds had to start on plain squares."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/royal-game-of-ur-rules-tablet-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Records with no listed mark at any start (of 39)"
    mark: [1, 2]
    rows:
      - "From the wide end, Finkel’s path"
      - "From the wide end, three other paths"
      - "From the tail, four paths"
    series:
      - label: "Records"
        values: [38, 39, 9]
  table:
    columns:
    - "Path or check"
    - "What was counted"
    - "Result"
    rows:
    - - "Wide end, Finkel’s path"
      - "Records with no listed mark at any start"
      - "38 of 39"
    - - "Wide end, three other paths"
      - "Records with no listed mark at any start"
      - "39 of 39 for each path"
    - - "Tail, four paths"
      - "Records with no listed mark at any start"
      - "9 of 39 for each path"
    - - "Chance on Finkel’s path"
      - "Four random numbers from 1 to 10 all miss the usual marks"
      - "About 1 in 3 choices"
    - - "Hidden path control"
      - "Trials ruling out at least half the wrong paths"
      - "About 85% of 400 trials"
    mark:
    - 1
    - 2
    - 3
    caption: "We checked starts 5, 6, 7 and 10 against marks in 39 Digital Ludeme Project records. Some may describe the same board. The chance and control tests use the usual marks. The control also requires a mark after the last start."
reproduce:
  command: null
  files:
    - path: findings/code/royal-game-of-ur-rules-tablet-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Irving L. Finkel (2007), “On the Rules for the Royal Game of Ur”, in Ancient Board Games in Perspective, pp. 16–32. See BM 33333B, reverse lines 10, 17, 21, 24 and 29, and the path in Fig. 3.5. Digital Ludeme Project, Ludii Portal, 20 Squares board evidence, accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Irving L. Finkel (2007), “On the Rules for the Royal Game of Ur”, in Ancient Board Games in Perspective, pp. 16–32. See BM 33333B, reverse lines 10, 17, 21, 24 and 29, and the path in Fig. 3.5. Digital Ludeme Project, Ludii Portal, 20 Squares board evidence, accessed 2026-12-23."
  release: ""
  license: "Finkel (2007) is in copyright, for reading only. Do not republish. Digital Ludeme Project, Ludii Portal, 20 Squares board evidence (facts only), licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Irving L. Finkel (2007), “On the Rules for the Royal Game of Ur”, read in full in English."
  - "Digital Ludeme Project, Ludii Portal, 20 Squares evidence page, checked for board layouts and marks."
  result: "Finkel quotes Tim Kendall’s 1982 proposal to start on a short side row and turn into the middle row. Finkel illustrated that path and noted the lack of direct evidence. We did not read John Wee’s 2018 study of the same tablet, “Five Birds, Twelve Rooms, and the Seleucid Game of Twenty Squares”. It could anticipate or challenge this test. The notes record no systematic catalogue search or search in other languages. We claim no priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A Babylonian tablet tells players to put the Storm-bird on square five. If four birds had to start on plain squares, the board markings favour counting from the wide end, but several paths fit.

## Introduction

The tablet from Babylon dates to 177–176 BC and describes a later version of Twenty Squares. Picture three rows of four squares with the middle row stretching out into a long tail.

Irving Finkel’s translation puts the Storm-bird on 5, the Raven on 6, the Rooster on 7 and the Eagle on 10. Finkel restores the Rooster’s position from damaged text. The tablet gives no route.

Tim Kendall proposed the path that Finkel illustrated. Count along a short side row away from the tail. Turn into the middle row and follow it down the tail. The usual marks, called rosettes, fall at 4, 8, 12 and 16. Count from the tail instead and square 5 is a rosette.

## Methods

We traced all eight paths through one side row and the middle row. Each crossed shared edges and visited all 16 squares once. We mapped the numbers in 39 Digital Ludeme Project board descriptions onto Finkel’s path. We counted records with no listed mark at any start. We dropped a planned requirement for a later mark.

For the main control, we hid a random path on a board with the usual marks. We randomly chose four plain squares among its first twelve. We tested all eight paths using those numbers and required a rosette beyond the last start.

An AI read the translation and board descriptions. No specialist checked its work.

## Results

Finkel’s path fit 38 of 39 records. Three other paths from the wide end each fit all 39. Each of the four paths from the tail fit nine. In the other 30, the Storm-bird started on a mark.

With the usual marks, the middle row alone also passed from the wide end. All eight paths covering all 20 squares failed.

The control ruled out at least half the wrong paths in about 85% of 400 trials.

## Discussion

We chose the test after seeing the pattern. Finkel puts “then” in parentheses when describing a bird landing on a rosette. The tablet never requires plain starts. Finkel thinks the fifth bird, the Swallow, probably starts on a rosette. Even four random numbers from the first ten on Finkel’s path miss the usual marks about one time in three.

Most boards predate the tablet by centuries. We did not check the illustrations. Some records cite the same illustration. The authors may have reasons to list them separately. We have not contacted them. A board numbered in order of play could settle which end came first.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/ur-game/>.
