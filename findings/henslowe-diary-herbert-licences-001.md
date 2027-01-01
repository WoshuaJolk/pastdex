---
id: "henslowe-diary-herbert-licences-001"
name: "Henslowe’s Diary and Sir Henry Herbert’s licence book"
batch_count: null
short_description: "Our method for counting lost London plays failed 8 of 12 tests on lists of known size."
claim: "We tested whether the fraction of plays traced elsewhere could predict the size of another list. Across Henslowe’s two lists and Herbert’s licences, 8 of 12 predictions missed by more than the preset factor of 1.5."
claim_type: "null-result"
kind: "null-result"
topic: "ideas"
subjects:
- "Elizabethan"
- "Jacobean (culture or period)"
- "Early Modern English (language)"
- "Plays (literary genre)"
- "Diaries"
categories:
- "documents"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We compared lists of plays in Greg’s edition of Henslowe’s diary and in Adams’s collection of extracts from Herbert’s licence book. The claim concerns counts in published texts."
human_remains: false
exposes_living_people: false
tested_on: "No plays were held out for an independent test. We hid each of the three list sizes in turn, keeping the counts of plays traced elsewhere. Four of 12 predictions passed."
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
- "Henslowe’s Diary, part II, Greg no. 137"
- "Henslowe’s Diary, part II, Greg no. 147"
- "Henslowe’s Diary, part II, Greg no. 188"
- "Henslowe’s Diary, part II, Greg no. 260"
summary_rows:
- label: "Question"
  value: "How many plays written for London’s professional companies from 1567 to 1642 left no known title?"
- label: "Firm matches elsewhere"
  value: "17 of 108 purchases and 16 of 38 licences"
- label: "Control"
  value: "8 of 12 predictions missed by a factor greater than 1.5."
- label: "Random halves"
  value: "With firm matches, the typical error was a factor of 1.2."
- label: "Main weakness"
  value: "The lists cover different years and companies. Some companies left far fewer traces in other records."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/henslowe-diary-herbert-licences-001/comparison.csv", "rows": "row", "value": ["value", "comparison", "comparison_2"]}
    x_label: "Plays on the list"
    rows:
      - "Licences, from purchases"
      - "Licences, from performances"
      - "Performances, from purchases"
      - "Performances, from licences"
      - "Purchases, from performances"
      - "Purchases, from licences"
    series:
      - label: "Predicted, firm matches"
        values: [102, 71, 89, 33, 75, 40]
      - label: "Actual size"
        values: [38, 38, 62, 62, 108, 108]
      - label: "Predicted, with possible matches"
        values: [84, 38, 136, 62, 49, 49]
  table:
    columns:
    - "Share taken from"
    - "List predicted"
    - "Actual size"
    - "Firm matches only"
    - "Including possible matches"
    rows:
    - - "Purchases"
      - "Licences"
      - "38"
      - "102 (fail)"
      - "84 (fail)"
    - - "Performances"
      - "Licences"
      - "38"
      - "71 (fail)"
      - "38 (pass)"
    - - "Purchases"
      - "Performances"
      - "62"
      - "89 (pass)"
      - "136 (fail)"
    - - "Licences"
      - "Performances"
      - "62"
      - "33 (fail)"
      - "62 (pass)"
    - - "Performances"
      - "Purchases"
      - "108"
      - "75 (pass)"
      - "49 (fail)"
    - - "Licences"
      - "Purchases"
      - "108"
      - "40 (fail)"
      - "49 (fail)"
    mark:
    - 1
    - 2
    caption: "The last two columns give rounded predictions. A prediction failed if the larger count exceeded 1.5 times the smaller before rounding. With firm matches, the largest error was a factor of 2.7. For random halves, 95% of errors were within a factor of about 1.6."
reproduce:
  command: null
  files:
    - path: findings/code/henslowe-diary-herbert-licences-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Sources accessed 2026-12-23. W. W. Greg, ed., Henslowe’s Diary, part II (1908), catalogue of plays. Joseph Quincy Adams, ed., The Dramatic Records of Sir Henry Herbert (1917), pp. 24–31 and p. 112, note 5. David McInnis, “Lost Plays and Source Study” (2018), author’s copy, University of Melbourne. Additional sources include E. K. Chambers, The Elizabethan Stage, vol. IV (1923), appendix M, W. W. Greg, A List of English Plays (1900), and F. G. Fleay, A Biographical Chronicle of the English Drama (1891)."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Sources accessed 2026-12-23. W. W. Greg, ed., Henslowe’s Diary, part II (1908), catalogue of plays. Joseph Quincy Adams, ed., The Dramatic Records of Sir Henry Herbert (1917), pp. 24–31 and p. 112, note 5. David McInnis, “Lost Plays and Source Study” (2018), author’s copy, University of Melbourne. Additional sources include E. K. Chambers, The Elizabethan Stage, vol. IV (1923), appendix M, W. W. Greg, A List of English Plays (1900), and F. G. Fleay, A Biographical Chronicle of the English Drama (1891)."
  release: ""
  license: "Greg’s diary edition and play list, Adams’s edition and Fleay’s chronicle are in the public domain. For Chambers’s The Elizabethan Stage, licence not recorded in our notes. McInnis’s “Lost Plays and Source Study” is in copyright and may not be republished. For that chapter, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "David McInnis, “Lost Plays and Source Study”, on surviving texts, lost plays and estimates based on one playhouse."
  - "Search summaries about the 2014 work of David McInnis and Matthew Steggle on lost plays."
  - "Greg’s catalogue in Henslowe’s Diary and Adams’s edition of Herbert’s records, for earlier identifications of plays."
  - "A search summary mentioning Forman’s casebook, for evidence of Cox of Collumpton."
  result: "McInnis already described the uncertainty of using one playhouse to estimate output elsewhere. McInnis cited joint work with Steggle for the counts of known plays. We saw an estimate attributed to them only in search summaries. We could not verify that estimate in the book. The summaries may leave out the authors’ reasons for their estimate. We have not contacted the authors. Only English sources are documented. We did not consult Martin Wiggins’s catalogue. The Lost Plays Database barred our automated access, so we did not search it."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

How many plays from London’s professional stage between 1567 and 1642 left no known title? Our method failed 8 of 12 tests on lists of known size, leaving the total uncertain.

## Introduction

On 18 August 1598, Philip Henslowe recorded a £6 payment for *Hot Anger Soon Cold*. We found no independent mention of it. Without his diary, even the title might have vanished.

David McInnis reports that 543 plays survive and about 744 more left traces. McInnis explains why estimates based on one playhouse are uncertain.

## Methods

Henslowe’s diary lists 62 new plays staged from 1592 to 1597. His companies bought 108 finished plays, mostly from 1597 to 1603. The censor Henry Herbert kept a licence book. Surviving extracts list 38 new plays from July 1623 to February 1625.

We looked for texts or mentions outside each archive. We first counted firm matches, then added possible ones. AI read the published editions and classified the matches. No specialist checked them.

For our main control, we hid each list’s size in turn. We divided its number of traced plays by the fraction traced in another list. We decided beforehand that every prediction had to pass. If either count exceeded 1.5 times the other, the prediction failed. We repeated the test on random halves of the pooled lists.

## Results

At first, 10 of 12 predictions failed. We then counted *Funeral of Richard* and *Cox of Collumpton* as traceable. We saw the reference to *Cox* in Forman’s casebook only in a search summary. Eight of 12 predictions still failed.

We counted firm matches for 17 of 108 purchases (16%) and 16 of 38 licences (42%). Dividing 16 by the purchase share gave 102 plays. Using performances and allowing possible matches gave 38 after rounding. With firm matches, the typical error for random halves was a factor of 1.2.

## Discussion

After seeing the results, we compared companies. We traced 8 of 9 Cockpit plays elsewhere but only 2 of 13 from the Palsgrave’s Men. The Palsgrave’s Men had once been the Admiral’s Men. Using their earlier purchases and firm matches, we predicted 13 licences after rounding. The list held 13.

Small samples, different periods and overlooked matches could also explain the gap.

After the test failed, we compared two copyists’ extracts. Their overlap suggested about 31 new plays a year. At 25 to 35 a year for 76 years, subtracting roughly 1,287 known plays leaves about 600 to 1,400 without known titles. That guess stretches 20 months of evidence across decades, with little evidence before 1590.

With permission, we could list each play’s independent sources using Wiggins’s catalogue or the Lost Plays Database. Then we could repeat the test by company and decade.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/lost-plays/>.
