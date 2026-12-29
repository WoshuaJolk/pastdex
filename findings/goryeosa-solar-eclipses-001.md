---
id: "goryeosa-solar-eclipses-001"
name: "Goryeosa (juan 47, Astronomy Treatise I)"
batch_count: null
short_description: "18 of 115 plain solar eclipse entries in the Goryeosa (1012-1391 CE) could not be seen from Kaesong"
claim: "Of 115 undated-qualifier plain solar eclipse entries in Goryeosa juan 47 (1012-1391 CE, Julian calendar), 18 could not have been seen from Kaesong anywhere in the +-3 sigma Delta-T band (15 stay invisible even under a +-1 hour shift), yet all 18 were real eclipses elsewhere on Earth that day (random new-moon hit rate 19.4%, p = 2e-11). Sixteen were invisible across Korea and Chinese capitals, with a sharp era split in shared Chinese court lists (0 of 12 before 1260 vs 3 of 4 under Yuan, Fisher p = 0.007)."
claim_type: "correction"
kind: "event"
topic: "ideas"
subjects:
- "Goryeo"
- "Chinese (language)"
- "Annals (histories, without comment)"
- "Solar eclipses"
categories:
- "astronomical-dating"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns dated solar eclipse records in the compiled Goryeosa (1451 CE) and contemporaneous Song, Jin, and Yuan dynastic histories, read from public-domain transcriptions on Chinese Wikisource."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. The audit tests astronomical visibility of historical chronicle dates rather than proposing a new script reading."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-15"
viewer: data-plot
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "DOI: 10.5281/zenodo.25245090"
- "Chinese Wikisource Goryeosa juan 47 (revid 2150602)"
summary_rows:
- label: "Plain eclipse entries"
  value: "115 total (1012-1391 CE, Julian calendar)"
- label: "Invisible at Kaesong"
  value: "18 of 115 across +-3 sigma Delta-T (15 even at +-1 hour)"
- label: "Real eclipses on Earth"
  value: "18 of 18 (random new moon rate 19.4%, p = 2e-11)"
- label: "Yuan-era Chinese list overlap"
  value: "3 of 4 invisible misfits (vs 0 of 12 in Song/Jin, Fisher p = 0.007)"
- label: "Independent checks"
  value: "135 of 135 classes match across 3 orbital engines; 133 of 133 match NASA Canon"
- label: "Specialist review"
  value: "None yet (2 clean-room AI referee rounds passed)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/goryeosa-solar-eclipses-001/goryeosa_plain_eclipses.csv", "x": "year", "y": ["magnitude"], "by": "group"}
    mode: "scatter"
    x_label: "Julian year (CE)"
    y_label: "Eclipse magnitude at Kaesong"
    series:
      - label: "Visible at Kaesong (V)"
        style: points
        points:
          [[1012, 0.51], [1014, 0.29], [1015, 0.59], [1021, 0.88], [1026, 0.82], [1029, 0.64], [1040, 0.76], [1043, 0.35],
           [1046, 0.53], [1047, 0.13], [1049, 0.09], [1053, 0.59], [1059, 0.23], [1068, 0.67], [1069, 0.84], [1073, 0.89],
           [1075, 0.68], [1080, 0.87], [1091, 0.24], [1100, 0.23], [1101, 0.44], [1115, 0.84], [1118, 0.47], [1120, 0.83],
           [1122, 0.72], [1123, 0.41], [1129, 0.66], [1145, 0.92], [1149, 0.53], [1154, 0.15], [1155, 0.48], [1158, 0.56],
           [1160, 0.74], [1162, 0.65], [1163, 0.47], [1164, 0.19], [1167, 0.22], [1169, 0.52], [1173, 0.88], [1174, 0.92],
           [1176, 0.27], [1183, 0.97], [1189, 0.83], [1198, 0.81], [1210, 0.65], [1214, 0.67], [1216, 0.31], [1217, 0.39],
           [1218, 0.24], [1221, 0.69], [1223, 0.65], [1243, 0.88], [1245, 0.97], [1246, 0.35], [1249, 0.81], [1252, 0.97],
           [1260, 0.37], [1268, 0.41], [1271, 0.16], [1272, 0.5], [1275, 0.83], [1277, 0.97], [1282, 0.62], [1289, 0.05],
           [1290, 0.51], [1292, 0.83], [1294, 0.14], [1297, 0.36], [1299, 0.15], [1303, 0.89], [1312, 0.64], [1315, 0.72],
           [1319, 0.57], [1321, 0.97], [1329, 0.31], [1331, 0.41], [1343, 0.56], [1344, 0.27], [1346, 0.47], [1347, 0.18],
           [1354, 0.34], [1358, 0.53], [1361, 0.78], [1366, 0.94], [1369, 0.79], [1373, 0.37], [1374, 0.27], [1375, 0.12],
           [1377, 0.52], [1381, 0.48], [1388, 0.65], [1390, 0.99], [1391, 0.42]]
      - label: "Invisible at Kaesong (E)"
        style: points
        points:
          [[1060, 0], [1076, 0], [1079, 0], [1106, 0], [1143, 0], [1170, 0], [1184, 0], [1185, 0],
           [1187, 0], [1197, 0], [1209, 0], [1228, 0], [1230, 0], [1270, 0.04], [1286, 0], [1304, 0],
           [1322, 0], [1350, 0]]
reproduce:
  command: "python3 src/build_chinese.py && python3 src/audit.py && python3 src/controls.py all && python3 src/copy_baseline.py"
  files:
    - path: findings/code/goryeosa-solar-eclipses-001/goryeosa_plain_eclipses.csv
      label: The numbers in the chart
  repo: "https://github.com/rpinho/goryeosa-eclipse-audit-2026"
  data_inputs: "Chinese Wikisource revisions: Goryeosa juan 47 (2150602), juan 10 (2150588), juan 32 (2150550), juan 50 (2153168); Songshi juan 52 (14169776); Jinshi juan 20 (14171333); Yuanshi juan 48 (14171649). Ephemeris: JPL DE441 via Skyfield. Delta-T: Stephenson, Morrison & Hohenkerk (2016) and Morrison et al. (2021), HMNAO hmnao_a_2021. Calendar conversion: sanmiao 0.2.12 (D. P. Morgan). Cross-check: NASA Five Millennium Canon (Espenak & Meeus 2006)."
credit:
  observed_by: "Goryeo court astronomers and 1451 CE Goryeosa compilers; digitized on Chinese Wikisource"
  measured_by: "AI agents (Claude), directed by Ricardo Pinho; independently re-implemented in Astropy and ERFA"
  found_by: "Ricardo Pinho (@rpinho), with AI agents (Claude)"
data:
  source: "Chinese Wikisource (Goryeosa juan 47, 10, 32, 50; Songshi juan 52; Jinshi juan 20; Yuanshi juan 48), JPL DE441, HMNAO hmnao_a_2021, NASA Five Millennium Canon, and sanmiao 0.2.12."
  release: "v1.0 (DOI 10.5281/zenodo.25245090)"
  license: "Classical texts are public domain; Wikisource markup is CC BY-SA 4.0; sanmiao is MIT; derived audit tables and code in our repository are CC BY 4.0."
  usage_rules: "Only our derived eclipse magnitudes and classes are attached here. Full source scripts and raw Wikisource JSON snapshots are archived at Zenodo DOI 10.5281/zenodo.25245090."
known_check:
  date: "2026-12-15"
  sources:
  - "F. Richard Stephenson, Historical Eclipses and Earth's Rotation (1997) and abstract of Eclipse records in early Korean history: the Koryosa (Highlights of Astronomy)."
  - "Stephenson, Morrison & Hohenkerk (2016, 2018) and Morrison et al. (2021) on East Asian eclipse records and Delta-T."
  - "Park & La (1994), Lee (2008), and Yang (2018-2019) on Samguk sagi eclipses; Yoshida (2020) on Japanese Xuanming predictions."
  - "Ahn Sang-Hyun (2008) on total-eclipse phrasing (cited via referee report; full text not read)."
  result: "Stephenson previously examined Goryeosa eclipse records, so we do not claim to be the first to inspect them. We found no prior open, reproducible per-record audit with +-3 sigma Delta-T bands, explicit visibility classes, separation of prediction phrasing, and an era-split base-rate copy test against Song, Jin, and Yuan treatise lists. Search was limited to English and accessible East Asian abstracts."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Eighteen of the 115 solar eclipses written as plain observations in Korea's *Goryeosa* chronicle (1012 to 1391 CE) could not have been seen from the capital, Kaesong. All 18 were real eclipses elsewhere on Earth that day, showing that court calendars and Yuan-era announcements entered the chronicle as unqualified eclipses.

## Introduction

The *Goryeosa* (高麗史, juan 47, compiled in 1451 CE) records solar eclipses of the Goryeo dynasty from 1012 to 1391 CE. Historians know that East Asian courts sometimes logged predicted eclipses alongside observed ones, and *Goryeosa* juan 50 states that Goryeo used the old Tang Xuanming calendar (822 CE) whose eclipse times did not match the sky. We audited every dated entry against modern orbital calculations to separate visible eclipses from predictions, borrowed reports, and scribal errors.

## Methods

We parsed all 135 dated eclipse entries from Chinese Wikisource (revid 2150602) and converted every lunisolar date by two independent paths: `sanmiao` 0.2.12 Goryeo tables and an independent astronomical lunisolar reconstruction (135 of 135 agree after one regnal-year fix verified against juan 10). Before running the audit, we froze a visibility rule (topocentric magnitude at least 0.05 at Kaesong with the Sun above -0.83 degrees, evaluated across the +-3 sigma Delta-T band using JPL DE441 and HMNAO `hmnao_a_2021`) and negative controls. Two blind re-implementations using Astropy and jplephem/ERFA independently checked all 135 dates.

## Results

Of 115 plain "日食" (solar eclipse) entries, 93 were visible at Kaesong (V), 18 were real eclipses invisible at Kaesong across the full +-3 sigma Delta-T band (E), 2 had no eclipse anywhere at that new moon (N), and 2 did not fall at a new moon (D). Fifteen of the 18 invisible entries remain invisible even with a +-1 hour Delta-T shift. Because only 19.4% of new moons in 918 to 1392 CE produced an eclipse anywhere on Earth, having 18 of 20 dated misfits land on real eclipses rules out random misdates (p = 2e-11).

Sixteen of the 18 were invisible across the entire Korean peninsula and at the Chinese capitals. In an exploratory base-rate test against eclipses invisible at both Kaesong and the contemporaneous Chinese capital, plain Goryeo misfits overlapped the Chinese treatise lists in 0 of 12 cases under Song and Jin (1012 to 1259 CE) versus 3 of 4 cases under Yuan (1260 to 1367 CE; Fisher p = 0.007). All 8 explicitly marked prediction entries (4 failed, 1 due, 3 Yuan announcements) were also real eclipses invisible from Kaesong. All 135 classes matched across three independent orbital engines, and 133 of 133 matched the NASA Five Millennium Canon. Three of the 4 N/D entries have single-character scribal fixes, with G103 (1306 CE) confirmed directly by *Goryeosa* juan 32 (辛未).

## Discussion

Two frozen controls failed as originally written and are disclosed: the 763 BCE Assur historical anchor reached magnitude 0.9498 against a 0.95 cutoff, and the initial day-shift control had 3 of 575 false hits from its date-matching window (0 of 565 after amendment). Our copy test covers only the Song, Jin, and Yuan treatise lists, not the Liao calendar or unrecorded court announcements, and cannot distinguish contemporaneous Yuan announcements from 1451 CE compile-time backfill from the *Yuan Shi*. Reconstructing the Xuanming eclipse calculation printed in *Goryeosa* juan 50 is the direct test to confirm which pre-1260 misfits Goryeo astronomers computed themselves.

AI agents (Claude) wrote the analysis code and drafted this entry under Ricardo Pinho's direction, and two clean-room AI referee rounds audited the study. No human specialist in Korean historical astronomy has reviewed it yet. Full code, raw texts, and referee reports are archived at <https://doi.org/10.5281/zenodo.25245090>.
