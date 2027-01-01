---
id: "kyoto-cherry-blossom-calendar-record-001"
name: "Kyoto cherry blossom flowering dates"
batch_count: null
short_description: "Kyoto records from 812–1872 CE show later bloom dates when the third lunar month began later"
claim: "Across 645 Kyoto records, a 10-day delay in the start of the regular third lunar month was associated with a recorded full bloom about 1.4 days later relative to nearby years (slope 0.141, standard error 0.029, p = 0.004). This is a candidate calendar effect on recorded dates, though a chance match with Japan’s climate remains possible."
claim_type: "new discovery"
kind: "event"
topic: "ideas"
subjects:
- "Kyoto"
- "Japanese (culture or style)"
- "Calendars (documents)"
- "Diaries"
- "Chronicles"
categories:
- "documents"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns a published series of flowering dates and calendar tables. No physical object is under study."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. We tested an association in published dates. We propose no new reading of any text."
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
- "NOAA Paleoclimatology study 26430"
- "NSIDC G01377"
- "PANGAEA 971968"
summary_rows:
- label: "Main sample"
  value: "645 of 674 written records in the 812–1872 CE study window"
- label: "Average difference"
  value: "When the third lunar month began 10 days later, recorded full bloom was about 1.4 days later."
- label: "Planned tests"
  value: "Only the month start passed the cutoff of p < 0.0125. Its p value was 0.004."
- label: "Main weakness"
  value: "Lake Suwa freeze dates leaned the same way (p = 0.08). A chance match with Japan’s climate remains possible."
- label: "Eruption check"
  value: "Random years matched or exceeded the delay 12% of the time. The test required less than 5%."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/kyoto-cherry-blossom-calendar-record-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Bloom date compared with nearby years (days)"
    line: {"at": 0, "label": "Nearby years"}
    caption: "Negative numbers mean earlier blooms."
    rows:
      - "Month starts on days 82–89"
      - "Month starts on days 90–97"
      - "Month starts on days 98–105"
      - "Month starts on days 106–114"
    series:
      - label: "Days later"
        values: [-1.3, -1.2, 0.8, 1.4]
  table:
    columns:
    - "Group or test"
    - "Sample"
    - "Result"
    - "Comparison"
    rows:
    - - "Month starts on days 82–89"
      - "121 springs"
      - "1.3 days early"
      - "Nearby years"
    - - "Month starts on days 90–97"
      - "189 springs"
      - "1.2 days early"
      - "Nearby years"
    - - "Month starts on days 98–105"
      - "167 springs"
      - "0.8 days late"
      - "Nearby years"
    - - "Month starts on days 106–114"
      - "168 springs"
      - "1.4 days late"
      - "Nearby years"
    - - "Third month start"
      - "645 dates"
      - "Slope 0.141 ± 0.029"
      - "p = 0.004, passed"
    - - "Day of the lunar month"
      - "674 dates"
      - "No clear pattern"
      - "p = 0.12, failed"
    - - "12-day cycle"
      - "674 dates"
      - "No clear pattern"
      - "p = 0.54, failed"
    - - "10-day cycle"
      - "674 dates"
      - "No clear pattern"
      - "p = 0.92, failed"
    - - "Month start"
      - "Modern Kyoto blooms"
      - "Slope −0.01 ± 0.04"
      - "No clear link"
    - - "Month start"
      - "Lake Suwa freeze dates"
      - "Same direction"
      - "p = 0.08, inconclusive"
    - - "Month start"
      - "Finnish river ice"
      - "Opposite direction"
      - "p = 0.07, inconclusive"
    - - "Bloom after eruptions"
      - "23 large eruptions"
      - "1.45 days late"
      - "12% of random trials matched or beat it"
    - - "Shuffled bloom dates"
      - "Timing differences reassigned to years"
      - "Rare false alarms"
      - "Passed the planned check"
    - - "Planted pattern"
      - "Shuffled dates with a known shift"
      - "Detected in 81% of trials"
      - "Weaker than the observed link"
    - - "Missing early blooms"
      - "Exploratory model"
      - "About 17% of the link"
      - "Unexplained part, p = 0.0005"
    mark:
    - 1
    - 2
    - 3
    - 4
    - 5
    caption: "The first four rows group springs by the start of the regular third lunar month. January 1 is day one of the Gregorian year. Early and late are averages. Slopes show days of change per day of later start, ± one standard error. The four planned tests required p < 0.0125."
reproduce:
  command: null
  files:
    - path: findings/code/kyoto-cherry-blossom-calendar-record-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Aono, Kazui and Saito’s Kyoto series, NOAA Paleoclimatology study 26430. DataHub retrieved the spreadsheet on 19 December 2026. Both copies contain the same 827 dates. See Aono and Kazui (2008), section 2.1, and Aono and Saito (2010). Calendar conversions use jcalendaR 0.1.0 and the manakai tables. Ice dates come from NSIDC G01377. Sharma and colleagues (2016) discuss the ice records. Other comparisons use Met Office HadCET monthly means for Central England and eVolv2k version 4, PANGAEA 971968."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Aono, Kazui and Saito’s Kyoto series, NOAA Paleoclimatology study 26430. DataHub retrieved the spreadsheet on 19 December 2026. Both copies contain the same 827 dates. See Aono and Kazui (2008), section 2.1, and Aono and Saito (2010). Calendar conversions use jcalendaR 0.1.0 and the manakai tables. Ice dates come from NSIDC G01377. Sharma and colleagues (2016) discuss the ice records. Other comparisons use Met Office HadCET monthly means for Central England and eVolv2k version 4, PANGAEA 971968."
  release: ""
  license: "NOAA and NSIDC request citation. For the historical dates on DataHub and the HadCET series, licence not recorded in our notes. jcalendaR 0.1.0 uses the MIT licence. The Sharma paper and eVolv2k version 4 use CC BY 4.0. The Aono and Kazui paper was for reading only."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Yasuyuki Aono and Keiko Kazui (2008), section 2.1, which takes a party's date as the first day of full bloom."
  - "Two quick web searches for an earlier test of the calendar effect. The search terms were not recorded."
  result: "Two quick searches found no earlier test of this association. The languages covered were not recorded. That is not proof that nobody has tested it, and we make no claim of priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

When the third lunar month began 10 days later, Kyoto records put full bloom about 1.4 days later on average. The calendar may have influenced which day people recorded, but a chance match with the weather could also explain the pattern.

## Introduction

Aono and Kazui used diaries and chronicles to estimate spring temperatures in Kyoto. They took party dates as the start of full bloom. Full bloom usually lasted two to four days, and diaries suggest people gathered promptly. Aono and Saito later filled gaps in the early record. Parties account for 454 of the 827 dates in the expanded series.

## Methods

We found 674 written dates for 812–1872 CE. We compared each bloom date with the average of other springs within 15 years on either side. Only 645 springs had at least eight nearby dates. The party of 812 had too few.

We compared these differences with the Gregorian day of year when the regular third lunar month began. For our main control, we shifted the calendar by whole years and kept bloom dates fixed. We skipped shifts that closely repeated the original calendar.

We planned four tests. Each required a p value below 0.0125. Smaller values mean that chance comparisons less often matched or beat the observed pattern.

An AI read the published tables and paper excerpts. No specialist checked that reading.

## Results

Only the third month’s start passed. Each day it began later corresponded to 0.141 days later in the bloom record. The standard error was 0.029. It measures uncertainty in that estimate. No shifted calendar matched the link. That gave the smallest possible p value for this test, 0.004.

The other tests used all 674 dates. None showed a clear pattern by lunar day or by position in the 12-day or 10-day cycles. Direct accounts of full bloom showed the month-start link at least as strongly as party dates. Modern Kyoto observations showed no clear link.

A separate check failed. In the two years after 23 large eruptions, blooms averaged 1.45 days late. Random years matched or beat this delay 12% of the time. We required less than 5%.

## Discussion

Party plans alone seem unlikely to explain the link. Lake Suwa freeze dates used the same calendar and leaned the same way (p = 0.08). The calendar may have lined up with shifts in Japan’s climate by chance.

After seeing the results, we simulated missing early blooms. Those gaps alone explained about 17% of the link in that model.

Diaries that mention blossoms on several days could show which day entered the series. The authors may have had reasons we cannot see. We have not contacted them.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/cherry-blossoms/>.
