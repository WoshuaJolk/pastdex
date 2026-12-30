---
id: greenwich-sunspot-tables-001
name: "Greenwich Photo-heliographic Results, 1917–1919"
batch_count: 28
short_description: "Eight days of sunspot positions change hemispheres between the printed tables and NASA’s catalog."
claim: "The daily Greenwich tables disagree with 28 selected NASA records in 1918 and 1919, including eight latitude signs for group 8875 and one exposure time shared by nine groups."
claim_type: correction
kind: document-match
topic: ideas
subjects: ["Astronomy", "Tables (documents)", "Catalogs (documents)"]
categories: [documents, machine-reading, text-analysis]
status: candidate
vouched_by: null
location: none
region: null
provenance: no-object
provenance_note: "This is a comparison of published numerical records in digitized observatory volumes and public research catalogs."
human_remains: false
exposes_living_people: false
tested_on: "The screen was developed on 1917, then tested on 2,249 records from 1919. A separate check used 2,904 positive group records from 1918."
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"
viewer: figure
images:
  figures:
    - label: "April 1919"
      detail: "Daily table, D19, left column, Cape photograph"
      src: findings/assets/greenwich-sunspot-tables-001/1919.webp
    - label: "April 1918"
      detail: "Daily table, D23, left column, Dehra Dun photograph"
      src: findings/assets/greenwich-sunspot-tables-001/1918.webp
  figure_caption: "Royal Observatory, Greenwich. Page details from scans hosted by NOAA."
viewer_data:
  highlights:
    - label: "The southern sign"
      note: "On April 4 the table assigns group 8875 a minus sign. The NASA row gives the same magnitude with a positive sign. The ledger on D102 gives the same negative sign as the daily table."
      boxes: {"April 1919": [[14, 50, 51, 6]]}
    - label: "The time of the photograph"
      note: "The Greenwich day count starts at zero on January 1. All nine numbered groups on April 14 share this time."
      boxes: {"April 1918": [[2, 6, 11, 6], [15, 31, 8, 46]]}
observed_dates: ["1918-04-14", "1919-04-03", "1919-04-10"]
identifiers: ["Greenwich group 8875", "GPR 1918 D23", "GPR 1919 D102"]
summary_rows:
  - {label: "Printed mean for group 8875", value: "−5.85°"}
  - {label: "NASA mean for group 8875", value: "+5.85°"}
  - {label: "Exposure time difference", value: "20.088 hours"}
reproduce:
  command: "python3 findings/code/greenwich-sunspot-tables-001/verify.py"
  files:
    - {path: findings/code/greenwich-sunspot-tables-001/audit.csv, label: "All 67 reviewed rows"}
    - {path: findings/code/greenwich-sunspot-tables-001/verify.py, label: "Check the recorded differences"}
    - {path: findings/code/greenwich-sunspot-tables-001/extracts.json, label: "Selected NASA records"}
    - {path: findings/code/greenwich-sunspot-tables-001/sources.json, label: "Source URLs and SHA-256 hashes"}
    - {path: findings/code/greenwich-sunspot-tables-001/screen.py, label: "Full screen and injection tests"}
    - {path: findings/code/greenwich-sunspot-tables-001/summary.json, label: "Counts and controls"}
  data_inputs: "For full verification, save the nine named originals in one folder. Pass that folder to verify.py to run the full screen and controls. Compare each audit row with the named half of its PDF page. Columns L and B are longitude and latitude in degrees, U and A are corrected umbral and whole area in millionths of a hemisphere, t gives thousandths of a civil day."
credit:
  observed_by: "Royal Observatory, Greenwich and contributing solar observatories"
  measured_by: "Greenwich staff and the compilers of the NASA and NGDC series"
  found_by: "Brian Jordan, with automated screening and two AI readings of the claimed rows. Specialist review pending."
data:
  source: "Greenwich annual volumes, NASA Marshall annual group files and NGDC FIN and REV3 tables"
  release: "Files checked December 30, 2026"
  license: "The 1922 and 1923 Greenwich tables are public domain in the UK and US. The excerpts reproduce those pages. Original contributions are CC BY 4.0."
  usage_rules: "Credit the Royal Observatory, Greenwich (HMSO, 1922 and 1923), NOAA/NCEI for the scans and comparison tables, and NASA Marshall for the annual files."
known_check:
  date: "2026-12-30"
  sources: ["https://wrap.warwick.ac.uk/id/eprint/58116/", "https://doi.org/10.1029/2018SW002012", "https://www.ngdc.noaa.gov/stp/solar/greenwich.html", "https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-white-light-faculae/docs/GreenwichBookCorrections.txt", "https://solarscience.msfc.nasa.gov/greenwch.shtml"]
  result: "The initial corrections run through 1917, which I excluded. I found no explicit notice for either example in the English sources checked. NGDC REV3 already contains the printed values. Priority remains open."
reported_to: "not yet"
---

## Plain-language summary

A sunspot group that Greenwich placed south of the Sun’s equator appears north of it on eight successive days in NASA’s digital file. A different photograph taken a year earlier has a time more than twenty hours later in the digital file than on the printed page.

## Introduction

Greenwich observers recorded positions and areas from photographs of the Sun. The same observations appear in daily tables, ledgers organized by group and later machine-readable catalogs. A copied sign can change the apparent hemisphere of an entire passage without breaking its smooth motion.

## Methods

I compared [NASA’s annual files](https://solarscience.msfc.nasa.gov/greenwch.shtml) with a [second digital series](https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-white-light-faculae/Greenwich_Faculae/) by date and group. A separate check used solar rotation, the changing view of the disk and adjacent observations. After developing the rules on 1917, I used AI to inspect the printed rows for all 67 alerts across the three years.

## Results

[Ledger II, D102](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=111) agrees with the daily tables for April 3–10. Each of the eight latitudes of group 8875 has the opposite sign in [NASA’s 1919 file](https://solarscience.msfc.nasa.gov/greenwch/g1919.txt). On [April 14, 1918](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1918_greenwich-observations.pdf#page=32), day 103.093 appears as April 14.930 on lines 788–796 of [NASA’s 1918 file](https://solarscience.msfc.nasa.gov/greenwch/g1918.txt).

| Sample | Reviewed | NASA differs | NASA agrees | Other |
| --- | ---: | ---: | ---: | ---: |
| 1919 test | 13 | 10 | 3 | 0 |
| 1918 replication | 24 | 18 | 5 | 1 possible duplicate |
| 1917 development | 30 | 26 | 1 | 2 suffix questions and 1 printed inconsistency |

## Discussion

The geometry check caught all 2,214 one-day delays and 2,210 of 2,214 isolated latitude reversals in the 1919 comparison sample, with zero alerts on the unchanged rows. In an exploratory test, when every latitude in a track was reversed and its disk coordinates recomputed, it caught none of 2,214 affected rows. The catalog comparison exposed the eight-day discrepancy. The tables share observations, and neither the origin of the differences nor the accuracy of the underlying measurements follows from agreement. A specialist should check later revisions and dependent fields before any catalog edit.
