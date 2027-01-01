---
id: "samoa-southern-cook-islands-001"
name: "Samoa to the southern Cook Islands"
batch_count: null
short_description: "A simulated canoe leaving Samoa at the first two-day wind signal succeeded in 37 of 62 seasons"
claim: "In modern winds, a simulated downwind canoe reached the southern Cook Islands from Samoa on 72% of signal days versus 56% of all November to April days. The candidate rule of leaving at each season’s first favorable two-day wind signal gave an uncertain gain (37 successes in 62 seasons, about 60%)."
claim_type: "confirmation"
kind: "route"
topic: "trade"
subjects:
- "Polynesian"
- "Voyages"
- "Navigation"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns simulated crossings based on published wind and current data. Recorded voyages of Hōkūleʻa served as a check on the model."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out to test the two-day rule. In a separate check, the model left out each voyage year when estimating usual winds. It reached the destination on all 18 recorded Hōkūleʻa legs. Winds from other years matched travel times just as well."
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
identifiers: []
summary_rows:
- label: "Simulated arrival"
  value: "Within 55 km of a target island in 30 days"
- label: "First signal each season"
  value: "37 successes in 62 seasons, about 60%. The gain was uncertain."
- label: "November to April"
  value: "56% success on all days and 72% on all signal days"
- label: "Winds from other years"
  value: "The gap between all signal days and all days fell from 16 to about 4 percentage points."
- label: "Main weakness"
  value: "Winds during Polynesian settlement may have differed from modern winds."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/samoa-southern-cook-islands-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Simulated canoes that made it (%)"
    unit: "%"
    mark: [2]
    rows:
      - "All days"
      - "First signal each season"
      - "All days with a signal"
    series:
      - label: "Success rate"
        values: [56, 60, 72]
  table:
    columns:
    - "November to April departures"
    - "Successes / departures"
    - "Success rate"
    rows:
    - - "All days"
      - "6,457 / 11,535"
      - "56%"
    - - "First signal each season"
      - "37 / 62"
      - "About 60%"
    - - "All days with a signal"
      - "1,615 / 2,245"
      - "72%"
    mark:
    - 2
    caption: "The first signal counts once per season (ending 1960 to 2021). Other rows use all available November to April days. One spell can give several signals. With other years’ winds, the gap between all signal days and all days fell from 16 to about 4 percentage points."
reproduce:
  command: null
  files:
    - path: findings/code/samoa-southern-cook-islands-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Copernicus ERA5 surface winds via WeatherBench2, 1959 to 2022. Contains modified Copernicus Climate Change Service information. NOAA Global Drifter Program monthly mean surface currents, Laurindo, Mariano and Lumpkin (2017). We accessed both datasets on 2026-12-23. We estimated canoe speeds using the Polynesian Voyaging Society’s Estimating the Speed of the Canoe. The separate check used Hōkūleʻa voyage records, including dates for 10 legs from Wikipedia."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Copernicus ERA5 surface winds via WeatherBench2, 1959 to 2022. Contains modified Copernicus Climate Change Service information. NOAA Global Drifter Program monthly mean surface currents, Laurindo, Mariano and Lumpkin (2017). We accessed both datasets on 2026-12-23. We estimated canoe speeds using the Polynesian Voyaging Society’s Estimating the Speed of the Canoe. The separate check used Hōkūleʻa voyage records, including dates for 10 legs from Wikipedia."
  release: ""
  license: "ERA5 winds via WeatherBench2 use the Copernicus licence. NOAA Global Drifter Program monthly mean currents use CC BY 4.0. Polynesian Voyaging Society speed and voyage accounts, licence not recorded in our notes. Wikipedia voyage dates, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Ben Finney, Polynesian Voyaging Society account of Hōkūleʻa’s 1985 to 1987 voyage, relevant passages."
  - "Montenegro and colleagues (2016), abstract or summary of simulations of seafaring in Remote Oceania."
  - "Goodwin and colleagues (2014), abstract or summary of climate conditions for voyages to New Zealand and Easter Island."
  - "Irwin and colleagues (2023), abstract or summary of simulations of Hōkūleʻa’s voyages."
  - "Anderson and colleagues (2006), summaries of their proposal about winds and migration into Fiji."
  - "Wilmshurst and colleagues (2011), abstract or summary of radiocarbon dates for East Polynesian settlement."
  - "Sear and colleagues (2020), parts of the paper on East Polynesian settlement and drought."
  - "Ioannidis and colleagues (2021), abstract or summary of work on the routes and timing of Polynesian settlement."
  result: "Ben Finney gives the closest account. Tupaʻia and fellow navigators waited for winds from the west to sail east. Montenegro and colleagues had already shown that season mattered. Irwin and colleagues had simulated Hōkūleʻa’s voyages. We read only abstracts or summaries for most papers. This review could not tell us whether anyone had tested the same two-day rule."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In simulations, a canoe leaving Samoa at each season’s first favorable wind signal reached the southern Cook Islands about 60% of the time. The gain over the 56% rate for all November to April departures was uncertain.

## Introduction

Could a shortage of favorable winds explain the pause of nearly 2,000 years before settlement spread east of Samoa?

Ben Finney recounts how Tupaʻia and fellow navigators waited for winds from the west to sail east. In 1986 Hōkūleʻa’s crew left Samoa in winds from the east. They sailed south, then turned east as the wind shifted and reached Aitutaki.

Montenegro and colleagues had already shown that season mattered. Could a crew learn more by watching the wind at home?

## Methods

We simulated daily departures using winds from 1959 to 2022 and monthly average currents. The canoe needed wind from behind. The crew knew the islands and usual winds but had no forecast. Success meant coming within 55 kilometers of a target island in 30 days.

A signal meant the average wind off Samoa over the past two days allowed sailing toward the nearest target island. We excluded very light winds and winds strong enough to force the sail down.

Our planned test used each season’s first signal. We also counted every signal day. For the main control, we kept those dates but sailed in winds from similar dates in other years.

## Results

Leaving at the first signal worked in 37 of 62 seasons. From November to April, success was 56% overall and 72% on signal days. One spell could supply several signals. The gap fell from 16 to about 4 percentage points in the control.

With year-round starts, the typical wait for a signal was 23 days. Only hindsight showed which signals led to success. For those, the typical wait was 48 days. About one in ten waits exceeded 183 days.

After we fixed a wind map error, the model completed all 18 recorded Hōkūleʻa crossings. Most took too long. Winds from other years fit the recorded times just as well.

## Discussion

Season may explain part of the gain. The signal helped little with a canoe that could use a side wind. Knowing where to steer favored our crews. We estimated canoe speeds. We tried other speeds and trip limits after seeing the results.

Across 11 routes, sailing difficulty tracked settlement order no better than distance alone. Goodwin and colleagues suggest that winds during Polynesian expansion differed from today’s. The key check is to repeat the simulations with winds from climate models for 1000 BCE and 900 CE.

AI read the sources. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/polynesian-voyages/>.
