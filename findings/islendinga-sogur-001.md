---
id: "islendinga-sogur-001"
name: "Íslendinga sögur (Sagas of Icelanders)"
batch_count: null
short_description: "Links between names in Icelandic sagas could not tell us whether the people lived"
claim: "Links between nearby names gave no reliable test of whether people in the Íslendinga sögur lived. Of four measures rechecked across five settings, the triangle rate best separated older and later sagas (AUC 0.71 in the longest passages, with only 15 later passages)."
claim_type: "null-result"
kind: "null-result"
topic: "lives"
subjects:
- "Icelandic (culture or style)"
- "Medieval (European)"
- "Icelandic (language)"
- "Narratives (literary works)"
- "Chronicles"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We compared digital texts from the Icelandic Saga Database and MIcePaHC. The finding concerns patterns across works and does not depend on any particular manuscript."
human_remains: false
exposes_living_people: false
tested_on: "We held out no sagas or passages for an independent network test. We repeated comparisons with Sturlunga by leaving out one comparison book at a time. A separate name test distinguished held-out samples of 40 men each from Landnámabók and Sturlunga (AUC 0.99). It scored groups and did not identify individual men."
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
- label: "Main comparison"
  value: "24 older and 14 later sagas supplied 7,000-word passages."
- label: "Historical control"
  value: "Sturlunga named a median of 111 people per passage, against 45 in older sagas and 38 in later ones."
- label: "Strongest saga result"
  value: "The older passage had the higher triangle rate in about 71% of pairs at the longest length. Only 15 later passages qualified."
- label: "Main weakness"
  value: "One chronicle served as the main historical control. Later sagas could preserve real memories."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/islendinga-sogur-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "How often the first group ranked higher (AUC)"
    line: {"at": 0.5, "label": "Chance"}
    mark: [1, 2, 3, 4, 5]
    rows:
      - "Triangles, 7,000 words: older and later sagas"
      - "Triangles, 14,000 words: older and later sagas"
      - "People: Sturlunga and older sagas"
      - "People: Sturlunga and later sagas"
      - "People: Sturlunga and Heimskringla"
      - "People: Sturlunga and later prose"
      - "Link counts: Sturlunga and later prose"
    series:
      - label: "AUC"
        values: [0.67, 0.71, 0.95, 0.94, 0.95, 1, 0.6]
  table:
    columns:
    - "First group"
    - "Compared with"
    - "Measure"
    - "Pair score (AUC)"
    rows:
    - - "Older sagas"
      - "Later sagas"
      - "Triangle rate, 7,000 words"
      - "0.67"
    - - "Older sagas"
      - "Later sagas"
      - "Triangle rate, 14,000 words"
      - "0.71"
    - - "Sturlunga"
      - "Older sagas"
      - "Number of people"
      - "0.95"
    - - "Sturlunga"
      - "Later sagas"
      - "Number of people"
      - "0.94"
    - - "Sturlunga"
      - "Heimskringla"
      - "Number of people"
      - "0.95"
    - - "Sturlunga"
      - "Later prose, mostly novels"
      - "Number of people"
      - "1.00"
    - - "Sturlunga"
      - "Later prose, mostly novels"
      - "Similarity in link counts"
      - "0.60"
    - - "Chance"
      - "Any comparison"
      - "Random choice"
      - "0.50"
    mark:
    - 1
    - 2
    - 3
    - 4
    - 5
    caption: "AUC measures how often the passage from the first group ranked higher. Ties count half. Only 15 later passages qualified at 14,000 words. The other tests used 7,000 words. Texts came from the Icelandic Saga Database and MIcePaHC."
reproduce:
  command: null
  files:
    - path: findings/code/islendinga-sogur-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We accessed the texts on 2026-12-23. The Icelandic Saga Database supplied the sagas. MIcePaHC supplied Sturlunga, Heimskringla, Landnámabók and six later Icelandic prose works. We used BÍN, the Icelandic inflection database, to match forms of names."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We accessed the texts on 2026-12-23. The Icelandic Saga Database supplied the sagas. MIcePaHC supplied Sturlunga, Heimskringla, Landnámabók and six later Icelandic prose works. We used BÍN, the Icelandic inflection database, to match forms of names."
  release: ""
  license: "The Icelandic Saga Database lists the saga texts as public domain. MIcePaHC (licence not recorded in our notes). The documentation for BÍN lists CC BY-SA 4.0 for the database."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "P. Mac Carron and R. Kenna (2013), Network analysis of the Íslendinga sögur – the Sagas of Icelanders. The authors mapped relationships by hand in 18 sagas."
  - "A. J. Holanda and colleagues (2017), Character Networks and Book Genre Classification. The authors compared four novels with four biographies."
  result: "Mac Carron and Kenna found lifelike social networks in the sagas. They cautioned that this could not settle whether the people lived. They did not use Sturlunga or a separate group of later sagas as controls. Holanda and colleagues found that network patterns did not reliably distinguish novels from biographies. Neither paper made the same Icelandic comparisons. The notes document only these two studies of networks. They give no search languages or coverage of print scholarship. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Links between nearby names followed similar patterns in older and later Icelandic sagas. The links alone could not tell us whether the people lived.

## Introduction

In the opening chapter of *Brennu-Njáls saga*, Hallgerður plays at a feast. Her father sits beside his brother. Link each pair of names and a triangle appears.

In 2013, Mac Carron and Kenna found lifelike networks in 18 sagas. They cautioned that realism alone could not establish historical truth. Would older sagas resemble a chronicle more closely than later sagas did?

## Methods

Our main control was *Sturlunga*, a chronicle of Icelanders who lived in the 12th and 13th centuries CE. We also used *Heimskringla*, a history of kings, and six later Icelandic works, mostly novels.

Traditional dates place the later sagas after 1300 CE. Some scholars consider them largely invented.

A program linked names within 30 words of each other in passages of 7,000 words. Both counts included punctuation. Of 27 older sagas, 24 supplied full passages, as did all 14 later sagas. An AI read the report and sample passages. No specialist checked the readings.

We tried seven measures. One counted how often a person's contacts were linked to each other, closing a triangle. Another asked whether linked people had similar numbers of connections. We paired passages across groups. The score, called AUC, tells how often the passage from the first group ranked higher. Ties count half. Chance scores 0.50.

## Results

The middle count was 111 people per passage in *Sturlunga*, 45 in older sagas and 38 in later ones. *Heimskringla* had 50. By head count, *Sturlunga* scored 0.95 against both *Heimskringla* and the older sagas.

Against later prose, *Sturlunga* scored 1.00 by head count and 0.60 for similarity in link counts.

We varied passage length and the distance between names. Of four measures rechecked across five settings, triangles best separated the saga groups. In the longest passages, the older saga had the higher triangle rate in about 71% of pairs. Only 15 later passages qualified.

## Discussion

Head counts separated *Sturlunga* even from another history. Its large cast may reflect storytelling style. Links per person and the leading character's share of links looked promising. After seeing the results, we adjusted for cast size. Scores against sagas and later prose were then near chance (0.41 to 0.64). We also checked repeated men's names afterwards. Both saga groups resembled the chronicle, though small samples could hide differences.

The program can merge namesakes or link strangers. In 2012, Daniel Sävborg questioned some traditional dates. Later writers could preserve genuine memories. An independent foreign chronicle might confirm a family tie beyond a later writer's knowledge.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/saga-networks/>.
