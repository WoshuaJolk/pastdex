---
id: sydney-shipping-index-001
name: "Ozlists shipping index and Mariners and Ships in Australian Waters"
batch_count: 55
short_description: "All 53 sampled Sydney departures in January–March 1845 CE issues are indexed under 1844 CE (Gregorian)"
claim: "In a sample from January–March 1845 CE issues, Ozlists gives 1844 for all 53 Sydney departures and 1845 for all 56 arrivals. The candidate corrections cover these 53 year fields and two separate entries in Mariners."
claim_type: correction
kind: index-correction
topic: trade
subjects:
  - Australian
  - Newspaper indexes
  - Newspaper columns
categories:
  - documents
  - text-analysis
status: candidate
vouched_by: null
location: none
region: null
provenance: no-object
provenance_note: "The claim concerns public index entries. The linked arrival reports are already part of the NSW archives. No newly located object or site is involved."
human_remains: false
exposes_living_people: false
tested_on: "After three examples suggested the pattern, seven additional search terms supplied 18 more first-quarter departures and 12 arrivals. All showed the same split. Five departures and five arrivals were on vessel names absent from all initial results."
discoverer: "@yunidev-uk"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2026-12-29", "2026-12-30"]
identifiers:
  - "Shipping Gazette and Sydney General Trade List"
  - "Mariners, January 1845, 013sir and 015vel"
  - "Auckland Times, 25 March 1845, p. 2, AKTIM18450325.2.9"
summary_rows:
  - label: "January–March 1845 issues"
    value: "53 of 53 departures show 1844"
  - label: "Arrivals in those months"
    value: "0 of 56 show 1844"
  - label: "April–June 1845 issues"
    value: "0 of 46 departures show 1844"
  - label: "Two separate form checks"
    value: "Sir Robert Peel sailing date and Velocity intermediate port"
  - label: "What remains open"
    value: "Where the year changed and which sailing days are correct"
viewer_data:
  plot:
    made_from: {"file": "findings/code/sydney-shipping-index-001/months.csv", "x": "month", "y": ["departures1844", "departures1845"]}
    mode: "scatter"
    x_label: "Issue month in 1845 (1 = January)"
    y_label: "Number of sampled departures"
    series:
      - label: "Departures dated 1844"
        style: points
        points:
          [[1, 15], [2, 19], [3, 19], [4, 0], [5, 0], [6, 0]]
      - label: "Departures dated 1845"
        style: points
        points:
          [[1, 0], [2, 0], [3, 0], [4, 15], [5, 21], [6, 10]]
reproduce:
  command: "python3 findings/code/sydney-shipping-index-001/audit.py"
  files:
    - path: findings/code/sydney-shipping-index-001/audit.py
      label: "Recount the sample or rerun the public queries with --live"
    - path: findings/code/sydney-shipping-index-001/sample.csv
      label: "Dated observations and search positions, including four exclusions"
    - path: findings/code/sydney-shipping-index-001/forms.csv
      label: "Two separate readings of Port Jackson arrival reports"
    - path: findings/code/sydney-shipping-index-001/methods.md
      label: "Query design, control readings, source links and novelty checks"
    - path: findings/code/sydney-shipping-index-001/months.csv
      label: "Monthly counts by indexed year"
  repo: null
  data_inputs: "Ozlists public search, 30 December 2026. See INITIAL and EXTRA in audit.py for all search terms. Add --live to compare the online index with the saved observations."
credit:
  observed_by: "Mary-Anne Warner, Ozlists shipping index and Mariners and Ships in Australian Waters. NSW State Archives reports transcribed by Gloria Sheehan. Auckland Times via the National Library of New Zealand."
  measured_by: "OpenAI Codex for @yunidev-uk"
  found_by: "@yunidev-uk with OpenAI Codex"
data:
  source: "Ozlists shipping index, Mariners and Ships in Australian Waters, NSW arrival reports and Auckland Times via Papers Past."
  release: "Public pages checked 29–30 December 2026. Ozlists has no stated release number."
  license: "No open licence found for Ozlists or Mariners. Papers Past marks the Auckland Times item as having no known copyright in New Zealand."
  usage_rules: "Only original analysis, factual observations, counts and code are attached. Source pages, scans and passenger lists remain with their providers."
known_check:
  date: "2026-12-30"
  sources:
    - "Pastdex published findings and Ozlists search and source notes"
    - "OpenAlex and web searches in English, French and German"
    - "Museums of History NSW, Vessels arrived in Sydney"
    - "National Library of New Zealand, Papers Past, Auckland Times"
  result: "No checked item described this specific split between arrival and departure years. The voyages are known. The Australian catalogue and newspaper scans were inaccessible, and prior notice by index users remains possible."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Someone looking for a passenger who left Sydney early in 1845 could miss them by a year. For issues dated January through March 1845, the [Ozlists shipping index](https://www.ozlists.com/gazettes/index.php) gives 1844 for every sampled departure and 1845 for every sampled arrival.

## Introduction

Ozlists indexes shipping columns from historical newspapers, including the *Shipping Gazette and Sydney General Trade List*. A comparison with the [January 1845 Port Jackson list](https://marinersandships.com.au/1845/01/4501.htm) turned up three departures whose years disagreed with the cited issues.

## Methods

After spotting these examples, we chose April–June as a comparison and added seven search terms to the original 27 before counting the results. We removed duplicate rows, then compared each sailing day and month with its issue date as if both fell in 1845, retaining gaps of zero to 14 days on the Gregorian calendar. To distinguish repeat voyages, we matched the two January [James Watt arrivals](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=James+Watt&submitted=yes) by their Hobart departure dates, recovering the [first](https://marinersandships.com.au/1845/01/media/006jam.gif) and [second](https://marinersandships.com.au/1845/01/media/018jam.gif) recorded arrival days and rejecting both swapped pairings.

## Results

Of 192 rows, 188 passed the date rule. The January–March departures span 32 vessel names and 13 issue dates. Reading the year as 1845 puts each departure within seven days of its issue. The seven extra searches contributed 18 of those departures.

| Issue dates in 1845 | Departures showing 1844 | Arrivals showing 1844 |
|---|---:|---:|
| January–March | 53 of 53 | 0 of 56 |
| April–June | 0 of 46 | 0 of 33 |

For [Lady Leigh](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Lady&submitted=yes), the index gives 8 March 1844 for Sydney to Auckland. The [Auckland Times, 25 March 1845, page 2](https://paperspast.natlib.govt.nz/newspapers/AKTIM18450325.2.9) reports a 21 March arrival matching the master and a distinctive passenger group. Changing the year alone gives a passage of 13 days instead of 378.

Two separate checks of the Mariners records suggest corrections outside the chart. The [Sir Robert Peel form](https://marinersandships.com.au/1845/01/media/013sir.gif) supports a Hobart departure on 9 January 1845, a month earlier than the [transcription](https://marinersandships.com.au/1845/01/013sir.htm). On the [Velocity form](https://marinersandships.com.au/1845/01/media/015vel.gif), Port Phillip replaces the crossed-out Hobart entry retained by the monthly list. The [detailed record](https://marinersandships.com.au/1845/01/015vel.htm) already has Port Phillip.

## Discussion

The abrupt change in April suggests a shared dating error. The sample depends on the names searched. Ships recur and some issue labels conflict. The Auckland comparison uses searchable text with an unclear origin field, so it supports the year more strongly than the sailing day. No human reader has independently checked this AI-assisted analysis. Comparing the original March and April shipping columns with their index entries could establish where the discrepancy arose.
