---
id: "roman-dodecahedra-001"
name: "Roman dodecahedra"
batch_count: null
short_description: "Taller Roman dodecahedra tended to have wider holes"
claim: "Across 41 Roman dodecahedra, the estimated scaling exponent for mean hole diameter against height was 0.71 (99% confidence interval 0.21 to 1.06). This candidate result supports Guggenberger’s earlier argument against a single set of gauge sizes shared across workshops."
claim_type: "confirmation"
kind: "technique"
topic: "craft"
subjects:
- "Roman (ancient Italian culture or period)"
- "Castings (object genre)"
- "Bronze (metal)"
categories:
- "material-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns a pattern in published measurements. Ebiclioglu compiled them from J. Thiel’s adaptation of Robert Nouwen’s 1993 catalogue."
human_remains: false
exposes_living_people: false
tested_on: "No objects were held out for an independent test."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: data-plot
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
- label: "Sample"
  value: "42 objects had all twelve hole widths and opposite pairs recorded. Of these, 41 had a recorded height."
- label: "Shared gauge prediction"
  value: "If every gauge had the same set of sizes, average hole width would stay constant as height increased."
- label: "Observed trend"
  value: "The estimated exponent was 0.71. The 99% confidence interval ran from 0.21 to 1.06."
- label: "Taller objects"
  value: "For the 33 objects at least 50 mm tall, the mean of the ten smallest widths still rose with height. The 99% interval included zero."
- label: "Near matches"
  value: "We counted 159 gaps of 0.5 mm or less among the ten smallest holes per object. Simulations gave about 137. The excess depended on which objects we included."
- label: "Main weakness"
  value: "Different people measured the holes. Two sets of measurements for the Bad Cannstatt object differed by up to 2.6 mm."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-dodecahedra-001/chart-data.csv", "x": "height", "y": ["mean_width"]}
    mode: "scatter"
    x_label: "Object height (mm)"
    y_label: "Average hole width (mm)"
    series:
      - label: "Average hole width (mm)"
        style: points
        points:
          [[40, 18.5], [41, 14.21], [43, 15.79], [43, 16.5], [46, 12.46], [46, 14], [47.6, 14.28], [49, 14.33],
           [50, 14.17], [50, 17.17], [51, 16.33], [52, 18], [52, 18.29], [55, 15.83], [55, 19.04], [56, 14.75],
           [57, 15.5], [58, 20.38], [58.5, 15.42], [59, 21], [60, 15.86], [60, 16.5], [60, 16.54], [60, 20.12],
           [61, 17.29], [61, 19.25], [61.5, 18.34], [62, 16.25], [62, 16.25], [62, 19.25], [64, 14.83], [65, 16.96],
           [65, 21.08], [66, 18.93], [66.5, 17.11], [67, 21.33], [68, 22], [70, 19.75], [72, 16.67], [80, 27.08],
           [99, 34]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-dodecahedra-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Robert Nouwen’s 1993 catalogue of Roman dodecahedra, as adapted by J. Thiel. We used Ebiclioglu’s 2026 transcription of those measurements. We accessed both sources on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Robert Nouwen’s 1993 catalogue of Roman dodecahedra, as adapted by J. Thiel. We used Ebiclioglu’s 2026 transcription of those measurements. We accessed both sources on 2026-12-23."
  release: ""
  license: "Nouwen’s catalogue as adapted by Thiel (licence not recorded in our notes). Ebiclioglu’s transcription of the measurements (licence not recorded in our notes). We use facts with attribution. The exported compilation lists CC BY 4.0. The MIT licence covers the code."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Robert Nouwen’s 1993 catalogue in J. Thiel’s archived German adaptation, checked for hole measurements and opposite pairs."
  - "Michael Guggenberger, 260 Jahre Dodekaeder-Forschung, Ferdinandeum 80 (2000), pp. 67–84, a German review of proposed uses."
  - "Ebiclioglu’s 2026 dataset and English account of tests of 25 proposed uses."
  result: "Guggenberger had already argued in 2000 that the holes lacked a common standard. The author reported that the two largest holes faced each other on 26 of 36 objects and linked them to casting. Ebiclioglu tested 25 uses, including a workshop gauge. None met all its predictions. Our comparison asks how average hole width varies with height. The Portable Antiquities Scheme blocked automated access. We could not check its records."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Taller Roman dodecahedra tended to have wider holes. That weighs against a shared set of standard sizes, but the objects’ purpose remains unknown.

## Introduction

These hollow bronze objects have twelve five-sided faces, each with a round hole. A gauge measures a rod’s thickness by the smallest hole it fits through.

With standard gauges, the same rod should fit equally well across workshops. In 2000 Michael Guggenberger argued that the holes lacked a common standard. The author noted the equal holes at Goodrich Castle. The catalogue gives 14.28 mm for each.

## Methods

We used Ebiclioglu’s compilation of Robert Nouwen’s 1993 catalogue. It lists all twelve widths and opposite pairs for 42 objects. For 41 objects we compared height with the average of all twelve widths. An AI read the sources. No specialist checked its reading.

We chose five tests after seeing about 11 entries but before calculating trends. Our main control simulated gauges with a shared set of sizes. We added small measurement errors and rounded the widths. We also simulated ornaments whose holes grew with height. We had no museum examples of known use.

## Results

Two points overlap. Average widths varied even at the same height.

An exponent describes how width varies with height. Zero means constant width. One means proportional growth. Simulated gauges gave nearly zero and ornaments nearly one. Our estimate was 0.71. The 99% confidence interval ran from 0.21 to 1.06.

We sorted each object’s ten smallest widths. Across 42 objects we counted 159 gaps of 0.5 mm or less between neighbours. Random widths with similar spread and rounding gave about 137 matches. False alarms occurred in 2% of random trials.

The two widest holes faced each other on 24 of 42 objects. Chance predicts about four. We found no clear pattern for sighting or a strict weight standard in Roman ounces.

## Discussion

Guggenberger suggested that the two widest holes served in casting. The height trend held for the ten smallest holes. After seeing the results, we kept only the 33 objects at least 50 mm tall. The 99% interval then included zero.

Well-spaced sizes should give fewer near matches than chance. In later checks, the excess weakened without the five objects with the most matches. It almost vanished among the 13 recorded to half a millimetre.

Measurements at Bad Cannstatt differed by up to 2.6 mm. The authors may have reasons we cannot see. We have not contacted them.

Personal gauges and ornaments remain possible. One team could remeasure about 40 objects to 0.1 mm. A microscope could reveal differences in wear between smaller holes and possible casting openings.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/dodecahedra/>.
