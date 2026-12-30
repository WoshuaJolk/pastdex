---
id: lunar-eclipses-1808-001
name: Caldas and Giesecke on the 1808 lunar eclipses
batch_count: 2
short_description: Why a May 9 observation belongs on May 10, and where to find accounts of both lunar eclipses
  of 1808.
claim: This candidate comparison links two printed accounts to the ungraded eclipses in rows 26 and 27 of Boissel
  and Guillet’s catalogue. Reading Caldas’s times from noon places the May 9 observation on May 10 by the civil
  calendar.
claim_type: confirmation
kind: event
topic: ideas
subjects:
- Lunar eclipses
- Periodicals
- Diaries
categories:
- documents
- astronomical-dating
status: candidate
vouched_by: null
region: null
discoverer: Carson Olafson (@carson-olaf)
discovered_date: '2026-12-27'
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates:
- '1808-05-10'
- '1808-11-03'
reported_to: not yet
community_contact: null
location: none
location_reason: The comparison concerns dated descriptions of two lunar eclipses visible from large parts
  of the world.
provenance: no-object
provenance_note: The evidence consists of two published eyewitness texts and a public table of astronomical
  events. The claim concerns their dates and descriptions.
human_remains: false
exposes_living_people: false
identifiers:
- Semanario del Nuevo Reyno de Granada 21 (1808), p. 199
- Meddelelser om Grønland 35 (1910), p. 177
- 10.5281/zenodo.18461205
summary_rows:
- label: May 10
  value: Caldas in Bogotá
- label: November 3
  value: Giesecke in Godthaab
- label: Brightness grades
  value: Both unassigned
viewer: table
viewer_data:
  table:
    columns:
    - Civil date
    - Printed source
    - Words on the page
    - English
    - Catalogue
    rows:
    - - 10 May 1808
      - Caldas, p. 199
      - naranjado … roxiso
      - orange … reddish
      - Row 26, ungraded
    - - 3 November 1808
      - Giesecke, p. 177
      - kaum merkbarer Glimmer
      - barely perceptible glimmer
      - Row 27, ungraded
    caption: Each row describes a different eclipse. AI agents translated the phrases from Spanish and German.
      The ellipsis skips words in Caldas’s sentence. Neither phrase supplies a brightness grade.
reproduce:
  command: python3 findings/code/lunar-eclipses-1808-001/check.py CMIP7_Lunar_Eclipses_SAOD_Boissel_Guillet_January_2026.zip
  files:
  - path: findings/code/lunar-eclipses-1808-001/check.py
    label: Check the dates and compare the transcription with the v1 workbook
  - path: findings/code/lunar-eclipses-1808-001/accounts.csv
    label: Two source passages and the corresponding catalogue cells
  repo: null
  data_inputs: Use Python 3.10+ and the unchanged v1 ZIP from https://zenodo.org/records/18461205. The full
    run checks the archive checksum, sheet, headings, two rows and adjacent numeric controls. Without the ZIP
    the program verifies only the transcribed values and date conversion. Check the printed passages separately.
credit:
  observed_by: Francisco José de Caldas and Karl Ludwig Giesecke, 1808
  measured_by: Lucas Boissel and Sébastien Guillet compiled the eclipse table. Both 1808 luminosities are unassigned.
  found_by: Carson Olafson directed the source comparison. AI agents inspected the pages, translated the excerpts,
    checked the dates and drafted the entry.
data:
  source: Caldas, Semanario del Nuevo Reyno de Granada, no. 21, p. 199 (https://babel.banrepcultural.org/digital/collection/p17054coll26/id/1566/).
    Giesecke, Meddelelser om Grønland 35, p. 177 (https://archive.org/details/meddelelseromgr351910denm/page/n228/mode/1up).
    Boissel and Guillet (https://zenodo.org/records/18461205).
  release: 22 May 1808 issue, 1910 edition, Zenodo v1 published 2 February 2026
  license: Boissel and Guillet, Zenodo 18461205, CC BY 4.0. Brief credited phrases from the 1808 and 1910 editions
    with new English translations. No image rights claimed.
  usage_rules: Link to the scans at Banco de la República and the MBLWHOI Library copy at Internet Archive.
    This entry includes no page images or third-party translations.
known_check:
  date: '2026-12-30'
  sources:
  - Museo Nacional de Colombia, Caldas, item 29, https://www.museonacional.gov.co/Publicaciones/Expo_en_casa/Documents/CALDAS.WEB.pdf#page=42
  - NASA lunar eclipse catalogue, https://eclipse.gsfc.nasa.gov/LEcat5/LE1801-1900.html
  - Boissel and Guillet v1, https://zenodo.org/records/18461205
  - Pastdex catalogue, https://github.com/WoshuaJolk/pastdex/tree/b96162b9d1c93a226cfac12f7e4378bba3b19126/findings
  - Caldas, Semanario, no. 21, p. 199, https://babel.banrepcultural.org/digital/collection/p17054coll26/id/1566/
  - Giesecke, Meddelelser om Grønland 35 (1910), p. 177, https://archive.org/details/meddelelseromgr351910denm/page/n228/mode/1up
  - Historical astronomical day convention, NIST, https://www.nist.gov/blogs/taking-measure/everyday-time-and-atomic-time-part-4
  result: Searched in Spanish, German and English for Caldas’s Bogotá report, Giesecke’s Greenland journal
    and eclipse catalogues. Colombia’s National Museum already lists the May report. We checked the 1808 issue
    and the 1910 edition. Earlier journal editions and whether the compilers used either account remain unresolved.
    We make no claim of precedence.
---

## Plain-language summary

Francisco José de Caldas dated a lunar eclipse in Bogotá May 9, 1808. A modern catalogue dates it May 10. Both dates work if you start the astronomer’s day at noon.

## Introduction

[Boissel and Guillet](https://zenodo.org/records/18461205) list two total lunar eclipses in 1808 and give neither a brightness grade. We traced one printed description for each date and checked how much the witnesses actually tell us about the Moon’s appearance.

## Methods

On [printed page 199 of the *Semanario*, issue 21](https://babel.banrepcultural.org/digital/collection/p17054coll26/id/1566/), find the lower heading dated May 9. The first two entries under *Tiempo verdadero* give 13:58:40 and 15:31:36 for the beginning and end of totality, when the whole Moon was in Earth’s shadow. Using the [historical convention of counting from noon](https://www.nist.gov/blogs/taking-measure/everyday-time-and-atomic-time-part-4), those readings become 01:58:40 and 03:31:36 on May 10 in local apparent solar time.

The elapsed time is 1 hour, 32 minutes and 56 seconds. [NASA’s catalogue](https://eclipse.gsfc.nasa.gov/LEcat5/LE1801-1900.html) gives 92.8 minutes for the May 10 eclipse. The duration checks the eclipse match, but it is the noon convention that resolves the date. Caldas’s heading doesn’t state that convention.

## Results

Caldas describes orange, reddish and darker patches after the clouds cleared. For the other eclipse, see the Thursday, November 3 entry under *Godthaab 1808* on [page 177 of Karl Ludwig Giesecke’s journal](https://archive.org/details/meddelelseromgr351910denm/page/n228/mode/1up). He saw a barely perceptible glimmer on the Moon’s northern side.

The dates match rows 26 and 27 of the sheet `TLE_SAOD_1750_2022`. In both rows the workbook records `NaN` for brightness and for all three estimates of how much light particles in the stratosphere block. These are missing values.

## Discussion

[Colombia’s National Museum](https://www.museonacional.gov.co/Publicaciones/Expo_en_casa/Documents/CALDAS.WEB.pdf#page=42) already catalogued Caldas’s account as item 29. We don’t know whether the compilers considered either passage. Caldas describes parts of the Moon, and Giesecke gives no precise time for the glimmer. A catalogue editor can link the accounts while leaving both grades open. Neither description establishes a volcanic cause.

Carson Olafson directed the comparison. AI agents read the pages, translated the short excerpts, checked the dates and drafted the report. The translations await independent human review.
