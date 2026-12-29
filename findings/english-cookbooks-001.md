---
id: "english-cookbooks-001"
name: "English cookbooks, 1390–1923 CE"
batch_count: null
short_description: "Mace and nutmeg gained ground in English meat and fish recipes before warm spice mentions fell sharply"
claim: "English cookbooks show a candidate shift in seasoning between 1550–1640 and 1640–1700 CE. Across books, the mean share of meat and fish recipes naming mace or nutmeg rose from 37% to 49%, while the share mentioning any warm spice went from 61% to 60%."
claim_type: "confirmation"
kind: "technique"
topic: "craft"
subjects:
- "English (culture or style)"
- "English (language)"
- "Cookbooks"
- "Recipes"
- "Spices"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The counts come from published cookbook transcriptions and machine readings of scans. The claim concerns the wording of recipes across books."
human_remains: false
exposes_living_people: false
tested_on: "No books or recipes were held out. An AI read 60 English recipes from the collection. The automated method agreed with those readings on warm spice mentions in 60 of 60 cases and on whether the dish contained meat or fish in 55 of 60."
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
- "Project Gutenberg 8102"
- "Internet Archive twofifteenthcent00austuoft"
- "Text Creation Partnership A88977"
- "Project Gutenberg 22790"
- "Text Creation Partnership N04107"
- "Internet Archive bim_eighteenth-century_the-compleat-housewife-_smith-e_1742"
summary_rows:
- label: "Any warm spice"
  value: "61% in 1550–1640 and 60% in 1640–1700, averaged across books"
- label: "Later decline"
  value: "56% in 1700–1800 and 25% in 1840–1900"
- label: "Dating sample"
  value: "12,152 meat and fish recipes in 67 English cookbooks, 1390–1923 CE"
- label: "Control"
  value: "With no change built in, the test gave 8 false alarms in 150 trials. That exceeded the 5% limit."
- label: "Edition check"
  value: "One of six pairs failed. The scan gave a share 7 percentage points below the transcription. The limit was 5 points."
- label: "Main weakness"
  value: "Only four books cover 1800–1840. Leaving out eight unusual books moved the estimated break from 1822 to 1752."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/english-cookbooks-001/chart-data.csv", "x": "start", "y": ["warm", "ginger_group", "mace_group", "pepper"]}
    mode: "scatter"
    x_label: "Start of period (year CE)"
    y_label: "Mean share of meat and fish recipes (%)"
    series:
      - label: "Any warm spice"
        style: points
        points:
          [[1390, 71], [1550, 61], [1640, 60], [1700, 56], [1800, 41], [1840, 25]]
      - label: "Ginger, cinnamon or saffron"
        style: points
        points:
          [[1390, 64], [1550, 36], [1640, 21], [1700, 5], [1800, 2], [1840, 2]]
      - label: "Mace or nutmeg"
        style: points
        points:
          [[1390, 12], [1550, 37], [1640, 49], [1700, 48], [1800, 28], [1840, 16]]
      - label: "Pepper (counted separately)"
        style: points
        points:
          [[1390, 30], [1550, 42], [1640, 35], [1700, 49], [1800, 41], [1840, 45]]
reproduce:
  command: null
  files:
    - path: findings/code/english-cookbooks-001/chart-data.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "English cookbook texts accessed on 2026-12-23 came from the Text Creation Partnership (EEBO, ECCO and Evans), Project Gutenberg, Internet Archive, Thomas Gloning’s Monumenta Culinaria at the University of Giessen and Medieval Cookery. Examples include The Forme of Cury and Austin’s Two Fifteenth-Century Cookery-Books. We compared Robert May’s The Accomplisht Cook (1660 and 1685) and two 1742 editions of E. Smith’s The Compleat Housewife."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "English cookbook texts accessed on 2026-12-23 came from the Text Creation Partnership (EEBO, ECCO and Evans), Project Gutenberg, Internet Archive, Thomas Gloning’s Monumenta Culinaria at the University of Giessen and Medieval Cookery. Examples include The Forme of Cury and Austin’s Two Fifteenth-Century Cookery-Books. We compared Robert May’s The Accomplisht Cook (1660 and 1685) and two 1742 editions of E. Smith’s The Compleat Housewife."
  release: ""
  license: "The Text Creation Partnership lists CC0 for the sampled transcription, A88798. The source notes describe the Project Gutenberg texts as public domain in the US. Internet Archive scans (licence not recorded in our notes). Monumenta Culinaria is freely available for research (licence not recorded in our notes). Medieval Cookery transcriptions (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Search results for Laudan on the history of diet and cooking."
  - "Search results for Flandrin. The search record gives no title."
  result: "The search found leads for Laudan and Flandrin but no open series of counts spanning 1300–1900. Access to CoReMA and the University of Michigan text collections was blocked. The search did not establish who first described the change in individual spices."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In the English meat and fish recipes we studied, mace and nutmeg gained ground as ginger, cinnamon and saffron faded. The share calling for any warm spice fell most sharply in the 1800s.

## Introduction

Around 1390, *The Forme of Cury* called for ginger in a sauce for roast pike. In 1660, Robert May seasoned the oysters in his pike stuffing with nutmeg and pepper.

Laudan described a move toward fewer spices in the 1500s and 1600s. Rough counts by Medieval Cookery showed no clear decline in English books from 1425 to 1591.

## Methods

We tracked ginger, cinnamon and saffron together, and mace and nutmeg together. Both groups counted as warm spices, along with cloves, allspice, a few others and the word “spice”. Each recipe counted only once overall. We tracked pepper separately.

We found likely copies by matching runs of words despite spelling changes. We kept the earliest match. The chart gives equal weight to books with at least eight meat and fish recipes. Each point marks a period average at its start. For dating, we required 15 or more. That left 12,152 recipes in 67 books.

An AI checked 60 recipes. No specialist reviewed those readings.

Our main control simulated steady spice use. We also simulated a fall from 70% to 50% in 1650.

## Results

From 1550–1640 to 1640–1700, the average share naming ginger, cinnamon or saffron fell from 36% to 21%. Mace or nutmeg rose from 37% to 49%. The share naming any warm spice went from 61% to 60%. It averaged 56% in 1700–1800 and 25% in 1840–1900.

The dating test gave 8 false alarms in 150 trials, just over the planned 5% limit. It dated the simulated drop within 30 years in 87% of trials. In the books, 1822 best separated higher from lower shares. Resampling the books gave a range of 1731–1833. We matched 94% to 100% of recipes in known reprints. Keeping copies still gave 1822.

## Discussion

The spice mix appears to have changed before the wider decline. Cookbooks record advice to better-off households. Actual meals and quantities remain unknown.

One of six comparisons failed the five-point test. The share for E. Smith’s cookbook was seven percentage points lower in the London scan than in the Williamsburg transcription. Scans may miss spice words. Editors may also have reasons for differences we cannot see. We have not contacted the authors or editors.

After seeing the results, we compared dish types and countries. Excluding eight unusual books in another follow-up moved the estimate to 1752, with a range of 1668–1775. Only four books cover 1800–1840. The clearest test would repeat the count with more reliable texts from those years.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/old-recipes/>.
