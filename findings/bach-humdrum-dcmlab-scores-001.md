---
id: "bach-humdrum-dcmlab-scores-001"
name: "J. S. Bach, The Well-Tempered Clavier, Four-Part Chorales, Inventions, The Art of the Fugue, Musical Offering, English and French Suites, and Solo Pieces"
batch_count: null
short_description: "Counts linked to Bach’s name appeared in about 11% of the Bach movements tested and 12.5% of the others"
claim: "In 677 movements by J. S. Bach, six planned counts yielded 94 matches for 14, 41 or 158 against an inflated estimate of about 149. The test found no evidence of routine signatures, with 99.6% of 5,000 random triples scoring at least as well."
claim_type: "null-result"
kind: "null-result"
topic: "craft"
subjects:
- "Baroque"
- "German (culture, style, period)"
- "Musical notation"
- "Scores (documents for music)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The counts come from published Humdrum scores and DCMLab tables. The study concerns patterns across digital editions."
human_remains: false
exposes_living_people: false
tested_on: "No movements were held out. The later test used the same music with a new set of random numbers."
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
- "10.5281/zenodo.14996489"
- "10.5281/zenodo.14996765"
- "10.5281/zenodo.7504011"
- "10.5281/zenodo.14984598"
- "10.5281/zenodo.15027239"
- "10.5281/zenodo.14996326"
- "10.5281/zenodo.14984864"
- "10.5281/zenodo.14996996"
- "10.5281/zenodo.14996292"
- "10.5281/zenodo.14997003"
- "10.5281/zenodo.14990099"
- "10.5281/zenodo.14992884"
- "10.5281/zenodo.14997111"
- "10.5281/zenodo.14997133"
summary_rows:
- label: "Music searched"
  value: "677 movements by Bach and 562 by other composers"
- label: "Numbers sought"
  value: "14 for BACH, 41 for J. S. BACH and 158 for Johann Sebastian Bach"
- label: "Six planned counts"
  value: "94 matches in Bach against about 149 expected"
- label: "Main weakness"
  value: "Chorales often end at bar 12 or 16. Using those peaks to predict bar 14 inflated the expected count."
- label: "What could be missed"
  value: "With about 18 added matches, the later test missed the pattern in all 40 trials. With about 45, it detected the pattern in all 40."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/bach-humdrum-dcmlab-scores-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Matches"
    mark: [1]
    rows:
      - "Six planned counts"
      - "Three note counts, chosen later"
    series:
      - label: "Found"
        values: [94, 58]
      - label: "Expected from nearby counts"
        values: [149, 53.7]
  table:
    columns:
    - "Bach test"
    - "Matches"
    - "Expected from nearby counts"
    - "Random sets equal or better"
    rows:
    - - "Six planned counts"
      - "94"
      - "About 149"
      - "99.6%"
    - - "Three note counts, chosen later"
      - "58"
      - "53.7"
      - "44%"
    mark:
    - 1
    caption: "One movement can have several matches. The last column shows how often random sets scored as well as or better than Bach’s numbers. With the three later counts, other composers had 26 matches against 25.7 expected in 562 movements."
reproduce:
  command: null
  files:
    - path: findings/code/bach-humdrum-dcmlab-scores-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "All scores were accessed on 2026-12-23. The Humdrum scores are J. S. Bach’s The Well-Tempered Clavier, 370 Four-Part Chorales, Inventions, The Art of the Fugue and Musical Offering. They also include Vivaldi’s Op. 6. DCMLab supplied note and measure tables for J. S. Bach’s English and French Suites and Solo Pieces. Other DCMLab collections include Corelli’s Trio Sonatas, Couperin’s L’art de toucher le clavecin and Concerts Royaux, C. P. E. Bach’s Works for Keyboard, Frescobaldi’s Fiori Musicali and Handel’s The Harmonious Blacksmith. We also used J. C. Bach’s Keyboard Sonatas, Schütz’s Kleine Geistliche Konzerte, Pergolesi’s Stabat Mater, Scarlatti’s Keyboard Sonatas, Sweelinck’s Organ Pieces and W. F. Bach’s Piano Sonatas. The Zenodo identifiers follow that order. DCMLab’s The Chorales was used only to compare editions."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "All scores were accessed on 2026-12-23. The Humdrum scores are J. S. Bach’s The Well-Tempered Clavier, 370 Four-Part Chorales, Inventions, The Art of the Fugue and Musical Offering. They also include Vivaldi’s Op. 6. DCMLab supplied note and measure tables for J. S. Bach’s English and French Suites and Solo Pieces. Other DCMLab collections include Corelli’s Trio Sonatas, Couperin’s L’art de toucher le clavecin and Concerts Royaux, C. P. E. Bach’s Works for Keyboard, Frescobaldi’s Fiori Musicali and Handel’s The Harmonious Blacksmith. We also used J. C. Bach’s Keyboard Sonatas, Schütz’s Kleine Geistliche Konzerte, Pergolesi’s Stabat Mater, Scarlatti’s Keyboard Sonatas, Sweelinck’s Organ Pieces and W. F. Bach’s Piano Sonatas. The Zenodo identifiers follow that order. DCMLab’s The Chorales was used only to compare editions."
  release: ""
  license: "DCMLab note and measure tables carry CC BY-NC-SA 4.0, except for The Chorales, which displays a CC0 badge. Craig Stuart Sapp’s Humdrum edition of 370 Four-Part Chorales carries CC BY-NC-SA 4.0. For the Humdrum Well-Tempered Clavier, licence not recorded in our notes. The files name David Huron in the copyright notice and reserve rights to derivative electronic formats. For the Humdrum Inventions, The Art of the Fugue, Musical Offering and Vivaldi’s Op. 6, licence not recorded in our notes. Only aggregate counts are presented."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Tatlow’s 2016 Cambridge blog post on Bach and the number alphabet."
  - "Melamed, “Parallel Proportions in J. S. Bach’s Music” (Eighteenth-Century Music, 2021). The search covered the abstract and part of the article."
  - "A Bach Cantatas discussion quoting Kasbergen and van Houten on the first fugue in The Well-Tempered Clavier."
  result: "Tatlow found little historical support for Smend’s proposal. Melamed made the closest statistical comparison. Almost any set of random numbers with an even total could be grouped to fit the proportions Tatlow studied in bar counts. The forum quoted a count of 14 notes in the opening tune. The brief search found no earlier comparison of all three name totals across Bach and other composers. It may have missed one. The notes do not specify the search languages."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Note and bar counts gave no sign that Bach regularly hid his name. They could miss rare signatures.

## Introduction

In 1947 Smend proposed that Bach signed his music with numbers. Give A the value 1, B the value 2 and so on, with I and J sharing 9. BACH adds up to 14, J. S. BACH to 41 and Johann Sebastian Bach to 158. Tatlow found little historical support for this idea.

A forum quotes Kasbergen and van Houten counting 14 notes in the opening tune of the first fugue in *The Well-Tempered Clavier*. In the Humdrum edition, 15 notes sound before a second part enters. The authors may have reasons we cannot see for stopping earlier. We have not contacted them.

## Methods

We planned six counts per movement, or section of music. Vertical lines divide music into bars. We recorded the last bar number and counted notes in the whole movement, the first full bar and each part. We also counted notes before the second part entered and in the top part before its first pause.

Each count of 14, 41 or 158 was a match. We estimated expected matches from nearby counts. Our main control for Bach was 5,000 sets of three random numbers in similar ranges. Sets scored well when matches exceeded expectations. Bach had to outscore every other composer and reach the top 1%. He also had to reach the top 5% without the four-part pieces called chorales.

An AI read the study notes. Software made the counts. No specialist checked either step.

## Results

In 677 Bach movements we found 94 matches against about 149 expected. The test failed. Of the random sets, 99.6% scored at least as well. Without chorales, about 75% still did.

About 11% of Bach’s movements had a match, compared with 12.5% of 562 movements by other composers. Bach’s numbers scored higher in Couperin’s music.

## Discussion

Many chorales ended at bar 12 or 16. Averaging those peaks inflated the estimate for 14. Editions also differed on bar numbers.

We gave nearby counts a 5% chance of becoming matches. All 30 trials missed the top 1%. At 10%, all reached it.

We then retested the same music using only the opening solo, the top part before its first pause and each part’s total. We found 58 matches against 53.7 expected. In a fresh draw, 44% of random sets scored at least as well.

We omitted cantatas, the Passions and most organ works. Use Bach’s manuscript to agree where the fugue’s opening tune ends. Ask someone unaware of the target to count the notes.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/bach-numbers/>.
