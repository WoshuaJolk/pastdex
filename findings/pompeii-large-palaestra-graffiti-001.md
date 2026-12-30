---
id: "pompeii-large-palaestra-graffiti-001"
name: "Graffiti of the Large Palaestra, Pompeii"
batch_count: null
short_description: "Evidence for copying at Pompeii’s Large Palaestra faded on a recount, though drawings still clustered"
claim: "The test for clustering by type at Pompeii’s Large Palaestra gave an overall null result after grouping entries by column and catalogue number and removing repeated wording (485 initial records, local shuffle p = 0.25). Drawings alone formed 108 nearby pairs against 81.5 expected, which leaves copying an open question."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Roman (ancient Italian culture or period)"
- "Latin (language)"
- "Graffiti (casual notations)"
- "Drawings (visual works)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns patterns in published Ancient Graffiti Project records. We used the column numbers and catalogue entries for the Large Palaestra at Pompeii."
human_remains: false
exposes_living_people: false
tested_on: "We held out no records for the copying test. We claim no new reading. An AI read 303 texts with locations hidden to check the classification rules, including fresh examples for the revised rules."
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
identifiers:
- "CIL IV 8555"
summary_rows:
- label: "Starting sample"
  value: "485 records from numbered columns at the Large Palaestra"
- label: "Overall result"
  value: "After grouping entries and removing repeats, about a quarter of local shuffles matched or exceeded the observed clustering."
- label: "Drawings alone"
  value: "After both checks, we counted 108 nearby pairs. The shuffles averaged 81.5."
- label: "Main weakness"
  value: "We chose to group entries after seeing the initial result. One catalogue number could cover work by different artists."
- label: "Test sensitivity"
  value: "The original test detected 20% simulated copying about 74% of the time. The target was 80%."
- label: "False alarms"
  value: "With no copying added, the original test gave a positive result in 4% to 5% of trials."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Graffiti tested"
    - "How we counted entries"
    - "Local shuffle p-value"
    rows:
    - - "All eligible kinds"
      - "Separate entries"
      - "0.0002"
    - - "All eligible kinds"
      - "Repeats removed"
      - "0.004"
    - - "All eligible kinds"
      - "Grouped, then repeats removed"
      - "0.25"
    - - "Drawings alone"
      - "Grouped, then repeats removed"
      - "0.003"
    mark:
    - 3
    - 4
    caption: "The p-value estimates how often local shuffles matched or exceeded the observed clustering. We grouped entries by column and catalogue number. The last row tests drawings alone, without adjustment for the other kinds tested."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Ancient Graffiti Project, Pompeii records, accessed 2026-12-23. Of 2,395 records, 485 came from numbered columns at the Large Palaestra."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Ancient Graffiti Project, Pompeii records, accessed 2026-12-23. Of 2,395 records, 485 came from numbered columns at the Large Palaestra."
  release: ""
  license: "Ancient Graffiti Project texts, CC BY-NC-SA 4.0. No images reproduced."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Polly Lohmann (2017), Private Inscriptions in Public Places? The Ambiguous Nature of Graffiti from Pompeian Houses. We read parts of this study."
  - "Eeva-Maria Viitanen, Laura Nissinen and Kalle Korhonen (2013), Street Activity, Dwellings and Wall Inscriptions in Ancient Pompeii: A Holistic Study of Neighbourhood Relations. We read parts of this study."
  result: "Lohmann came closest. The study found that graffiti clustered in entrances, atria and peristyles of Pompeian houses. Lohmann suggested that what people saw on a wall influenced what they added. Viitanen, Nissinen and Korhonen mapped wall writing in relation to street life. One search found no earlier statistical test of copying. The notes do not specify the search languages or service. We could not access a 2015 University of Texas dissertation on twelve buildings. Earlier tests may exist."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

At Pompeii’s Large Palaestra, the overall evidence for copying faded once we accounted for repeated wording and shared catalogue numbers. Drawings still clustered on the same or neighbouring columns.

## Introduction

Three faces once shared a groove on column 16. The Ancient Graffiti Project lists them separately under one old catalogue number, CIL IV 8555. That gives us three pairs of drawings even if one person drew all three.

Polly Lohmann suggested that what people saw on the walls of Pompeian houses influenced what they added. At the Palaestra, did graffiti of the same kind occur together more often than chance would predict?

## Methods

Of the 2,395 Pompeii records we examined, 485 came from numbered columns at the Palaestra. We used rules to label eight kinds of graffiti. An AI read 303 texts without seeing their locations to check the rules. No specialist checked those readings. The rules for greetings and dates failed at first. We revised them and they passed on fresh examples.

We counted pairs of the same kind on the same or neighbouring columns. Our main control shuffled entries among recorded spots within stretches of up to ten columns. This preserved broad differences between sides. We combined results for kinds with at least five examples.

We dropped entries that repeated a whole text or a word of four or more letters from a nearby entry we had already checked. In a further check, we grouped entries on each column by catalogue number before removing repeats. We ignored letters after the digits.

## Results

The initial result met our planned test for clustering. Even after we removed repeated wording, few shuffles matched or exceeded the observed pattern.

Grouping alone cut the count of nearby drawing pairs from 297 to 124. After both checks, about a quarter of shuffles matched or exceeded the overall pattern. Drawings alone still formed 108 nearby pairs, against an average of 81.5 in the shuffles.

## Discussion

Many nearby greetings repeated the same names. One writer could have signed twice. We tried grouping only after seeing the initial result. That step could hide exchanges between artists. The editors may have reasons for listing drawings separately that we cannot see. We have not contacted them or the study authors.

We compared nine ways of measuring clustering on shuffled walls and kept the original one. To simulate copying, we gave 20% of shuffled entries a neighbour’s labels. The original test detected this about 74% of the time, below our 80% target. Without simulated copying, it raised false alarms in 4% to 5% of trials.

A specialist could use photographs or sketches to identify drawings by the same person, with column numbers hidden. Would drawings by different people still cluster?

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/pompeii-walls/>.
