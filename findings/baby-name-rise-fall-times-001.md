---
id: "baby-name-rise-fall-times-001"
name: "Yearly baby name counts by sex"
batch_count: null
short_description: "How fast a baby name caught on gave little clue to how fast it would fade"
claim: "The proposed universal link between rise and fall times failed the test in all five usable datasets we set aside. Only in the US, where we developed the test, did the entire 95% interval for the estimated link (0.14 to 0.23) exceed the highest selected control (0.12)."
claim_type: "null-result"
kind: "null-result"
topic: "lives"
subjects:
- "Contemporary (generic time frame)"
- "Birth records"
- "Births"
- "Demography"
- "Datasets"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The analysis uses published yearly counts of first names by sex. It concerns naming patterns and involves no physical object."
human_remains: false
exposes_living_people: false
tested_on: "We set aside six datasets while developing the test on US records. The proposed law passed in 0 of 5 usable datasets (France, Norway, Ontario, Israel’s Jewish sector and Scotland). Quebec had only 29 usable names. The separate slow-fade test passed in 4 of 5, all except Scotland."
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
- "babynames 1.0.1"
- "ukbabynames 0.3.0"
- "onbabynames 0.0.1"
- "prenoms 0.0.1"
- "babynamesIL 0.2.3"
- "Statistics Norway tables 10467 and 05803"
- "INSEE national first-name file (France)"
summary_rows:
- label: "Tests outside the US"
  value: "None of the five usable datasets passed the test for a link. Quebec had too few names to test separately."
- label: "US result"
  value: "The estimated link was 0.18 (95% range 0.14 to 0.23). The highest of the three selected controls was 0.12."
- label: "Same name across places"
  value: "For 464 shared names, the estimated local link was 0.04 (95% range -0.03 to 0.12)."
- label: "Slow fades"
  value: "Typical declines took 1.4 to 2.5 times as long as rises. Only in Scotland was the comparison with random curves inconclusive."
- label: "Main weakness"
  value: "We developed the test in the US. A random curve that fit US rises less well gave a stronger link (0.32) than the real names (0.18)."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/baby-name-rise-fall-times-001/comparison.csv", "rows": "row", "value": ["value", "comparison"], "range": ["low", "high"]}
    x_label: "Link between rise and fall, b (bars: 95% range)"
    rows:
      - "US"
      - "France"
      - "Norway"
      - "Ontario"
      - "Israel (Jewish sector)"
      - "Scotland"
    series:
      - label: "Real names"
        values: [0.18, 0.08, 0.18, 0.16, 0.16, 0.09]
        low: [0.14, 0.02, 0.1, 0.05, -0.04, -0.21]
        high: [0.23, 0.14, 0.27, 0.26, 0.41, 0.47]
      - label: "Highest control"
        values: [0.12, 0.34, 0.33, 0.35, 0.12, 0.36]
  table:
    columns:
    - "Place"
    - "Usable names"
    - "Rise-fall b (95% range)"
    - "Highest control b"
    - "Fall/rise"
    rows:
    - - "US"
      - "2,594"
      - "0.18 (0.14 to 0.23)"
      - "0.12"
      - "2.2"
    - - "France"
      - "987"
      - "0.08 (0.02 to 0.14)"
      - "0.34"
      - "1.8"
    - - "Norway"
      - "262"
      - "0.18 (0.10 to 0.27)"
      - "0.33"
      - "1.4"
    - - "Ontario"
      - "313"
      - "0.16 (0.05 to 0.26)"
      - "0.35"
      - "2.2"
    - - "Israel (Jewish sector)"
      - "199"
      - "0.16 (-0.04 to 0.41)"
      - "0.12"
      - "2.5"
    - - "Scotland"
      - "67"
      - "0.09 (-0.21 to 0.47)"
      - "0.36"
      - "1.9"
    mark:
    - 1
    - 2
    - 3
    - 4
    - 5
    - 6
    caption: "The link b measures how rise and fall times vary together. Only the US, where we developed the test, had a 95% range entirely above all three selected random controls. Fall/rise divides the typical fall time by the typical rise time."
reproduce:
  command: null
  files:
    - path: findings/code/baby-name-rise-fall-times-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Yearly first-name counts by sex, accessed 2026-12-23. US (babynames 1.0.1), Scotland (ukbabynames 0.3.0), Ontario (onbabynames 0.0.1), Quebec (prenoms 0.0.1) and Israel’s Jewish sector (babynamesIL 0.2.3) came from CRAN packages. Statistics Norway supplied names in table 10467 and births in table 05803. For France we used a copy of INSEE’s national first-name file."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Yearly first-name counts by sex, accessed 2026-12-23. US (babynames 1.0.1), Scotland (ukbabynames 0.3.0), Ontario (onbabynames 0.0.1), Quebec (prenoms 0.0.1) and Israel’s Jewish sector (babynamesIL 0.2.3) came from CRAN packages. Statistics Norway supplied names in table 10467 and births in table 05803. For France we used a copy of INSEE’s national first-name file."
  release: ""
  license: "The US, Scottish and Israeli packages use CC0. The Ontario and Quebec packages use MIT. For the French copy of the INSEE file and the Statistics Norway tables, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Berger and Le Mens (2009), study of adoption and abandonment speeds, abstract only (DOI 10.1073/pnas.0812647106)."
  - "Bentley and Ormerod (2009), reply to Berger and Le Mens, title only (DOI 10.1073/pnas.0908721106)."
  - "Kessler and colleagues (2012), study of first names in Norway (DOI 10.1371/journal.pone.0038790)."
  - "Zanette (2012), study of given names in Quebec (arXiv 1208.0576)."
  - "Newberry and Plotkin, study of frequency-dependent selection in culture, abstract only (arXiv 2103.14178)."
  - "Gureckis and Goldstone (2009), study of how parents choose names, parts only (DOI 10.1111/j.1756-8765.2009.01046.x)."
  result: "Berger and Le Mens reported that names that caught on faster also faded faster in France and the US. Zanette described slow declines among Quebec’s 200 most common names. Kessler and colleagues described roughly symmetric curves in Norway. Here we used the same timing rule and random controls in six places. The full Berger and Le Mens paper and the reply were unavailable. The search may have missed later work."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
How fast a baby name caught on told us little about how fast it would fade. In six places, the typical decline took 1.4 to 2.5 times as long as the rise.

## Introduction
Zanette described slow fades in Quebec. Berger and Le Mens linked faster rises to faster falls in France and the US. Could random changes in popularity produce a similar link?

## Methods
We averaged each name’s share of births over five years, separately for girls and boys. We timed the rise from 10% to 50% of peak popularity and the fall from 50% back to 10%. Near the peak both sides can look alike. We required the 10% mark to represent at least 10 babies a year. For unfinished declines we counted the time observed as a minimum.

We fixed the rules after testing US data. Our main control was a curve that drifted smoothly at random. For each place we chose the three versions that best matched rise times and time near the peak.

The number b measures the link between rise and fall times. At 0 there is no link. At 1, fall times change in proportion to rise times. The whole 95% range for b had to exceed all three control estimates.

## Results
Quebec had only 29 usable names, too few for a separate test. Only the US passed the test for a link. In the US, names that rose in half the time typically took about 12% less time to fall. Shuffling fall times within each sex and peak decade erased the link.

We compared 464 names shared across places. Where a name rose faster, it did not clearly fall faster. The estimated link was 0.04 (95% range -0.03 to 0.12). This test detected a simulated link of 0.5. A small effect remains possible.

The fall-to-rise ratio clearly exceeded all three controls in five of six places. Scotland’s 67 names left that comparison uncertain.

## Discussion
A control that fit US rises less well gave a stronger link (0.32 versus 0.18). Uncertain rise times for rare names may hide a link. The US and Ontario share many names, limiting their independence.

We added the slow-fade test after seeing the US results and before testing elsewhere. Norway’s list omits names that few people bear today. This may favour slow fades. Kessler and colleagues described roughly symmetric curves in Norway. We found a ratio of 1.4 for the part we timed. The authors may have reasons for their approach that we cannot assess. We have not contacted the authors.

A fresh test would predict Denmark’s fall-to-rise ratio before measuring it.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/baby-names/>.
