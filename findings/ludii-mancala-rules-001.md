---
id: "ludii-mancala-rules-001"
name: "Ludii mancala rules"
batch_count: null
short_description: "Choosing the region with the most varied mancala rules barely beat guessing in simulations"
claim: "In 600 simulated histories, choosing the region with the most varied rules identified the starting region about 23% to 29% of the time across model settings. This null result was close to the 20% expected by chance and well below the planned 60% threshold."
claim_type: "null-result"
kind: "null-result"
topic: "lives"
subjects:
- "Rules (instructional materials)"
- "Ethiopian (culture or style)"
- "West African (general)"
- "Asian"
- "English (language)"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study compares published rule descriptions from Ludii and simulated histories. It examines no physical board."
human_remains: false
exposes_living_people: false
tested_on: "No real games were held out for the origin test. We knew the starting regions of 600 simulated histories. A separate control held out eight games from the Americas. It measured the share of West African matches across all eight, so there is no count of individual games explained."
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
  value: "202 descriptions of 201 games"
- label: "Origin test"
  value: "600 simulated histories across five regions"
- label: "Correct region"
  value: "About 23% to 29% by rule variety, against 20% by chance"
- label: "Target"
  value: "At least 60% correct"
- label: "Main weakness"
  value: "Nearly all the rules were recorded between 1890 and 2010 CE."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Test or benchmark"
    - "Correct guesses"
    - "Basis"
    rows:
    - - "Random guess"
      - "20%"
      - "Five possible regions"
    - - "Most varied rules"
      - "About 23% to 29%"
      - "600 simulated histories"
    - - "Minimum to pass"
      - "60%"
      - "Study plan"
    mark:
    - 2
    caption: "We knew where each simulated game began. The range shows how often rule variety identified that region under different assumptions about rule changes and borrowing. No setting reached the target."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Ludii / Digital Ludeme Project games database, version 1.3.14. The language comparison used Glottolog language locations and families (glottolog-cldf) on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Ludii / Digital Ludeme Project games database, version 1.3.14. The language comparison used Glottolog language locations and families (glottolog-cldf) on 2026-12-23."
  release: ""
  license: "Ludii / Digital Ludeme Project lists CC BY-NC-ND 4.0. The data notes list CC BY 4.0 for Glottolog. The table gives aggregate results only."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Alex de Voogt (2021), Misconceptions in the History of Mancala Games: Antiquity and Ubiquity, DOI 10.2478/bgs-2021-0001. We read this review of early evidence and historical links between games."
  - "Thierry Depaulis (2024), Early Mancala and Tāb Boards Found in Israel (and in Some Other Countries), DOI 10.2478/bgs-2024-0002. We read the assessment of early boards and possible origins."
  result: "Depaulis came closest to the proposal we tested. Depaulis considered an Ethiopian origin very likely, citing possible early mancala boards in Eritrea. De Voogt cautioned that rows of holes rarely identify a game on their own. De Voogt argued that different kinds of mancala have separate histories. These readings cannot establish whether anyone had already tested rule variety worldwide. The search terms and languages are unknown."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

The rules we compared left mancala’s birthplace unresolved. In simulations, choosing the region with the most varied rules barely beat guessing.

## Introduction

In mancala, players drop seeds one by one into holes. In Borneo’s Papan Dakon, if your last seed lands in an occupied hole, you can pick up its contents and continue.

Thierry Depaulis considers an Ethiopian origin very likely. Wherever mancala began, players there may have had longer to invent new rules.

## Methods

We compared 202 descriptions of 201 games in Ludii. An AI read the rules in random order with names and places hidden. Local words sometimes gave a game away. No specialist checked the AI’s reading. We counted differences between games using our checklist and Ludii’s less detailed one. The main sample included two-row, three-row and circular boards.

Our main control used 600 simulated histories. Each game began in one of five regions and spread between places in the records. Rules could change. In some simulations neighbors could borrow moves. From equal samples, we chose the region where rules differed most. The plan required at least 60% correct guesses.

## Results

Depending on the model settings, we chose correctly about 23% to 29% of the time. Random guessing would average 20%. We set aside this method for the recorded games.

Nearby games tended to share more rules on both checklists. Alex de Voogt describes a link between West African and Caribbean games through the transatlantic slave trade. For each of eight games from the Americas, we found the five closest matches in Africa and Asia. West Africa supplied 60% of those matches on our checklist and 33% on Ludii’s. We expected about 25% by chance. Only our checklist passed this control.

We grouped the Horn of Africa with Arab lands and Turkey. We compared this group and other African groups with games elsewhere in Asia. We drew nine games per comparison group. The combined group came closest in 35% of draws on our checklist and 71% on Ludii’s. Neither reached the 95% required to support an Ethiopian origin.

## Discussion

Nearly all records date from 1890 to 2010 CE. The model may miss other ways games spread. We skipped a planned separate test with shuffled places. An Ethiopian origin remains possible.

After seeing the results, we checked where players could pick up more seeds and continue. This move was more common in the Horn and the rest of Asia than in Arab lands and Turkey. Players could have invented this move independently. Most Horn descriptions cite Richard Pankhurst’s 1971 article. We cannot separate local play from how it was recorded. The authors may have other evidence. We have not contacted them.

A dated description of play from Ethiopia, Arabia or India before about 1000 CE would help most.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/mancala-tree/>.
