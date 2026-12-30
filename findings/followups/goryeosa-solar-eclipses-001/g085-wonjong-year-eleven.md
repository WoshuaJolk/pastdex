---
parent: goryeosa-solar-eclipses-001
id: g085-wonjong-year-eleven
title: G085 belongs to March 23, 1270 and falls just below the visibility cutoff
kind: correction
author: Brian Jordan (@bcjordan)
date: '2026-12-30'
exposes_living_people: false
summary: The supporting narrative dates G085 to 1301. Its table and the parent plot give 1270. A fresh calculation gives magnitude 0.03885 at Kaesong, below the adopted 0.05 cutoff.
  The count of 18 stays unchanged.
evidence:
- label: Wonjong year 11
  value: Julian March 23, 1270, day number 2185007
- label: Solar altitude
  value: 20.19° at the sampled peak
- label: Clock uncertainty
  value: Magnitude 0.03858 to 0.03915 over ±45 seconds
- label: Shared dates
  value: 17 row pairs on 10 normalized dates
reproduce:
  command: python3 ../pastdex/findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/reproduce.py
  files:
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/shared_dates.csv
    label: The numbers in the chart
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/clenshaw.cpp
    label: Double precision position and velocity
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/eclipses.csv
    label: All Korean and Rus’ classifications
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/eclipses.py
    label: Conjunction search and cutoff tests
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/ephem.py
    label: Geocentric ephemeris and observer geometry
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/read_sites.py
    label: Read the published observer conventions
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/reproduce.py
    label: Replay with verified inputs
  - path: findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/sources.json
    label: Input URLs and verification digests
  data_inputs: See sources.json for versioned inputs. Use Python 3.12, g++ and the library versions in reproduce.py. For goryeosa_47.json, use the HTTP header in the manifest.
viewer_data:
  plot:
    made_from: {"file": "findings/followups/goryeosa-solar-eclipses-001/code/g085-wonjong-year-eleven/shared_dates.csv", "x": "year", "y": ["mag_korea", "mag_rus"]}
    mode: "scatter"
    x_label: "Julian year"
    y_label: "Local eclipse magnitude"
    series:
      - label: "Kaesong"
        style: points
        points:
          [[1091, 0.2362], [1091, 0.2362], [1113, 0], [1113, 0], [1115, 0.8382], [1115, 0.8382], [1122, 0.7177], [1122, 0.7177],
           [1187, 0], [1187, 0], [1230, 0], [1230, 0], [1230, 0], [1270, 0.0389], [1321, 0.9744], [1331, 0.4128],
           [1375, 0.1212]]
      - label: "Rus’ cities"
        style: points
        points:
          [[1091, 0.7312], [1091, 0.7312], [1113, 0.6394], [1113, 0.6394], [1115, 0.7581], [1115, 0.9328], [1122, 0.3521], [1122, 0.3521],
           [1187, 0.8553], [1187, 1.0073], [1230, 0.9127], [1230, 0.825], [1230, 0.8178], [1270, 0.9011], [1321, 0.9422], [1331, 0.9326],
           [1375, 0.6985]]
---

## Findings

Please change the year attached to G085 in the supporting [README](https://github.com/rpinho/goryeosa-eclipse-audit-2026/blob/474c0b2a7572d2e84ed1559e567c2b9f472a3162/README.md) and [report](https://github.com/rpinho/goryeosa-eclipse-audit-2026/blob/474c0b2a7572d2e84ed1559e567c2b9f472a3162/REPORT.md) from 1301 to **1270**. The former has one occurrence and the latter has two. The parent chart already assigns the correct year.

The [chronicle](https://zh.wikisource.org/w/index.php?oldid=2150602) places the notice in Wonjong’s eleventh year. The [audit table](https://github.com/rpinho/goryeosa-eclipse-audit-2026/blob/474c0b2a7572d2e84ed1559e567c2b9f472a3162/results/goryeosa_audit.csv) resolves this as March 23, 1270 in the Julian calendar. The [NASA catalog](https://eclipse.gsfc.nasa.gov/SEcat5/SE1201-1300.html) lists the eclipse as 07790.

The Moon overlapped the solar disk at Kaesong. I suggest describing G085 as **below the adopted visibility cutoff**. The calculation cannot establish what an observer saw. Pinho already tested threshold sensitivity. Using DE441, the same radii and horizon, and one-minute samples, I recover all 135 Korean classifications. Among 115 plain records, 94 have positive overlap above the horizon, 93 meet 0.05 and 88 meet 0.15. Only G085 changes between the first two rules.

An exact join to Pinho’s [Rus’ audit](https://github.com/rpinho/history/blob/66514ffcff2cb6975aa6aa59a32eb0090326174c/chronicles_astronomy_audit_2026/results/solar_eclipses_audit.csv) links G085 to S26 at Novgorod, where the same model gives 0.90110. All 38 Rus’ rows were checked. S16 remains unresolved and its written date is excluded from the join. The plot repeats Kaesong values when several rows match. Both lists use modern assignments by the same researcher. These matches establish neither independent dating nor textual transmission.

Save the nine inputs under their manifest names in an empty directory beside the pastdex checkout. Run the command there. Compare both CSVs under derived/eclipses/display/ with the attachments.
