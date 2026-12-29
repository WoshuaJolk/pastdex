---
id: "oracle-bone-text-join-search-001"
name: "OBIMD oracle-bone transcription corpus"
batch_count: null
short_description: "Text matching confirmed no new oracle-bone joins."
claim: "The ranking failed its preset test on five held-out pairs (5 of 10 searches in the top ten versus 6 of 10 for shared characters alone). Fudan’s database listed none of the 37 initial or 50 follow-up suggestions checked."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Shang"
- "Oracle bone script"
- "Oracle bones"
- "Chinese characters (writing system)"
- "Tortoise shell"
categories:
- "fragment-matching"
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study compared published OBIMD transcriptions with records of fragment joins. It examined no physical objects."
human_remains: false
exposes_living_people: false
tested_on: "We held out five pairs from the Xianqin announcements and searched in both directions. For 3 of 5 pairs, the listed partner reached the top ten in at least one direction. That covers 5 of 10 searches. One pair came from separate list entries. We claim no new reading."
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
- "OBIMD"
- "OBID-ACR"
summary_rows:
- label: "Practice"
  value: "53 known pairs, 106 searches"
- label: "Top ten in practice"
  value: "All text clues 35%, shared characters 29%, nearby catalogue numbers 36%"
- label: "Held-out searches"
  value: "All text clues 5 of 10, shared characters 6 of 10. The test failed."
- label: "Database matches"
  value: "0 of 37 initial suggestions and 0 of 50 on the follow-up list"
- label: "Lookup check"
  value: "Fudan’s database returned all 11 known joins tested"
- label: "Main weakness"
  value: "Only five pairs were held out. One appears to be a pairing error."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Test"
    - "Result"
    - "Comparison or limit"
    rows:
    - - "106 practice searches"
      - "Partner in top ten 35% of the time"
      - "Shared characters 29%, nearby catalogue numbers 36%, chance 0.1%"
    - - "Over 50 catalogue numbers apart"
      - "Partner in top ten in 17% of 42 searches"
      - "Nearby catalogue numbers 0%"
    - - "Five held-out pairs"
      - "Top ten in 5 of 10 searches"
      - "Shared characters alone 6 of 10"
    - - "Shuffled partners"
      - "Top ten in 1 of 9 searches"
      - "Some original pairs survived the shuffle"
    - - "Initial suggestions"
      - "0 of 37 found in Fudan’s records"
      - "0 of 50 controls. We skipped 13 suggestions."
    - - "Follow-up suggestions"
      - "0 of 50 found in Fudan’s records"
      - "0 of 50 controls. The lists overlap."
    - - "Known joins"
      - "11 of 11 found in Fudan’s records"
      - "Check of the lookup procedure"
    mark:
    - 3
    - 5
    - 6
    caption: "For each test pair we searched once from each fragment. The text ranking failed the preset test. Fudan’s database listed none of the suggestions we checked. Nobody checked whether the broken edges fit."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Sources used on 2026-12-23 included OBIMD transcriptions, OBID-ACR joins (Zenodo record 17749727) and OBR-Bench scripts (Zenodo record 22689001). We also consulted the SGBSAP paper (DOI 10.1038/s40494-025-02282-w), Xianqin join announcements and Fudan University’s 綴玉聯珠 database that day."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Sources used on 2026-12-23 included OBIMD transcriptions, OBID-ACR joins (Zenodo record 17749727) and OBR-Bench scripts (Zenodo record 22689001). We also consulted the SGBSAP paper (DOI 10.1038/s40494-025-02282-w), Xianqin join announcements and Fudan University’s 綴玉聯珠 database that day."
  release: ""
  license: "The OBIMD download lists CC BY 4.0. Its separate Zenodo release lists MIT for version 1.1. OBID-ACR uses CC BY 4.0. The OBR-Bench scripts use MIT. The SGBSAP article uses CC BY-NC-ND 4.0. Xianqin announcements (site copyright, licence not recorded in our notes). Fudan database (copyright Fudan, free to use, licence not recorded in our notes). Only aggregate results are shown."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "SGBSAP paper on scoring pairs of sentences from oracle bones."
  - "OBR-Bench, a benchmark checked for known joins."
  - "Xianqin announcements searched for published joins."
  - "Fudan University’s 綴玉聯珠 database searched for suggested pairs, matched controls and known joins."
  result: "The closest work we found was SGBSAP. It estimated whether two sentences came from the same bone. Our task was to rank a collection for each fragment. The literature search was brief and cannot establish priority. One page of Xianqin announcements was unavailable. Fudan’s database returned all 11 known joins tested and none of the suggestions we checked."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
Matching the writing put the right fragment in the top ten about a third of the time in practice. The method failed a separate test, and we confirmed no new joins.

## Introduction
During the Shang dynasty, people carved questions on animal bones and tortoise shells. A join links fragments of the same broken object. The earlier SGBSAP study estimated whether two sentences came from the same bone. Could we start with one fragment and find its partner in a whole collection?

## Methods
OBIMD contains transcriptions of 10,077 pieces, with gaps marked. We searched the 10,023 pieces with at least two readable characters. We ranked the other pieces by shared characters, their forms, dates and the names of diviners. We also looked for phrases that might continue across a break. We used no photographs or broken edges. We claim no new reading.

Our main control counted shared characters, giving rare ones more weight. We also tried ranking by the distance between catalogue numbers. We searched in both directions for 53 known pairs from OBID-ACR. We set aside five pairs from the Xianqin announcements. We tested them once after choosing the method.

## Results
In 106 practice searches the partner reached the top ten 35% of the time. The 95% range was 17% to 49%. Shared characters alone reached 29% and nearby catalogue numbers reached 36%.

On the held-out pairs, the partner made the top ten in 5 of 10 searches. Shared characters alone managed 6 of 10. A score that gave extra weight to first place slightly favoured the full method. The gain was too uncertain to meet our preset standard.

We skipped 13 of the first 50 suggestions because they involved Huayuanzhuang shells. Fudan University’s database listed none of the other 37 pairs and none of the 50 follow-up pairs. Each list also had 50 controls with similar amounts of shared wording. None appeared either. The database returned all 11 known joins we checked.

## Discussion
We tried about 14 versions on the practice pairs. That may make the method look better than it is. Scholars may also have spotted joins because the wording matched. Editors often filed related pieces together.

We kept a likely error in the held-out test. We paired Heji 10380 and 32655 from separate entries in one announcement.

The Shang sometimes repeated a question on several shells. After seeing many repeats, we made a second list excluding Huayuanzhuang shells and pairs sharing five or more consecutive characters. The lists overlap.

Only about 5% of the 2,537 pieces identified in the announcements were in OBIMD. We needed both fragments, so the empty searches tell us little. To test a suggested join, compare the broken edges for a physical fit.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/oracle-bones/>.
