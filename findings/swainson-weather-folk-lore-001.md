---
id: "swainson-weather-folk-lore-001"
name: "A Handbook of Weather Folk-Lore (1873)"
batch_count: null
short_description: "Across 46 weather sayings, the named dates ranked near the middle on average"
claim: "Across 46 forecasts in Swainson’s collection, the named dates showed little overall advantage, beating 51% of other dates on average against 50% expected by chance. In a separate test of all 56 forecasts, only two remained candidates after adjustment for multiple testing."
claim_type: "null-result"
kind: "null-result"
topic: "ideas"
subjects:
- "European"
- "English (language)"
- "Handbooks"
- "Proverbs"
- "Meteorology"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We tested sayings in the digitised text of Charles Swainson’s 1873 collection against published weather records. The claim concerns the wording of the sayings and the dates they name."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out in advance. After seeing the results, we compared halves of the records and checked an extra station. There too, a wet 8 September was linked to more rain in both halves."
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
- "Internet Archive handbookofweathe00swaiuoft"
summary_rows:
- label: "Source"
  value: "Charles Swainson’s 1873 collection of weather sayings"
- label: "Forecasts tested"
  value: "56 forecasts tested with regional records. Of these, 46 named a single day."
- label: "Average share of dates beaten"
  value: "51% for the dates in the sayings, against 50% expected by chance"
- label: "Candidates"
  value: "Only the Swabian saying for 8 September and the Milanese saying for 26 July passed the stricter test. Both remain uncertain."
- label: "Main weakness"
  value: "Small effects could escape detection. An average near chance can hide a useful local rule."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/swainson-weather-folk-lore-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "How many other dates the named day beat (%)"
    unit: "%"
    line: {"at": 50, "label": "Chance"}
    mark: [1]
    rows:
      - "46 forecasts tied to one day, average"
      - "St Swithin, England (15 July)"
    series:
      - label: "Beat"
        values: [51, 30]
  table:
    columns:
    - "Test"
    - "Observed"
    - "Comparison"
    rows:
    - - "46 forecasts tied to one day"
      - "Named dates beat 51% of alternatives on average"
      - "50% expected by chance"
    - - "St Swithin, England"
      - "15 July beat about 30% of alternatives"
      - "50% expected by chance"
    - - "Basic test of 56 forecasts"
      - "4 passed"
      - "About 3 expected by chance"
    - - "Basic test of invented sayings"
      - "About 5% passed"
      - "5% expected by chance"
    - - "8 September, Swabian saying"
      - "35 wet days per 100 after a wet 8 September"
      - "29 per 100 after a dry 8 September"
    - - "26 July, Milanese saying"
      - "19 wet days per 100 after a wet 26 July"
      - "16 per 100 after a dry 26 July"
    mark:
    - 1
    caption: "The first two rows compare all 365 dates in each forecast’s region. The last two show the only candidates to pass the stricter test. For these rows we counted wet days from day 8 to the end of the forecast using NOAA station records."
reproduce:
  command: null
  files:
    - path: findings/code/swainson-weather-folk-lore-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Charles Swainson, A Handbook of Weather Folk-Lore (1873), digitised text from the Internet Archive. NOAA GHCN-Daily station records. Daily sunshine records from Deutscher Wetterdienst for the German Candlemas test. All accessed on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Charles Swainson, A Handbook of Weather Folk-Lore (1873), digitised text from the Internet Archive. NOAA GHCN-Daily station records. Daily sunshine records from Deutscher Wetterdienst for the German Candlemas test. All accessed on 2026-12-23."
  release: ""
  license: "The data notes describe Swainson’s text as out of copyright. For the digitised copy, licence not recorded in our notes. The study plan lists NOAA GHCN-Daily as public domain. The data notes say Deutscher Wetterdienst allows reuse with credit."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Matczak and colleagues on Polish weather proverbs, Weather, Climate, and Society 12, 405 (2020). We read the abstract and coverage in Polish Science."
  - "Moser’s University of Graz thesis on Austrian weather sayings (2006). We read a news report about the thesis."
  - "Abraham Itzhak Weinberg, preprint on two Hebrew rain proverbs in Israel (2026), arXiv 2605.10960."
  result: "The Polish and Austrian studies found little support for most sayings tested. Weinberg made the closest comparison. In Israel’s rainy season, a wet start to a Hebrew month raised the odds of a rainy month. The first day ranked near the middle when the author tested other days of the month. Rain on one day told little about rain a week later. We found no study in these sources that tried every date in several countries and compared each saying’s region with other regions. We did not read the full Polish paper or Austrian thesis. The search languages were not recorded."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

The dates in 46 weather sayings did about as well on average as dates picked at random. Of all 56 forecasts, only two passed our strict test, and both remain uncertain.

## Introduction

Charles Swainson’s *A Handbook of Weather Folk-Lore* (1873) records an English saying about St Swithin’s Day. Rain on 15 July meant 40 days of rain to follow.

In Israel, Abraham Itzhak Weinberg found that rain on one day told little about rain a week later. Could a particular date help predict the weeks ahead?

## Methods

An AI read the digitised book and turned sayings into rules. No specialist checked that reading. We chose measurable forecasts with regional records and set the rules in advance.

Our main control tested all 365 dates for each of the 46 forecasts tied to one day. We kept the region and forecast length fixed. After removing long-term trends, we ranked dates by how well they predicted later weather.

We used one to eight stations per forecast. For 34 sayings we compared years when the named day was wet with years when it was dry. A wet day meant at least a millimetre of rain. We skipped the first week to limit the effect of lingering rain.

We shuffled years 4,000 times per forecast to pair conditions with outcomes from different years. A forecast passed the basic test if fewer than 5% of shuffles did as well or better. The stricter test allowed for the many chances to find a match.

## Results

The named dates beat 51% of alternatives on average, close to the 50% expected by chance. St Swithin’s Day beat about 30%.

In all 34 rain tests, a wet day predicted more rain over the next three days. Stations recorded 8,725 cases of rain on the named day. None had rain every day for the full stretch.

Four forecasts passed the basic test, against about three expected by chance. About 5% of invented sayings passed. When we added a link, the test found it 99.8% of the time.

Only two forecasts passed the stricter test. The Milanese saying predicted a month and a week of rain after a wet 26 July. The Swabian saying predicted four weeks of the same weather as on 8 September.

## Discussion

Chance could explain either pattern. After seeing the results, we checked nearby dates and compared halves of the records. The Milanese pattern appeared only in the later half. The Swabian pattern held in both halves but weakened on 7 and 9 September.

We could have missed small effects. We reduced the Swabian forecast to wet and dry days. The best check would repeat the 8 September test at unused stations in Switzerland, Alsace and Swabia.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/weather-proverbs/>.
