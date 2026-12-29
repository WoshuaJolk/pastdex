---
id: "kinder-und-hausmaerchen-001"
name: "Kinder- und Hausmärchen"
batch_count: null
short_description: "Heavy revisions were rarer after tale 57 in the Grimms’ first volume, 1819 to 1837"
claim: "The 1819 and 1837 versions of volume 1 show a candidate break in revision rates after tale 57. Among matched tales outside German Wikipedia’s Small Edition list, 27 of 28 through tale 57 and 3 of 23 later tales exceeded 15 word changes per 100 words of the 1819 text."
claim_type: "new discovery"
kind: "technique"
topic: "language"
subjects:
- "German (culture, style, period)"
- "German (language)"
- "Fairy tales"
- "Books"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The comparison concerns the wording of published editions. It uses German Wikisource transcriptions of the tales."
human_remains: false
exposes_living_people: false
tested_on: "No tales or words were held out for testing. We counted edits and propose no new reading."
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
identifiers:
- "Kinder- und Hausmärchen, 1819 and 1837, volume 1, KHM 1 to 86"
- "KHM 57 (Der goldene Vogel)"
- "KHM 58 (Der Hund und der Sperling)"
summary_rows:
- label: "Heavy revision"
  value: "More than 15 words added or cut per 100 words of the 1819 text"
- label: "Tales 1 to 57"
  value: "27 of 28 outside the Small Edition list were heavily revised"
- label: "Tales 58 to 86"
  value: "3 of 23 outside the Small Edition list were heavily revised"
- label: "Tales on the list"
  value: "The median was 8.3 changes per 100 words through tale 57 and 5.0 for the six later tales."
- label: "Chance comparison"
  value: "None of 400 shuffles of all matched tales in volume 1 gave as sharp a divide. This covers only the 1819 to 1837 comparison."
- label: "Main weakness"
  value: "We found this divide in one of 12 searches after seeing the overall trend. Its exact position is uncertain."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/kinder-und-hausmaerchen-001/chart-data.csv", "x": "tale", "y": ["outside", "inside"]}
    mode: "scatter"
    x_label: "Tale number in 1837"
    y_label: "Words added or cut per 100 words in 1819"
    series:
      - label: "Outside the Small Edition list"
        style: points
        points:
          [[2, 129.8], [8, 65.7], [12, 123.1], [16, 85.8], [17, 133.6], [18, 246.5], [20, 89.7], [22, 175.3],
           [23, 2.1], [28, 76.3], [29, 82], [30, 36.4], [31, 26.6], [32, 20.7], [33, 43.1], [35, 23.6],
           [36, 82.6], [38, 39.6], [39, 58.2], [40, 50.7], [41, 39.1], [42, 87.7], [44, 49.7], [48, 48.7],
           [49, 69.8], [54, 123], [56, 51], [57, 113.1], [60, 4.9], [61, 4.1], [62, 7.1], [63, 5.2],
           [64, 7.3], [66, 0.5], [67, 4.2], [68, 1.3], [70, 5.9], [71, 5], [72, 5], [73, 6.7],
           [74, 2.1], [75, 94.1], [76, 2.7], [77, 9.1], [78, 17.6], [79, 2.3], [81, 2.3], [82, 1],
           [84, 6.4], [85, 1.6], [86, 17]]
      - label: "On the Small Edition list"
        style: points
        points:
          [[1, 59.1], [3, 7.5], [4, 5.4], [5, 34.9], [6, 3.9], [7, 8.2], [9, 9.5], [10, 12.4],
           [11, 3.4], [13, 7.6], [14, 6.3], [15, 8.3], [19, 3.8], [21, 11.7], [24, 8.3], [25, 9.6],
           [26, 8.5], [27, 7.7], [34, 2.5], [37, 8.8], [45, 10.2], [46, 9.6], [47, 3.8], [50, 12.1],
           [51, 2.5], [52, 3.6], [53, 22.3], [55, 8.6], [58, 5.1], [59, 6], [65, 5], [69, 1.6],
           [80, 9.5], [83, 4.6]]
reproduce:
  command: null
  files:
    - path: findings/code/kinder-und-hausmaerchen-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Jacob and Wilhelm Grimm, Kinder- und Hausmärchen, seven full editions from 1812 to 1857. German Wikisource contributors, collection dated 2026-12-01. German Wikipedia contributors, Grimms Märchen, section on the Kleine Ausgabe, revision 272551847, accessed 2026-12-23. Wikimedia Commons, scans from volume 1 of 1819 and 1837, accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Jacob and Wilhelm Grimm, Kinder- und Hausmärchen, seven full editions from 1812 to 1857. German Wikisource contributors, collection dated 2026-12-01. German Wikipedia contributors, Grimms Märchen, section on the Kleine Ausgabe, revision 272551847, accessed 2026-12-23. Wikimedia Commons, scans from volume 1 of 1819 and 1837, accessed 2026-12-23."
  release: ""
  license: "The Grimm texts and the Wikimedia Commons scans are in the public domain. German Wikisource transcriptions carry CC BY-SA 4.0. The German Wikipedia page lists Creative Commons Attribution-ShareAlike. We have no record of the version for that list."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Johanna Hoppe (2025), Grimms Märchen im Wandel, master’s thesis at Philipps-Universität Marburg on changes across editions."
  - "Christine Pretzl (2025), Zur editorischen Leistung von Jacob und Wilhelm Grimm, journal article on the Grimms’ editorial work."
  result: "The brief search found no mention of a break after tale 57. Hoppe compared word endings and speech tags across editions. Pretzl measured direct speech. We know the 1997 proverb collection by Lothar Bluhm and Heinz Rölleke only through Hoppe. The search languages were not recorded. We could not consult Rölleke’s commentary on the 1837 edition. Others may already have described the drop."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Between 1819 and 1837, the Grimms heavily revised many stories near the front of their first volume. Such rewrites were rare after tale 57, *The Golden Bird*.

## Introduction

In 1819, the gardener sends his eldest son to guard the golden apples. In 1837, the king sends his own son. Did later stories change as much?

The Grimms also published a *Small Edition* of 50 tales for children. We used German Wikipedia’s list to identify those stories.

## Methods

We compared the seven full editions from 1812 to 1857 in consecutive pairs. We counted words added or cut per 100 words of the older text. We ignored common spelling changes. Replacing one word with another counted twice.

Two planned tests excluded short tales and extensive rewrites. Within stories, we compared the front and back halves, skipping the first and last tenth. As a control, we scattered edits evenly. The test falsely flagged a difference in 4.7% of runs.

Our test of book order initially treated repeated stories as independent evidence. We repeated the test, keeping each story’s appearances together when shuffling.

We then searched for abrupt changes using all matched tales. The chart skips tale 43 because the editions put different stories there. For 1819 to 1837, we shuffled the matched tales in the first volume 400 times, seeking the sharpest divide each time.

## Results

We found no clear decline within stories. Later stories generally received fewer edits. After accounting for length, dialect, time in the collection and inclusion on the list, the pattern held in volume 1 but faded in volume 2.

For 1819 to 1837, the sharpest divide in volume 1 came before tale 58. Outside the list, 27 of 28 tales through tale 57 exceeded 15 changes per 100 old words. Only 3 of 23 later tales did. Listed tales generally changed little on both sides. No shuffle matched the divide.

## Discussion

We looked for abrupt changes after seeing the overall decline. We made 12 such searches among about 50 checks. The shuffle result applies to this comparison alone. We repeated the search with new samples of the same stories. The middle 95% of estimates put the start of lighter editing between tales 45 and 61.

An AI read the German transcriptions and paraphrased the example in English. No specialist checked this work. We checked just one pair of pages after the drop against scans. Both matched.

The list combines printings. To check the grouping, repeat the comparison using the 1833 and 1836 *Small Editions*.

Others may have noticed the drop. We could not consult Heinz Rölleke’s commentary on the 1837 edition.

Printed order cannot tell us what Wilhelm Grimm edited first. He may have lacked time or new material, or thought the later tales finished.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/grimm-edits/>.
