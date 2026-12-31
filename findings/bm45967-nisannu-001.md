---
id: bm45967-nisannu-001
name: "BM 45967"
short_description: "A Babylonian diary may record 13–18 April 323 BCE (Julian), during Alexander’s last spring"
claim: "If the Moon–Jupiter entry belongs to night six, a 701-year search retains two candidate intervals: 13–18 April 323 BCE and 8–13 April 252 BCE (Julian). The first fits the 44-minute interval and the proposed writing-board owner's lifetime better."
claim_type: new discovery
kind: re-dating
topic: ideas
subjects: [Babylonian, Cuneiform, Tablets (information artifacts)]
categories: [astronomical-dating, text-analysis]
status: candidate
vouched_by: null
location: none
location_reason: "A published museum object. Babylon is the assumed observing city. No new findspot is proposed."
provenance: documented
provenance_note: "British Museum, London, registered 6 July 1881 as 1881,0706.409 (CDLI P558424 and eBL). Neither catalogue supplies a secure findspot. Earlier custody is unknown here."
human_remains: false
exposes_living_people: false
tested_on: "With the year withheld on BM 32349 the screen missed the known year and returned two false matches. BM 45766 independently checks the calendar adjustment. No new sign reading."
discoverer: "JZ (@Legionof7)"
discovered_date: "2026-12-31"
viewer: data-plot
observed_dates: ["2026-12-31"]
identifiers: ["British Museum BM 45967", "BM 045967", "1881,0706.409", "81-7-6, 409", "CDLI P558424", "ADART IV pp. 468–469"]
reproduce:
  command: python3 findings/code/bm45967-nisannu-001/scan.py
  files:
    - path: findings/code/bm45967-nisannu-001/evenings.csv
      label: "Moon west of Jupiter on the two possible evenings"
    - path: findings/code/bm45967-nisannu-001/scan.py
      label: "Search and dated comparison"
    - path: findings/code/bm45967-nisannu-001/nisannu.csv
      label: "Month I calendar"
    - path: findings/code/bm45967-nisannu-001/month-ix.csv
      label: "Month IX comparison calendar"
    - path: findings/code/bm45967-nisannu-001/license-calendar.txt
      label: "Calendar attribution and license"
  data_inputs: "Python 3.13, pyswisseph==2.10.3.2 with built-in Moshier. First daylight dates from Parker and Dubberstein via Carrit Delgado Pinheiro and Ting, data/physical/calendar.parquet at the revision in scan.py. Year 0 means 1 BCE."
credit:
  observed_by: "Babylonian scholars. Hermann Hunger edited BM 45967 using materials by Abraham Sachs and photographs by Yasuyuki Mitsuma."
  measured_by: "JZ with Amp using Swiss Ephemeris."
  found_by: "JZ (@Legionof7) with Amp. No independent specialist has verified this dating proposal."
data:
  source: "Hunger, ADART IV (2022), pp. LII and 468–469; eBL, CDLI P558424, Oracc ADART I, Parker and Dubberstein calendar via Carrit Delgado Pinheiro and Ting."
  release: "Consulted 31 December 2026. Calendar revision in scan.py."
  license: "Original text and chart CC BY 4.0. Script and calendar extracts MIT. Swiss Ephemeris has separate AGPL or professional terms."
  usage_rules: "Short scholarly quotations with attribution. No photographs, books or software dependencies redistributed."
known_check:
  date: "2026-12-31"
  sources:
    - "Pastdex index and PRs, eBL, CDLI, ADART IV, Oracc ADART I, Babylonian Chronographic Texts (2025), Megachesya and Carrit Delgado Pinheiro and Ting."
    - "English and German searches using BM 45967, 1881,0706.409, Babylon, Tagebuch, Datierung, 323 and 252 BCE."
  result: "Hunger leaves the year open. Earlier scholarship links the board owner with Diary −321. Public software can generate both dates. I found no published argument selecting this April using the calendar and owner together. The museum site blocked access, OpenAlex was rate-limited and I could not inspect all of Oelsner p. 810. Priority remains uncertain."
reported_to: "not yet"
community_contact: null
viewer_data:
  plot:
    made_from: {"file": "findings/code/bm45967-nisannu-001/evenings.csv", "x": "hours", "line": ["spring323", "spring252", "tablet"]}
    mode: "scatter"
    x_label: "Hours after sunset"
    y_label: "Moon west of Jupiter (degrees)"
    series:
      - label: "18 April 323 BCE"
        style: line
        points:
          [[0.5, 4.67], [0.75, 4.59], [1.75, 4.23], [2.75, 3.83], [3.5, 3.5], [4, 3.26]]
      - label: "13 April 252 BCE"
        style: line
        points:
          [[0.5, 1.59], [1, 1.43], [2, 1.07], [3, 0.67], [3.75, 0.34], [4, 0.22]]
      - label: "Diary (approximate)"
        style: line
        points:
          [[0.5, 3.33], [4, 3.33]]
---

## Plain-language summary

Clouds hid the Moon, but a Babylonian scholar recorded how long after sunset it would set. That interval and a later entry about Jupiter fit April 323 BCE, weeks before Alexander died. April 252 BCE also passes the test. The king's name is lost.

## Introduction

[Hunger](https://doi.org/10.1553/978OEAW90325), pp. 468–469, leaves the diary undated. He places the probable owner of its source board in the late fourth century BCE. The upper edge names Bēl-apla-iddin son of Mušallim-Bēl. [BM 34093](https://www.ebl.lmu.de/library/BM.34093), reverse 27′, gives the same pair for a diary covering 322 BCE. Neither text establishes when the clay copy was made. [Van der Spek and colleagues](https://www.sbl-site.org/wp-content/uploads/2026/06/9781628375879_txt.pdf), pp. 254 and 875, already discuss this connection.

## Methods

I compared the [photograph](https://www.ebl.lmu.de/api/fragments/BM.45967/photo) with [Hunger’s text](https://www.ebl.lmu.de/library/BM.45967). On the front, line 1, `BAR 30 11 na` gives month I after a short month and 11 time degrees (44 minutes) from sunset to moonset. Clouds suggest a prediction. Line 3, `[…] x# x# sin# ina# IGI?# MUL₂.BABBAR 1 ⅔ KUŠ₃ ana ŠU₂ GUB`, places the Moon about 1⅔ cubits west of Jupiter. Brackets mark loss, # damage and ? doubt. The following 6 dates daytime weather. I could not read the missing night number.

I tried nights four through six, initially guessing five. Six is plausible because [Rm 792](https://www.ebl.lmu.de/library/Rm.792), front 27, and [BM 36710](https://www.ebl.lmu.de/library/BM.36710), front 5–6, both follow a lunar position and clouds with the same daytime number as the preceding night.

For 626 BCE through 75 CE I tested the tabulated month opening and each adjacent day. I allowed 12 minutes of timing error, 2° of longitude error and 5° of latitude difference, with both bodies above Babylon’s horizon one hour after sunset. I used about 2° per cubit (Hunger, p. LII). These are exploratory limits.

## Results

Of 6,309 trials, four passed on night four, six on five and two on six. The latter gave 43.8 minutes in 323 BCE and 47.4 in 252 BCE. Only the earlier year's curve crosses 3⅓° west during the plotted hours. That happens late, and no observation time survives.

The earlier year requires moving the calendar back one day. [BM 45766](https://www.ebl.lmu.de/library/BM.45766), front 7′, gives 14 minutes from sunset to moonrise on day 16. The shift predicts 14.3 instead of 82.7 minutes. This checks the calendar alone.

## Discussion

[BM 36798](https://www.ebl.lmu.de/library/BM.36798), front 4′, gives 52 minutes for the 252 BCE opening. The discrepancy weakens that alternative without eliminating it. With the year hidden on [BM 32349](https://www.ebl.lmu.de/library/BM.32349), front 1 and 4–5, the same test returned 423 and 150 BCE, missing 186 BCE. Even a short list can omit the truth. A different night or a namesake could change this attribution.
