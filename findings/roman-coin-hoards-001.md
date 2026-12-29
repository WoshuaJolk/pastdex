---
id: "roman-coin-hoards-001"
name: "Coin Hoards of the Roman Empire"
batch_count: null
short_description: "A search of Roman coin hoards missed 4 of 8 known crises and found no clear sign of an unrecorded one"
claim: "A blind search of 8,122 Roman coin hoards found 29 clusters in place and time, none with convincing evidence of an unrecorded crisis. This null result is weak because the search detected only 4 of 8 known crises, below the preset minimum of 5."
claim_type: "null-result"
kind: "null-result"
topic: "power"
subjects:
- "Imperial (Roman)"
- "Coins (money)"
- "Wars"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "The entry gives regional totals from published records and reveals no individual hoard location."
provenance: "no-object"
provenance_note: "We compared regional patterns in the University of Oxford’s published hoard records with events in Wikidata. We make no claim about an individual object."
human_remains: false
exposes_living_people: false
tested_on: "No hoards were held out. The search ran without information about wars. It detected 4 of the 8 known crises chosen in advance to test it."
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
- label: "Records searched"
  value: "8,122 Roman coin hoards"
- label: "Groups found"
  value: "29 clusters after removing overlaps"
- label: "Without a listed conflict"
  value: "16 clusters. On review, 5 had plausible links to recorded fighting."
- label: "Main weakness"
  value: "The search detected only 4 of 8 known crises and missed all those on the list before AD 200."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Check"
    - "Observed"
    - "Benchmark"
    - "Outcome"
    rows:
    - - "Known crises detected"
      - "4 of 8"
      - "At least 5 of 8"
      - "Failed"
    - - "Shuffled searches with a false alarm"
      - "2.3%"
      - "At most 10%"
      - "Passed"
    - - "Clusters near a listed conflict"
      - "45%"
      - "28% expected by chance"
      - "Depends on the chance estimate"
    mark:
    - 1
    caption: "We set both pass marks in advance. We counted overlapping groups when checking for known crises. We used the 29 groups left after removing overlaps for the Wikidata comparison."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "University of Oxford, Coin Hoards of the Roman Empire (CHRE), accessed 23 December 2026. The analysis on 23 December 2026 used 436 battles, sieges, revolts and military operations from Wikidata."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "University of Oxford, Coin Hoards of the Roman Empire (CHRE), accessed 23 December 2026. The analysis on 23 December 2026 used 436 battles, sieges, revolts and military operations from Wikidata."
  release: ""
  license: "Coin Hoards of the Roman Empire (CHRE), CC BY-NC-SA 4.0. Wikidata, CC0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Cristian Găzdac and Adrian-Daniel Stan (2026), Why Did They Not Recover the Hoards? Insecurity in the Roman Empire. Searched the paper for a statistical test."
  - "Johan van Heesch (2020), Coin Hoards as Evidence of Tragedies. Some General Remarks on the North of Gaul (3rd Century AD). Abstract only."
  - "John Creighton (2014), The Supply and Movement of Denarii in Roman Britain. Selected passages only."
  - "Study of the coin hoards at Conimbriga. Abstract seen indirectly through a search summary."
  - "Encyclopedia entries and a page on Caracalla’s inscriptions, checked for recorded conflicts missing from the event list."
  result: "Găzdac and Stan came closest. They started with known crises and mapped hoards from the same database. We found no statistical test in their paper. They may have reasons for their approach that we cannot see. We have not contacted the authors. Van Heesch suggested that invasions could explain why silver hoards went unclaimed in northwestern Gaul. The summary of the Conimbriga study suggested that two hoards were buried later than their coins implied. We could not use the Portable Antiquities Scheme because its search blocked automated access. The notes do not say which languages or print catalogues the search covered."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We searched records of 8,122 buried collections of Roman coins, called hoards, for signs of an unrecorded crisis. We found no clear case, but the search also missed half the known crises we used to test it.

## Introduction

People fleeing a war might bury their savings and never return for them. Could we tell from the coins if many families fled at once? The newest coin sets the earliest possible date for burial. Its owner could have kept it for decades.

Găzdac and Stan mapped hoards from times of known crises. We asked whether the hoards alone could tell us where and when to look.

## Methods

We searched Oxford’s Coin Hoards of the Roman Empire without telling the program about wars. We looked for places where an unusually large share of hoards had their newest coins dated to the same few years. We allowed for years when such dates were common across the empire. If the newest coin had several possible dates, we split the hoard’s count evenly across those years.

Our main control was a list of eight known crises. We set a minimum of five detections in advance. To measure false alarms, we kept places fixed and shuffled dates within 30-year periods.

We also compared the groups with 436 events from Wikidata. To estimate chance matches, we gave each group a random place and date drawn separately from the hoard records.

## Results

The search detected four known crises, even counting overlapping groups. It picked up fighting in Gaul in the AD 260s but missed every crisis on our list before AD 200. We found at least one group in 2.3% of searches with shuffled dates.

After we removed overlaps, 29 groups remained. Of these, 45% fell near a listed conflict in place and time, against 28% expected by chance. Three other ways of estimating chance gave weaker evidence of a link. On review, five of the 16 unmatched groups had plausible links to recorded fighting.

In northern Gaul, the estimated count rose from about 2 hoards in AD 230–234 to about 33 in AD 235–239. Most coins were old bronze.

## Discussion

We see only hoards that people left behind and others later found and reported. In the AD 100s, 50% to 60% of hoards had dates too imprecise to use. A crisis could easily have escaped us.

After seeing the groups, we checked whether local counts rose and whether the supply of bronze changed. We judged possible explanations by hand. A shortage of new bronze could make burials years apart look simultaneous. Independent dates for about a dozen northern Gaul hoards could test this. Seeds from the same pits could provide those dates.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/coin-hoards/>.
