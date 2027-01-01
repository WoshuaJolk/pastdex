---
id: "mao-kun-map-001"
name: "Mao Kun map (Zheng He’s sailing chart), Wubei zhi, 1628 CE, Library of Congress g7821rm.gct00058"
batch_count: null
short_description: "A star reading on Zheng He’s chart may be too far north for Mombasa"
claim: "If the Canopy and the Guards were the same pair of stars measured when level, the chart’s seven fingers point north of the equator. Ibn Majid’s two fit Mombasa to the south, making this a candidate confirmation of earlier doubts about the chart label."
claim_type: "confirmation"
kind: "route"
topic: "trade"
subjects:
- "Ming (culture, period, and styles)"
- "Chinese (language)"
- "Nautical charts"
- "Navigation"
categories:
- "historical-maps"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns star heights recorded in published texts. We compared the Library of Congress scans of the 1628 CE Wubei zhi with English translations of Ibn Majid’s poems."
human_remains: false
exposes_living_people: false
tested_on: "We held nothing out for a blind test. We had seen all six African chart readings before excluding them from the scale calculation. At Mombasa and Barawa, both of Ibn Majid’s readings came close to the ports’ latitudes. Neither chart reading did. The study gave no overall score for the six."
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
- "Library of Congress g7821rm.gct00058"
- "Ibn Majid, Hawiya, chapter IX, verses 34 and 46"
- "VizieR I/311/hip2"
summary_rows:
- label: "Mombasa?"
  value: "The chart gives seven fingers near this disputed label. Ibn Majid gives two for Mombasa in both poems."
- label: "Barawa"
  value: "The chart gives eight fingers. Ibn Majid gives five."
- label: "Southernmost reading"
  value: "On the six pages examined, five fingers put the start of a coastal course at the equator or up to about half a degree farther north."
- label: "Control"
  value: "Hiding each of 17 ports in turn gave a median error of 0.37° (about 40 km). None of 2,000 shuffles did as well."
- label: "Failed check"
  value: "If sailors measured the Pole Star at its lowest, the rule put it 5.1° from the pole. The calculated distance for 1420 CE was 3.86°."
- label: "Main weakness"
  value: "The Canopy’s identity is disputed. We assumed that both sources measured the same stars when they were level."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/mao-kun-map-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Latitude (degrees)"
    unit: "°"
    line: {"at": 0, "label": "Equator"}
    mark: [1, 3]
    caption: "Negative numbers are south of the equator."
    rows:
      - "Mombasa? (the chart)"
      - "Mombasa (Hawiya, verse 46)"
      - "Barawa (the chart)"
      - "Barawa (Hawiya, verse 34)"
    series:
      - label: "From the star height"
        values: [3.5, -4.1, 5, 0.5]
      - label: "Where the port is"
        values: [-4, -4, 1.1, 1.1]
  table:
    columns:
    - "Port"
    - "Source"
    - "Height (fingers)"
    - "Implied latitude"
    - "Port latitude"
    rows:
    - - "Mombasa?"
      - "Chart, 華蓋七指"
      - "7"
      - "North (3.5°)"
      - "South (4.0°)"
    - - "Mombasa"
      - "Hawiya, verse 46"
      - "2"
      - "South (4.1°)"
      - "South (4.0°)"
    - - "Barawa"
      - "Chart, 華蓋八指"
      - "8"
      - "North (5.0°)"
      - "North (1.1°)"
    - - "Barawa"
      - "Hawiya, verse 34"
      - "5"
      - "North (0.5°)"
      - "North (1.1°)"
    mark:
    - 1
    - 3
    caption: "The marked rows show the chart’s Canopy readings. We treated Ibn Majid’s Guards as the same stars. These estimates allow for readings about 1.2° too low. The Pole Star check failed, although none of 2,000 shuffles matched the 17-port test."
reproduce:
  command: null
  files:
    - path: findings/code/mao-kun-map-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "The analysis dated 2026-12-23 used Library of Congress scans of the last six pages of the Mao Kun map in the 1628 CE Wubei zhi (g7821rm.gct00058). It also used 順風相送 on Chinese Wikisource and online English translations of Ibn Majid’s Hawiya and Sufaliyya. Star positions came from F. van Leeuwen, Hipparcos, the New Reduction (2007), via VizieR. The English Wikipedia list of places depicted in the Mao Kun map supplied place names. Most latitudes came from individual Wikipedia articles. The analysis used memory for Minicoy and Laamu. The sources of the separate values for Ezhimala and Cape Guardafui are unclear."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "The analysis dated 2026-12-23 used Library of Congress scans of the last six pages of the Mao Kun map in the 1628 CE Wubei zhi (g7821rm.gct00058). It also used 順風相送 on Chinese Wikisource and online English translations of Ibn Majid’s Hawiya and Sufaliyya. Star positions came from F. van Leeuwen, Hipparcos, the New Reduction (2007), via VizieR. The English Wikipedia list of places depicted in the Mao Kun map supplied place names. Most latitudes came from individual Wikipedia articles. The analysis used memory for Minicoy and Laamu. The sources of the separate values for Ezhimala and Cape Guardafui are unclear."
  release: ""
  license: "The source notes list the chart scans and the old text of 順風相送 as public domain. They list the Wikisource edition and the Wikipedia place list as CC BY-SA. For the individual Wikipedia articles, licence not recorded in our notes. For the Hawiya translation, licence not recorded in our notes. For the Sufaliyya translation, licence not recorded in our notes. For Hipparcos, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "刘南威, 李竞 and 李启斌, 记载郑和下西洋使用牵星术的海图 (2005), a Chinese study of star heights on the chart."
  - "Ouyang Liang, Umbrella Shaped Navigation Constellation “Huagai” in Zheng He’s Sailing Chart (2022), a Chinese study reviewing proposed identifications of the Canopy."
  - "徐勝一 and 陳有志, 下西洋航海圖及牽星圖之探討, a Chinese study of the sailing and star charts."
  - "Inês Bénard, The stars in sixteenth-century nautical literature: a comparative study (2022), an English study of Portuguese and Arab navigation."
  result: "Earlier writers had questioned the positions of Mombasa and Malindi. The Seaports of India and Ceylon (1885), cited by Ouyang Liang, already gave 1.6° per finger. The 2005 study estimated 1.9° per finger. In the works we checked, we found no earlier comparison with Ibn Majid’s readings for Mombasa and Barawa. We did not consult J. V. G. Mills’s translation of Ma Huan (1970) or G. R. Tibbetts’s book on Arab navigation (1971) directly. Priority remains open. The authors may have reasons for their choices that we cannot see. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A star reading on Zheng He’s chart may point north of the equator. Ibn Majid’s reading fits Mombasa, the port south of the equator often identified with the nearby name.

## Introduction

Sailors measured heights above the horizon in finger widths at arm’s length. Northern stars appear lower as a ship sails south. How far south do the chart’s readings reach?

Earlier writers questioned where the chart puts Mombasa and Malindi. English Wikipedia’s Mao Kun map article credits Clifford Pereira with suggesting a place on Pate Island for the Mombasa label.

## Methods

An AI transcribed star heights from Library of Congress scans of the last six pages of the 1628 CE chart. No specialist checked the transcription. We recorded heights before estimating the scale. We excluded Africa because we suspected a mismatch.

We compared Pole Star heights with latitude at 17 ports in India, Arabia and nearby islands. Latitude measures degrees from the equator. We hid each latitude in turn and predicted it using the others. For a control, we repeated the test with shuffled readings.

We took the chart’s Canopy and Ibn Majid’s Guards to be the same stars in Ursa Minor, a pair proposed in 1885. We used one scale for both sources.

## Results

The median error was 0.37°, about 40 km. None of 2,000 shuffles did as well. We estimated 1.5° to 1.7° per finger.

The chart gives seven fingers near the disputed label and eight near Barawa. Ibn Majid’s *Hawiya* gives two for Mombasa and five for Barawa. Under our assumptions, both chart readings point well north of the ports. Both of his come close.

The southernmost reading, five fingers, suggests a course starting near the equator. The ships could have sailed farther.

## Discussion

One check failed. If sailors measured the Pole Star at its lowest, our rule put it 5.1° from the point the stars appear to circle. We calculated 3.86° for 1420 CE.

We then tried two explanations. An older star table did not explain the gap. Readings about 1.2° too low would explain it and fit the Southern Cross readings. Both chart readings still point too far north without this adjustment.

Ouyang Liang found the Ursa Minor pair too high in one star chart and proposed stars in Draco. We tried two ways to measure the Ursa Minor pair. We chose the one that fit three island groups in the Maldives. It assumes the stars were level.

Ibn Majid wrote decades after the voyages. The online English translation of *Hawiya* leaves the timing unclear. The chart may draw on Arab pilots’ observations. Names may have shifted during copying. Check whether Tibbetts’s list gives seven and eight fingers for Somali landmarks farther north.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/zheng-he/>.
