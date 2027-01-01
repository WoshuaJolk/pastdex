---
id: "nickiforov-list-of-nova-stars-001"
name: "List of nova stars (Nickiforov, 2010)"
batch_count: null
short_description: "Before AD 300, we counted 14 of 26 guest star reports and 4 of 42 comet first sightings in the celestial court"
claim: "Before AD 300, 14 of 26 guest star reports and 4 of 42 comet first sightings had more than half their weighted sky area inside the celestial court. This candidate pattern emerged in an exploratory comparison using Nickiforov’s list and broad court boundaries."
claim_type: "confirmation"
kind: "event"
topic: "ideas"
subjects:
- "East Asian"
- "Chinese (language)"
- "Histories (literary genre)"
- "Astronomy"
- "Comets"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "This study compares reports in a published list and digital editions of historical texts. It concerns how people recorded sightings."
human_remains: false
exposes_living_people: false
tested_on: "No reports were held out to test the court pattern. In a separate test of 101 reports, all five known supernovae ranked in the top 20 only when we gave longer sightings extra weight. We had to guess that weight. With position and date alone, one ranked 48th."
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
- "Nickiforov (2010), List of nova stars, appendix entries N1–N26"
- "漢書, 卷26"
- "後漢書, 卷100, 卷101 and 卷102"
- "晉書, 卷13"
- "VizieR I/239"
- "VizieR B/gcvs"
summary_rows:
- label: "Before AD 300"
  value: "14 of 26 guest star reports met the broad court rule."
- label: "Comet control"
  value: "4 of 42 first sightings met the same rule."
- label: "Court size"
  value: "About 15% of the visible sky."
- label: "From AD 900"
  value: "Average overlap was 26% for guest stars and 28% for comets."
- label: "Main weakness"
  value: "We noticed the gap after roughly 60 comparisons. Adjusting for those comparisons gave p ≈ 0.007 for the broad court and p ≈ 0.4 for the three walled enclosures alone."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/nickiforov-list-of-nova-stars-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Average overlap with the celestial court (%)"
    unit: "%"
    mark: [1]
    rows:
      - "Before AD 300"
      - "AD 300–899"
      - "From AD 900"
    series:
      - label: "Guest stars"
        values: [57, 41, 26]
      - label: "Comet first sightings"
        values: [18, 29, 28]
  table:
    columns:
    - "Period"
    - "Measure"
    - "Guest stars"
    - "Comet first sightings"
    rows:
    - - "Before AD 300"
      - "Mostly inside broad court"
      - "14 of 26"
      - "4 of 42"
    - - "Before AD 300"
      - "Average overlap"
      - "57%"
      - "18%"
    - - "AD 300–899"
      - "Average overlap"
      - "41%"
      - "29%"
    - - "From AD 900"
      - "Average overlap"
      - "26%"
      - "28%"
    mark:
    - 1
    - 2
    caption: "We counted reports with more than half their weighted sky area inside the court. Percentages show each group’s mean share inside. Before AD 300, two-sided tests gave p = 0.00012 for counts (Fisher’s exact test) and p = 0.00006 for means (400,000 shuffles). Both values are unadjusted."
reproduce:
  command: null
  files:
    - path: findings/code/nickiforov-list-of-nova-stars-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Mihael G. Nickiforov (2010), List of nova stars, appendix to Estimate of the Chinese astronomy development through the descriptions of nova observations, Bulgarian Astronomical Journal 13, 116–139. The list draws on Xu, Pankenier and Jiang (2000), East Asian Archaeoastronomy. Chinese Wikisource supplied the dynastic histories and Goryeosa. The AD 64 account appears in a note in the Hou Han shu (後漢書, 卷101). The map used Stellarium’s Chinese star patterns and star positions from the Hipparcos part of The Hipparcos and Tycho Catalogues (ESA, 1997, VizieR I/239). The separate explosion test used the General Catalogue of Variable Stars (VizieR B/gcvs). We accessed the list, digital texts and sky data on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Mihael G. Nickiforov (2010), List of nova stars, appendix to Estimate of the Chinese astronomy development through the descriptions of nova observations, Bulgarian Astronomical Journal 13, 116–139. The list draws on Xu, Pankenier and Jiang (2000), East Asian Archaeoastronomy. Chinese Wikisource supplied the dynastic histories and Goryeosa. The AD 64 account appears in a note in the Hou Han shu (後漢書, 卷101). The map used Stellarium’s Chinese star patterns and star positions from the Hipparcos part of The Hipparcos and Tycho Catalogues (ESA, 1997, VizieR I/239). The separate explosion test used the General Catalogue of Variable Stars (VizieR B/gcvs). We accessed the list, digital texts and sky data on 2026-12-23."
  release: ""
  license: "Chinese Wikisource texts (CC BY-SA). Nickiforov’s list (licence not recorded in our notes). East Asian Archaeoastronomy (licence not recorded in our notes). Stellarium Chinese star patterns (licence not recorded in our notes). Hipparcos and Tycho Catalogues (licence not recorded in our notes). General Catalogue of Variable Stars (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Green and Stephenson (2003), The Historical Supernovae, a review of historical observations."
  - "Hoffmann and Vogt (2019–2020), studies of East Asian guest stars and possible modern counterparts."
  - "Mihael G. Nickiforov (2010), Estimate of the Chinese astronomy development through the descriptions of nova observations, a study of the distribution of recorded guest stars."
  - "D. L. Neuhäuser, R. Neuhäuser and colleagues (2025), a reassessment of proposed historical novae."
  - "Guo and colleagues (2026), a study of possible guest stars in Chinese accounts of the Moon passing in front of planets."
  result: "Nickiforov already described clusters among the early reports. The author questioned how well they traced stellar explosions and suggested that beliefs may have influenced the records. The brief search found no earlier comparison with comet first sightings in the same histories. The review excluded a withdrawn critique. The search notes do not establish which languages or print catalogues were covered. Priority remains open."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Before AD 300, guest star reports placed lights in the emperor’s part of the sky more often than comet reports did. From AD 900 onward, the gap nearly vanished.

## Introduction

A note in the *Hou Han shu* describes a light outside a gate of the Supreme Palace in AD 64. Stars marked the palace walls. The light remained visible for 75 days.

In 2010, Mihael G. Nickiforov described clusters in early reports and questioned how well they traced stellar explosions. We adapted the author’s list of Chinese, Korean and Japanese accounts. Here “guest stars” include fuzzy lights classed as possible stellar explosions.

## Methods

We excluded five known supernovae (exploding stars). Comets from the same histories and periods served as our main control. An AI selected accounts mentioning a tail, length or motion and marked each comet’s first position. No specialist checked these readings.

Our court covered about 15% of the visible sky. It included the Purple Palace, Supreme Palace, Celestial Market, Dipper, Xuanyuan and nearby star patterns.

Each description gave a patch of sky. When a name meant either a star pattern or a wider strip, we gave the pattern more weight. We counted reports with over half the weighted patch inside the court. We averaged the shares by group. We shuffled the labels on early reports to test the gap between averages.

## Results

Before AD 300, 14 of 26 guest star reports and 4 of 42 comet first sightings met the rule. Average overlap was 57% for guest stars and 18% for comets. Shuffling rarely produced so wide a gap. From AD 900 the averages were 26% and 28%.

Our planned test for explosions among 96 uncertain reports failed. Positions relative to the Milky Way suggested about 10% were explosions. Distances from the Sun in the sky suggested 96%. We discarded the combined estimate of 43%. The test suggested some explosions even in simulations with only comets.

## Discussion

We chose the test and court boundaries after seeing the data. The gap in counts for the broad court stood out even after allowing for roughly 60 comparisons. With just the three walled enclosures, the adjusted result was inconclusive.

The early sample is small. We used a later star map and checked only some positions against original accounts. One AD 85 sighting may appear in both groups. The catalogue authors may have reasons for their choices that we cannot see. We have not contacted them.

Observers may have watched the court more closely. Scribes may have favoured those accounts or placed lights nearer the court. We cannot tell which. Someone else could independently mark comets and court stars in Ho Peng Yoke’s 1962 catalogue of 581 records.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/guest-stars/>.
