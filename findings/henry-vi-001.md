---
id: "henry-vi-001"
name: "Henry VI, Parts 1, 2 and 3"
batch_count: null
short_description: "Word counts support earlier work suggesting Shakespeare had help on Henry VI, Parts 1 and 3"
claim: "Among scenes of at least 250 words, the test flagged 7 of 25 in Henry VI, Part 1 and 10 of 24 in Part 3, against 4 of 449 in 26 undisputed plays. The word counts offer candidate confirmation of shared authorship in Parts 1 and 3 without identifying a collaborator."
claim_type: "confirmation"
kind: "same-maker"
topic: "language"
subjects:
- "Elizabethan"
- "Early Modern English (language)"
- "Plays (literary genre)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns the wording of the plays. We used published digital transcriptions from the Text Creation Partnership, including Shakespeare’s First Folio."
human_remains: false
exposes_living_people: false
tested_on: "We claim no new reading. We held out five accepted collaborations while choosing the rules. They were Henry VIII, The Two Noble Kinsmen, Timon of Athens, Pericles and Titus Andronicus. The first count agreed with the usual division between writers in 49 of 53 decisions. It left most scenes in Pericles and Titus Andronicus undecided. We then tested all three Henry VI plays once with both counts. We cannot score those decisions for accuracy because the authorship of the scenes is disputed."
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
- "Text Creation Partnership A11954 (Shakespeare’s First Folio)"
summary_rows:
- label: "Part 1"
  value: "Both counts favoured the other playwrights in 7 of 25 scenes."
- label: "Part 2"
  value: "Only 2 of 21 scenes stood out. The evidence is weak."
- label: "Part 3"
  value: "Both counts favoured the other playwrights in 10 of 24 scenes. The rest were inconclusive."
- label: "Comparison"
  value: "The test flagged 4 of 449 scenes across 26 undisputed plays. Each flag came from a different play."
- label: "Main weakness"
  value: "None of the undisputed plays was quite as early as Henry VI."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/henry-vi-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Scenes flagged (%)"
    unit: "%"
    mark: [1, 3]
    rows:
      - "Henry VI, Part 1 (7 of 25)"
      - "Henry VI, Part 2 (2 of 21)"
      - "Henry VI, Part 3 (10 of 24)"
      - "26 undisputed plays (4 of 449)"
    series:
      - label: "Scenes flagged"
        values: [28, 9.5, 41.7, 0.9]
  table:
    columns:
    - "Play or group"
    - "Scenes tested"
    - "Scenes flagged"
    rows:
    - - "Henry VI, Part 1"
      - "25"
      - "7"
    - - "Henry VI, Part 2"
      - "21"
      - "2"
    - - "Henry VI, Part 3"
      - "24"
      - "10"
    - - "26 undisputed plays"
      - "449"
      - "4"
    mark:
    - 1
    - 3
    caption: "We tested scenes of at least 250 words. A flag means both counts favoured the five early playwrights as a group over Shakespeare. No undisputed play had more than one flag. With names shuffled, the first count performed near chance."
reproduce:
  command: null
  files:
    - path: findings/code/henry-vi-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "On 2026-12-23 we used the Text Creation Partnership play texts and catalogue. PlayShakespeare supplied scene numbers and helped us match old spellings. The Renaissance Drama Corpus listed authors and play dates. For Henry VIII we drew on James Spedding’s scene assignments as listed by Petr Plecháč. For the other collaborations we used the Wikipedia articles listed below."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "On 2026-12-23 we used the Text Creation Partnership play texts and catalogue. PlayShakespeare supplied scene numbers and helped us match old spellings. The Renaissance Drama Corpus listed authors and play dates. For Henry VIII we drew on James Spedding’s scene assignments as listed by Petr Plecháč. For the other collaborations we used the Wikipedia articles listed below."
  release: ""
  license: "The Text Creation Partnership play texts are public domain (CC0). PlayShakespeare uses the GNU Free Documentation License 1.3 or later. The Wikipedia articles carry the Creative Commons Attribution-ShareAlike 4.0 licence. For the Text Creation Partnership catalogue and the Renaissance Drama Corpus play list, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Petr Plecháč (2019), a study of frequent words and rhythms in Henry VIII by Shakespeare and Fletcher."
  - "Santiago Segarra and colleagues (2016). The notes record reading the sections on accuracy and the plays under study but give no title."
  - "Wikipedia articles on The Two Noble Kinsmen, Timon of Athens, Pericles, Prince of Tyre and the authorship of Titus Andronicus, consulted for the usual divisions between writers."
  result: "The notes document selected reading in English. They give no title for the Segarra study and record no wider search in print or other languages. The closest comparison comes from Stylometric Analysis of Early Modern Period English Plays by Mark Eisen and colleagues. They ranked Shakespeare first and Marlowe second in each Henry VI play as a whole and argued for Marlowe’s involvement. Our scene counts also rely on common words, so the evidence overlaps."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In *Henry VI, Part 3*, 10 of the 24 scenes we tested sounded unlike Shakespeare. The pattern in Parts 1 and 3 supports earlier suggestions of shared authorship, though we cannot tell who helped.

## Introduction

When King Henry finds the Duke of York on his throne, he uses “and” twice in one question. A single line tells us little about its author. Across a whole scene, writers differ in how often they use words like “and”, “the” and “of”.

Mark Eisen and colleagues studied which common words appear near one another. They ranked Shakespeare first and Christopher Marlowe second in each *Henry VI* play as a whole. They argued that Marlowe contributed. Would individual scenes stand out?

## Methods

An AI read published transcriptions of the plays. No specialist checked that reading. We counted words in the dialogue and compared Shakespeare with five early playwrights as a group, including Marlowe.

The first count tracked forms such as “hath” and “’em” that printers or copyists could change. The second dropped those clues and counted word pairs too. We tested scenes of at least 250 words. We flagged a scene only if the first count strongly favoured the group and the second agreed.

For our main control we used 26 plays widely accepted as Shakespeare’s alone. Each time, we left the whole play out when learning the writers’ habits. We tried 48 settings on known plays and fixed the rules before testing the collaborations and disputed plays.

## Results

The test flagged 4 of 449 control scenes, each in a different play. With authors’ names shuffled, the first count performed near chance.

In *Henry VI*, the test flagged 7 of 25 scenes in Part 1, 2 of 21 in Part 2 and 10 of 24 in Part 3. The opening and closing scenes of Part 3 both stood out. The test could not decide on any of the unflagged scenes in Part 3.

We see evidence for shared authorship in Parts 1 and 3. The evidence for Part 2 is weak.

## Discussion

We had few plays by each early writer. Against Marlowe alone, the test could not decide on 45% of Shakespeare’s scenes of at least 1,000 words.

Against all other writers together, the test gave firm answers for just under half of those long scenes. That missed our target. In a separate test, the only choices were Shakespeare and John Fletcher. The test credited Shakespeare with 80% of George Chapman’s passages.

After seeing the results, we tried again using only Shakespeare plays written up to about 1600. The counts stayed the same. None of the undisputed plays was quite as early as *Henry VI*. More undisputed plays from 1588 to 1592 could help distinguish a collaborator from a young Shakespeare imitating Marlowe.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/shakespeare-helpers/>.
