---
id: "pacific-navigation-dangers-1866-001"
name: "A List of the Reported Dangers to Navigation in the Pacific Ocean (1866)"
batch_count: null
short_description: "Eight pairs in an 1866 Pacific guide fit a possible copying pattern, against about two expected by chance"
claim: "Among 746 held-out entries in the 1866 U.S. Navy list, 8 pairs fit a pattern of possible copying errors, against 2.0 per shuffle (p ≈ 0.001). The Navy already suspected a printing error in entries 1319 and 1320, the only candidate pair with two phantom positions."
claim_type: "confirmation"
kind: "document-match"
topic: "ideas"
subjects:
- "American (North American)"
- "English (language)"
- "Lists (document genres)"
- "Navigation"
categories:
- "text-analysis"
- "machine-reading"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study compares positions in a published list. It uses the Bavarian State Library scan of the 1866 edition."
human_remains: false
exposes_living_people: false
tested_on: "We held out 746 usable entries south of 5° north for the pair test. The rule flagged 16 entries in 8 pairs. The test alone could not confirm copying for any of the 16."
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
- "Internet Archive 10059912bsb"
- "U.S. Navy Pacific list (1866), entries 236 and 237"
- "U.S. Navy Pacific list (1866), entries 804 and 813"
- "U.S. Navy Pacific list (1866), entries 937 and 939"
- "U.S. Navy Pacific list (1866), entries 1008 and 1009"
- "U.S. Navy Pacific list (1866), entries 1049 and 1050"
- "U.S. Navy Pacific list (1866), entries 1172 and 1173"
- "U.S. Navy Pacific list (1866), entries 1186 and 1187"
- "U.S. Navy Pacific list (1866), entries 1251 and 1264"
- "U.S. Navy Pacific list (1866), entries 1319 and 1320"
summary_rows:
- label: "Test sample"
  value: "746 usable entries south of 5° north, including reports near land"
- label: "Pairs matching the rule"
  value: "8 pairs observed, about 2 per shuffle"
- label: "Longitude"
  value: "6 pairs differed by about one degree. In 2 pairs, east and west were reversed."
- label: "Main weakness"
  value: "Separate hazards can fit the rule. Only one test pair had two phantom positions. The Navy already suspected a printing error in that pair."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/pacific-navigation-dangers-1866-001/comparison.csv", "rows": "row", "value": ["value", "comparison"], "log": true}
    x_label: "Number found (log scale)"
    mark: [1]
    log: true
    rows:
      - "Pairs among 746 held-out entries"
      - "Right coast, 32 controls"
      - "Right coast, 274 phantoms"
      - "Near land after reversing directions"
      - "Near land after a shift of 1 or 10 degrees"
    series:
      - label: "Found"
        values: [8, 15, 86, 39, 91]
      - label: "Expected by chance"
        values: [2, 8.8, 62, 36, 70]
  table:
    columns:
    - "Test"
    - "Observed"
    - "Expected by chance"
    rows:
    - - "Pairs among 746 held-out entries"
      - "8 pairs"
      - "2.0 pairs"
    - - "Coast east or west of 32 controls"
      - "15 positions"
      - "8.8 positions"
    - - "Coast east or west of 274 phantoms"
      - "86 positions"
      - "62 positions"
    - - "Near land after reversing east and west or north and south"
      - "39 positions"
      - "36 positions"
    - - "Near land after a shift of 1 or 10 degrees"
      - "91 positions"
      - "70 positions"
    mark:
    - 1
    caption: "We shuffled longitudes 5,000 times for the pair count. For coast tests, we moved positions north or south in deep water to estimate chance. The 32 phantoms with shared names formed a control. The last three rows cover 274 phantoms. A 1-degree shift worked no better than 1.25 degrees."
reproduce:
  command: null
  files:
    - path: findings/code/pacific-navigation-dangers-1866-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "U.S. Navy, Bureau of Navigation, A List of the Reported Dangers to Navigation in the Pacific Ocean (1866). Bavarian State Library scan, Internet Archive 10059912bsb. GSHHG 2.3.7 full-resolution shorelines and ETOPO 2022 ocean floor elevations."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "U.S. Navy, Bureau of Navigation, A List of the Reported Dangers to Navigation in the Pacific Ocean (1866). Bavarian State Library scan, Internet Archive 10059912bsb. GSHHG 2.3.7 full-resolution shorelines and ETOPO 2022 ocean floor elevations."
  release: ""
  license: "The source notes list the 1866 U.S. government text as public domain. For the scan, licence not recorded in our notes. GSHHG 2.3.7 carries the GNU Lesser General Public License, version 3 or later. For ETOPO 2022, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "U.S. Navy, Bureau of Navigation, 1866 Pacific list. The notes on entries 319 and 965 discuss earlier errors."
  - "Summaries of Henry Stommel’s Lost Islands (1984), a book about islands reported in error."
  result: "The Navy already described errors in reported positions. Stommel discussed both bad positions and printing mistakes, according to the summaries. A few searches found no comparable count. We did not read the full book. The search languages and coverage of print sources are unknown."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Eight pairs of positions in an 1866 Pacific guide fit a pattern that copying errors could produce. Randomly shuffling the longitudes gave about two pairs on average.

## Introduction

The U.S. Navy listed Massachusetts Island on consecutive lines. One digit puts entry 237 ten degrees west of entry 236. The Navy suspected a printing slip. Did other pairs look like this?

## Methods

An AI read the machine transcription and checked every matching pair against the scanned pages. No specialist checked the reading. Of 1,377 entries, 1,312 were usable. We took the first position in each.

We set the rule after reading the northern entries. Latitude (north or south) had to agree almost exactly. Longitude (east or west) had to differ by almost exactly 1 or 10 degrees or match with east and west reversed.

We then tested all 746 usable entries south of 5° north, including those near land. For the main control, we shuffled longitudes among entries at similar latitudes 5,000 times. This kept round numbers just as common.

We called a position a phantom if maps showed water at least 1,000 metres deep everywhere within 30 nautical miles. Merging likely repeats reduced 367 phantoms to 306.

Our first coastline check failed. Only 13 positions with suggested corrections lay in deep water. We also misread some corrections. Before the main comparison, we chose 32 phantoms that shared names with reports near land or shallow water. We estimated chance matches by shifting positions north or south in deep water.

## Results

Six pairs differed by about one degree of longitude. Two reversed east and west. Only one pair had two phantoms, entries 1319 and 1320. The Navy already suspected a printing error in that pair.

Of the 32 controls, 15 had a coast almost due east or west, against 8.8 expected. We looked half a degree to five degrees away. Among the remaining 274 phantoms, we found 86 matches, against about 62 expected.

## Discussion

Reversing east and west or north and south brought positions near land about as often as chance predicted. A shift of one degree worked no better than 1.25 degrees. This gave no separate evidence of a mistyped digit.

Separate hazards can fit the rule, so matches alone cannot confirm copying. Sailors could also misjudge longitude. The coastline test flagged patterns too often in random lists. Depth maps can miss small peaks. Most phantoms remain unexplained.

We noticed pairs with north and south reversed while reading. Those matches remain tentative.

The compilers may have had reasons we cannot see for listing both positions. We have not contacted them. Comparing the pairs with Reynolds’s 1828 list could show which version appeared first.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/phantom-islands/>.
