---
id: "iliad-odyssey-001"
name: "Iliad and Odyssey"
batch_count: null
short_description: "The Iliad and the Odyssey are close in rhythm, but the tests could not tell whether one poet composed both"
claim: "The small-word test gave no verdict on authorship because the combined Greek and Latin control scored 81%, below the preset 85% threshold. With speech and narration combined, the rhythm gap between the epics was 0.08 (95% range 0.04 to 0.13), close to the 0.09 gap between the halves of the Iliad."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Ancient Greek (culture or style)"
- "Greek alphabet"
- "Epic poems"
- "Latin (language)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We compared digital editions of Greek and Latin poems, tables of Greek verse rhythm and lists of lines spoken by characters. The claim concerns the texts as a whole."
human_remains: false
exposes_living_people: false
tested_on: "We held out no texts or words for an independent test of authorship. In a separate exploratory check, we left out one book at a time. Small words correctly identified the source poem for 23 of 24 books of the Iliad and 22 of 24 books of the Odyssey."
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
- "urn:cts:greekLit:tlg0012.tlg001.perseus-grc2"
- "urn:cts:greekLit:tlg0012.tlg002.perseus-grc2"
summary_rows:
- label: "Question"
  value: "Did one poet compose both epics?"
- label: "Small-word control"
  value: "Pairs by the same poet came closer in 81% of comparisons across Greek and Latin. We required 85%."
- label: "Rhythm"
  value: "The two epics were the closest pair among nine Greek poems when speech and narration were counted together."
- label: "Main weakness"
  value: "The rhythm test used just one comparison pair attributed to a single poet. Both works are traditionally credited to Hesiod."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/iliad-odyssey-001/comparison.csv", "rows": "row", "value": ["value"], "range": ["low", "high"], "log": true}
    x_label: "Difference in rhythm (bar: 95% range)"
    mark: [2]
    log: true
    rows:
      - "Two halves of the Odyssey"
      - "Iliad and Odyssey"
      - "Two halves of the Iliad"
      - "Works and Days and the Shield"
      - "Theogony and Works and Days"
    series:
      - label: "Difference"
        values: [0.03, 0.08, 0.09, 0.43, 2]
        low: [null, 0.04, null, null, null]
        high: [null, 0.13, null, null, null]
  table:
    columns:
    - "Test"
    - "Comparison"
    - "Result"
    - "Reference"
    rows:
    - - "Small words"
      - "How often did the pair by one poet match more closely?"
      - "81%"
      - "At least 85% required"
    - - "Rhythm"
      - "First and second halves of the Odyssey"
      - "0.03"
      - "Within one poem"
    - - "Rhythm"
      - "Iliad and Odyssey"
      - "0.08"
      - "95% range 0.04 to 0.13"
    - - "Rhythm"
      - "First and second halves of the Iliad"
      - "0.09"
      - "Within one poem"
    - - "Rhythm"
      - "Works and Days vs. Shield"
      - "0.43"
      - "Next closest pair"
    - - "Rhythm"
      - "Theogony vs. Works and Days"
      - "2.0"
      - "Both traditionally attributed to Hesiod"
    mark:
    - 1
    - 3
    - 4
    caption: "The Greek and Latin word test compared pairs by one poet with pairs by different poets. It excluded lines marked as speech. The rhythm scores use SEDES tables and combine speech and narration. Scores near zero mean similar rhythms."
reproduce:
  command: null
  files:
    - path: findings/code/iliad-odyssey-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We accessed all datasets on 2026-12-23. The texts came from the Perseus Digital Library and Open Greek and Latin’s First1KGreek. SEDES revision b4de03d supplied Greek texts and metre tables. DICES revision 2badeef supplied speech ranges from release 1_0."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We accessed all datasets on 2026-12-23. The texts came from the Perseus Digital Library and Open Greek and Latin’s First1KGreek. SEDES revision b4de03d supplied Greek texts and metre tables. DICES revision 2badeef supplied speech ranges from release 1_0."
  release: ""
  license: "The DICES token record lists Perseus texts as CC BY-SA 4.0. We have not verified that for every edition. The two First1KGreek texts of Nicander used here list CC BY-SA 4.0. For SEDES and the DICES speech data, licence not recorded in our notes. The MIT licence covers DICES code."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Dietmar Najock (1995), Letter-Distribution and Authorship in Early Greek Epics, Revue Informatique et Statistique dans les Sciences humaines 31. A study grouping passages by letter counts."
  - "John Pavlopoulos and Maria Konstantinidou (2022, online), Computational authorship analysis of the Homeric poems, DOI 10.1007/s42803-022-00046-7. A study identifying the source poem of passages from letter patterns."
  - "Tuffin and Martindale (1996), If Homer is the poet of the Iliad, then he may not be the poet of the Odyssey. Library catalogue record only."
  result: "Najock found that the books mostly grouped by poem. The closest comparison was the passage test by Pavlopoulos and Konstantinidou. Their model identified the source poem for most test passages. That leaves open how much one poet’s style can vary between works. We saw only the catalogue record for Tuffin and Martindale, so we could not assess their evidence. The notes record material in English and French but do not give the search languages. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

With speech and narration together, the *Iliad* and the *Odyssey* differed in rhythm about as much as the two halves of the *Iliad*. Neither rhythm nor word counts could tell us whether one poet composed both epics.

## Introduction

Dietmar Najock found that letter counts grouped most books by epic. John Pavlopoulos and Maria Konstantinidou used letter patterns to identify which poem a passage came from. How much might a single poet’s habits change between stories?

## Methods

We counted the equivalents of small words like “and” and “from” in 13 Greek and 14 Latin works. We used stretches of about 150 lines. The main test excluded lines marked as speech.

Our main control compared pairs of works by one poet with pairs by different poets. We combined Greek and Latin scores on a common scale. We set the threshold in advance. The pair by one poet had to come closer at least 85% of the time.

In nine Greek poems we also measured metre, the pattern of long and short syllables in a line. We tracked these patterns and where words began. We gave more weight to habits that varied little within poems and subtracted the gap expected by chance. Smaller scores mean closer rhythms.

An AI read the studies and analysed the poems with software. No specialist checked the analysis.

## Results

The combined result was 81%. Greek alone exceeded 85%. Latin alone fell short. Virgil’s *Eclogues* and *Aeneid* were farther apart than most pairs by different poets. We counted unmarked dialogue in the *Eclogues*. The *Punica* by Virgil’s imitator Silius came about as close to the *Aeneid* as the *Odyssey* did to the *Iliad*.

With speech and narration combined, the *Iliad* and the *Odyssey* were the closest pair in rhythm. Their gap was 0.08 (95% range 0.04 to 0.13). The halves of the *Iliad* scored 0.09. With narration alone, the gap between the epics exceeded the gap between those halves.

## Discussion

We planned the rhythm test in advance. We chose the book, passage and quarter comparisons after seeing results. Quarters from the same epic were closer in rhythm on average than quarters from different epics.

Only one other pair helped us gauge how much a poet’s rhythm might vary. Tradition credits both the *Theogony* and *Works and Days* to Hesiod. We cannot tell how typical their large gap is.

One poet, two poets trained in the same tradition or a shared editor could explain the close rhythms. How often do other poets keep such similar rhythms across long poems on different subjects? Can imitators come as close?

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/homer-hands/>.
