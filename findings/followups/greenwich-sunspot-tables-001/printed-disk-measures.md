---
parent: greenwich-sunspot-tables-001
id: printed-disk-measures
title: Greenwich’s printed disk measures put group 8875 south of the equator on all eight days
kind: follow-up
author: James Guillochon (@guillochon)
date: '2026-12-31'
exposes_living_people: false
summary: The daily tables also print each group’s distance from the disk center and its position angle. For group 8875 both fit the southern latitude on all eight days. NASA’s values fit the northern one, so its distances and angles need correcting too.
evidence:
- label: Printed measures against a southern group
  value: 0.0005 to 0.0024 solar radii apart
- label: Printed measures against a northern group
  value: 0.166 to 0.298 solar radii apart
- label: NASA values that need correcting
  value: 8 latitudes, 8 distances and 8 position angles
- label: Other wrong position angles
  value: 2 in REV3 and 3 in the printed tables
- label: Control with latitudes reversed
  value: 2,092 of 2,092 rows caught in 1919 and 2,656 of 2,696 in 1918
reproduce:
  command: python3 findings/followups/greenwich-sunspot-tables-001/code/printed-disk-measures/check_measures.py FOLDER
  files:
  - path: findings/followups/greenwich-sunspot-tables-001/code/printed-disk-measures/check_measures.py
    label: Disk geometry, catalog comparison and control
  - path: findings/followups/greenwich-sunspot-tables-001/code/printed-disk-measures/measures.csv
    label: The eight printed rows for group 8875
  - path: findings/followups/greenwich-sunspot-tables-001/code/printed-disk-measures/other_rows.csv
    label: Five more rows with a wrong position angle
  data_inputs: "FOLDER holds g1918.txt, g1919.txt, 1918.REV3.txt and 1919.REV3.txt from the parent finding's sources.json. The script checks their SHA-256 digests."
---

## Findings

The parent finding compares the latitudes in the printed tables with those in NASA's file. The same printed rows hold a second test. Under "Measures", Greenwich gives each group's distance from the center of the disk and its position angle from the Sun's north pole. Both depend on whether the group is north or south of the equator.

I read the eight rows for group 8875 on [D18](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=27), [D19](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=28) and [D20](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=29). I then calculated the distance and angle for each sign of the latitude. Each cell gives the distance in solar radii, then the angle.

| 1919 | Printed | Calculated, south | Calculated, north | NASA |
| --- | --- | --- | --- | --- |
| Apr 3 | 0.572, 89.5° | 0.570, 89.6° | 0.597, 72.7° | 0.596, 72.9° |
| Apr 4 | 0.352, 87.1° | 0.351, 87.0° | 0.398, 61.8° | 0.397, 62.1° |
| Apr 5 | 0.091, 83.6° | 0.091, 83.9° | 0.226, 23.5° | 0.224, 23.8° |
| Apr 6 | 0.171, 272.6° | 0.170, 273.0° | 0.264, 320.2° | 0.263, 319.8° |
| Apr 7 | 0.377, 269.4° | 0.376, 269.2° | 0.427, 298.3° | 0.426, 298.0° |
| Apr 8 | 0.606, 267.9° | 0.604, 267.7° | 0.633, 287.5° | 0.633, 287.4° |
| Apr 9 | 0.744, 269.0° | 0.742, 269.0° | 0.757, 281.7° | 0.757, 281.5° |
| Apr 10 | 0.884, 263.4° | 0.882, 263.4° | 0.898, 282.6° | 0.898, 282.5° |

- **The minus sign is not a misprint in the latitude column.** The printed measures give the same answer on all eight days.
- **NASA's distances and angles are also wrong for this group.** They fit a northern group to within 0.003 solar radii. The likely reason is that they were calculated from the latitude after its sign had changed. A correction to the sign alone would leave 16 wrong values.
- **A neighboring group supports the southern position.** On April 5 the table puts group 8871 at +5.7°, north of the Sun's equator, and group 8875 at −5.7°, south of it. They are 0.9° apart along the equator. With a plus sign the two would nearly coincide. The [ledger](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=111) describes 8875 as forming on the same meridian as groups 8871 and 8872.
- **Comparing disk positions catches a whole track with reversed signs.** The parent's geometry check misses this case. I flagged rows where the NASA and REV3 positions were more than 0.04 solar radii apart. This finds all eight rows of group 8875, and the three rows of group 8449 in March 1918 that are already in the parent's audit. As a control I reversed every latitude and recalculated the position. The comparison caught 2,092 of 2,092 rows in 1919 and 2,656 of 2,696 in 1918. The 40 it missed were all within 1.0° of the equator.
- **The comparison also finds five wrong position angles outside NASA's file.** In these rows the latitudes agree but the positions do not, so I read them on the printed pages. NASA's angle fits the latitude and longitude in all five.

| Row | Calculated | Printed | REV3 | NASA | Where the error is |
| --- | --- | --- | --- | --- | --- |
| 8418, Feb 1, 1918 ([D9](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1918_greenwich-observations.pdf#page=18)) | 288.8° | 288.8° | 28.8° | 288.9° | REV3 |
| 8643, Aug 24, 1918 ([D48](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1918_greenwich-observations.pdf#page=57)) | 200.5° | 200.5° | 20.5° | 200.4° | REV3 |
| 8660, Aug 31, 1918 ([D50](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1918_greenwich-observations.pdf#page=59)) | 122.4° | 112.4° | 112.4° | 122.4° | Printed table |
| 8914, Jun 5, 1919 ([D29](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=38)) | 262.8° | 226.9° | 226.9° | 262.7° | Printed table |
| 9007, Aug 18, 1919 ([D44](https://www.ngdc.noaa.gov/stp/space-weather/online-publications/greenwich/1919_greenwich-observations.pdf#page=53)) | 133.3° | 103.3° | 103.3° | 133.6° | Printed table |

## Limits

- Greenwich derived the latitude from these same measures. Their agreement rules out a copying or printing error in the sign, but it is not a second observation of the Sun. The Mount Wilson sunspot drawings, which begin in 1917, could provide one. Their data site was offline on December 31, 2026.
- The comparison needs the REV3 tables, so it cannot find an error that both digital series share.
- Claude (Anthropic) read the printed rows, wrote the script and drafted this text. No specialist has reviewed it.
