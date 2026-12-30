---
id: "sung-scales-step-order-001"
name: "ModellingScaleEvolution scale collection"
batch_count: null
short_description: "In 456 sung scales, shuffling the steps made near matches to fourths, fifths and octaves less common"
claim: "Across 456 sung scales, gaps near fourths, fifths and octaves were more common in the original order than in shuffles of each scale's steps (planned test, g = 0.94, z = 14.6). The z score overstates the evidence for this candidate effect because nearly even scales often passed a simpler test."
claim_type: "confirmation"
kind: "technique"
topic: "craft"
subjects:
- "Ethnomusicology"
- "Music theory"
- "Musical performances"
- "Musical instruments"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The analysis uses published measurements of musical scales. It compares the order of steps in those data with shuffled orders."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. The planned test used all 456 eligible sung scales."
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
- "ModellingScaleEvolution"
- "Database of Musical Scales (DaMuSc)"
summary_rows:
- label: "Sample"
  value: "456 scales from recorded singing"
- label: "Original order"
  value: "1,523 gaps near a fourth, fifth or octave"
- label: "Shuffled steps"
  value: "About 1,140 matches on average"
- label: "Later count"
  value: "34% more matches overall in the original order"
- label: "Main weakness"
  value: "Nearly even spacing often fooled the simpler test. Listeners may also have favoured familiar notes."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Sample or test"
    - "Measure"
    - "Result"
    - "Comparison"
    rows:
    - - "456 sung scales"
      - "Matches in original order"
      - "1,523"
      - "34% above shuffle average"
    - - "Same scales"
      - "Average after shuffling"
      - "About 1,140"
      - "Same steps in each scale"
    - - "Sung scales"
      - "Above own shuffle average"
      - "78%"
      - "Ties excluded"
    - - "Planned test"
      - "Preference score (g)"
      - "0.94"
      - "Closer matches count more"
    - - "Random orders"
      - "False alarms"
      - "5.5%"
      - "5% expected in 200 trials"
    - - "Orders favouring alternating steps"
      - "False alarms"
      - "4.5%"
      - "5% expected in 200 trials"
    - - "Nearly even spacing"
      - "False alarms by batch"
      - "60% to 72%"
      - "5% threshold"
    - - "Nearly even spacing"
      - "Mean preference score (g)"
      - "About 0.10"
      - "At most 0.24 in 75 trials"
    mark:
    - 1
    - 2
    - 4
    - 7
    - 8
    caption: "A match spans at least two steps and falls within 30 cents of a fourth, fifth or octave. We skipped the full range of each scale. We counted matches after the planned test. We used a less strict rule to measure false alarms."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "McBride, Brown, Phillips, Savage and Tlusty, arXiv 2408.12633. We used the combined ModellingScaleEvolution collection, version 0c0d27e. It includes scales from DaMuSc, documented by McBride, Passmore and Tlusty (2023), PLOS ONE 18(12) e0284851. The separate DaMuSc copy was version 9a4589b."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "McBride, Brown, Phillips, Savage and Tlusty, arXiv 2408.12633. We used the combined ModellingScaleEvolution collection, version 0c0d27e. It includes scales from DaMuSc, documented by McBride, Passmore and Tlusty (2023), PLOS ONE 18(12) e0284851. The separate DaMuSc copy was version 9a4589b."
  release: ""
  license: "DaMuSc data are CC BY 4.0. ModellingScaleEvolution has no licence recorded in our notes. This entry gives only aggregate results."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "McBride, Passmore and Tlusty (2023), PLOS ONE 18(12) e0284851. The version read was arXiv 2108.00842, on shuffling steps in measured scales."
  - "McBride, Brown, Phillips, Savage and Tlusty, arXiv 2408.12633, on models of step sizes and gaps between notes."
  - "Brown, Phillips, Husein and McBride (2025), DOI 10.1057/s41599-025-04881-1, on pitch spacing in traditional vocal music. Only a search summary was available."
  result: "McBride, Passmore and Tlusty shuffled steps in 162 measured tunings, mostly from instruments. McBride and colleagues also reported a weak tendency towards these gaps in sung scales. The review found no earlier test that shuffled each scale's own steps in the larger sung sample. The notes do not list the search terms or languages. We could not check the full methods of the 2025 study."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
Across 456 sung scales, we found 34% more gaps near a fourth, fifth or octave in the original step order than after shuffling. Nearly even spacing can produce a similar pattern, so we cannot tell whether singers favoured these gaps.

## Introduction
A scale lists a song's distinct notes from low to high. Each gap between neighbours is a step. An octave runs from one C on a piano to the next C up. A fourth is just under half an octave and a fifth just over half.

McBride and colleagues had already found a weak tendency towards these gaps in sung scales. In 2023, McBride, Passmore and Tlusty shuffled steps in 162 measured tunings, mostly from instruments. We applied that comparison to a larger sample of sung scales.

## Methods
We used published scales with at least three steps. Our main control shuffled the steps within each scale. This kept every step size and the total range. We examined gaps spanning at least two steps. We skipped the full range because shuffling cannot change it.

We set the test rules in advance. We gave closer matches more weight and allowed for large and small steps to alternate. We also moved all three target gaps up or down together to see where the fit was best.

## Results
The planned test gave a score of 0.94 for how strongly the original orders favoured the targets. Zero would mean no preference. The fit was best at or very near the three targets. The pattern appeared in all eight regions with enough songs to test.

Afterwards we counted gaps within 30 cents of any target. Cents measure pitch distance, with 1,200 to an octave. We counted 1,523 matches across the scales, against about 1,140 on average after shuffling. This separate count gave the 34% difference.

We also tried a simulation after seeing the results. We started with evenly spaced notes and nudged their pitches. We used a simpler rule with a 5% threshold. We built in no preference, yet the test flagged one in 60% to 72% of trials across batches. Even the highest score in 75 trials was only 0.24.

## Discussion
These false alarms weaken the statistical evidence. Singing together or copying instruments could also explain the pattern. Songs travel, so regions may share musical traditions.

Listeners choosing which pitches to count might favour familiar gaps. We could not check how researchers identified notes in the largest song collection. The authors may have reasons for their choices that we cannot see. We have not contacted them. A further test would let software alone pick the notes from the original recordings and repeat the comparison.

AI helped read the sources and draft this entry. No specialist has reviewed the analysis.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/music-scales/>.
