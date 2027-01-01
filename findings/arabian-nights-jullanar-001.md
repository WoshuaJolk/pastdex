---
id: "arabian-nights-jullanar-001"
name: "Jullanar of the Sea (Arabian Nights)"
batch_count: null
short_description: "Of the tales tested, Jullanar shared the highest percentage of distinctive phrases with Mahdi’s Arabian Nights"
claim: "Of the Egyptian tales tested, Jullanar of the Sea had the highest share of distinctive four-word phrases found in Mahdi’s edition (11.4% in Hindawi and 10.7% in Alwaraq). The counts include Mahdi’s continuation and cannot identify the source of the Egyptian wording."
claim_type: "confirmation"
kind: "document-match"
topic: "ideas"
subjects:
- "Egyptian Islamic"
- "Arabic (language)"
- "Stories (literature genre)"
- "Manuscripts (documents)"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The counts come from published Arabic texts in OpenITI. The comparison used a machine transcription of Muhsin Mahdi’s edition of the Arabian Nights."
human_remains: false
exposes_living_people: false
tested_on: "No tales or phrases were held out for the phrase comparison. We used Hindawi to identify the tales in Alwaraq."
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
- "OpenITI v2025.1.9, DOI 10.5281/zenodo.17767721"
- "1300Anonymous.AlfLaylaWaLayla.Hindawi0061961973Vols-ara1"
- "1300Anonymous.AlfLaylaWaLayla.Alwaraq0000026-ara1"
- "0700Anonymous.AlfLaylaWaLayla.EScr230320080639-ara1"
- "Galland manuscript, Bibliothèque Nationale, arabe 3609–11"
summary_rows:
- label: "Jullanar begins"
  value: "Around night 230 in the Galland manuscript and on night 738 in the Egyptian version"
- label: "Jullanar’s phrase matches"
  value: "11.4% in Hindawi and 10.7% in Alwaraq"
- label: "Unexpected match"
  value: "Nima and Num scored 7.9% in Hindawi and 7.4% in Alwaraq. It appears in Mahdi’s continuation."
- label: "Failed test"
  value: "The common-word test scored 0.78, below the target of 0.80. We tried phrase matching afterwards."
- label: "Main weakness"
  value: "Both comparisons used the same machine transcription. Only about 90% of its words were legible."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/arabian-nights-jullanar-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Share of distinctive phrases found in Mahdi’s text (%)"
    unit: "%"
    mark: [1]
    rows:
      - "Jullanar of the Sea"
      - "Nima and Num (continuation)"
      - "All other controls, at most"
    series:
      - label: "Hindawi edition"
        values: [11.4, 7.9, 0.6]
      - label: "Alwaraq edition"
        values: [10.7, 7.4, 0.5]
  table:
    columns:
    - "Tale or group"
    - "Hindawi"
    - "Alwaraq"
    rows:
    - - "Jullanar of the Sea"
      - "11.4%"
      - "10.7%"
    - - "Nine tales in the Galland manuscript, including Jullanar"
      - "2.3% to 11.4%"
      - "2.2% to 10.7%"
    - - "Nima and Num (continuation)"
      - "7.9%"
      - "7.4%"
    - - "All other controls"
      - "0.6% or less"
      - "0.5% or less"
    mark:
    - 1
    caption: "Each percentage gives the share of a tale’s distinctive four-word phrases found in Mahdi’s main text, including the continuation. A phrase counts as distinctive if it occurs in only one tale in that Egyptian text. The ranges cover the nine known tales."
reproduce:
  command: null
  files:
    - path: findings/code/arabian-nights-jullanar-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "OpenITI v2025.1.9 (DOI 10.5281/zenodo.17767721). We compared the Hindawi and Alwaraq Egyptian texts of the Arabian Nights with a machine transcription of part 1 of Muhsin Mahdi’s 1984 Arabic edition."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "OpenITI v2025.1.9 (DOI 10.5281/zenodo.17767721). We compared the Hindawi and Alwaraq Egyptian texts of the Arabian Nights with a machine transcription of part 1 of Muhsin Mahdi’s 1984 Arabic edition."
  release: ""
  license: "OpenITI v2025.1.9, CC BY-NC-SA 4.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "U. Marzolph, “Arabian Nights,” Encyclopaedia of Islam, third edition. We checked this survey for work on night lengths and for where the Galland manuscript ends."
  - "W. F. Kirby’s table in Richard Burton’s The Book of the Thousand Nights and a Night, volume 10 (Project Gutenberg 3444). We checked which of Galland’s French tales appeared in Arabic print."
  result: "Jullanar’s presence in both versions was already known. Kirby compared the contents of editions. Marzolph described the break at night 282. The two reported searches concerned night lengths. The record does not say which languages were searched. We could not access Macdonald’s study and did not read Zotenberg or Mahdi’s notes. No search for earlier phrase rankings is recorded, so we cannot claim priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

*Jullanar of the Sea* begins around night 230 in the Galland manuscript of the *Arabian Nights* and on night 738 in the Egyptian version. Among the tales we tested, *Jullanar* shared the highest percentage of distinctive phrases with Muhsin Mahdi’s edition.

## Introduction

Readers already knew that both versions contained *Jullanar*. How much wording did they share?

The Galland manuscript dates to the 15th century CE. Heinz Grotzfeld drew on a coin mentioned in the text to help date it (JAIS 1, 1996–97). As U. Marzolph explains, the manuscript breaks off on night 282 during *Qamar al-Zaman*. Mahdi continued that story from another manuscript.

## Methods

We counted some groups of stories as one tale. Nine tales were known from the Galland manuscript. Our main control was the group of Egyptian tales missing from that manuscript. We expected few matches there.

We first tried to distinguish the groups by how often they used common words. That test failed. Only then did we try matching phrases. We set no minimum match rate in advance. We held out no tales or phrases.

We took four words at a time from Hindawi’s Arabic prose. Each time we moved forward one word. We allowed for spelling differences. We dropped phrases that appeared in more than one tale and counted each remaining phrase once. We then checked which phrases appeared anywhere in Mahdi’s main text, including the continuation. We repeated the count with Alwaraq.

## Results

The common-word test scored 0.78, below our target of 0.80. It made *Ghanim* look oldest and *Jullanar* look new.

In Hindawi, phrase matches among the nine tales ranged from 2.3% for *The Merchant and the Demon* to 11.4% for *Jullanar*. In Alwaraq, *Jullanar* again led at 10.7%.

One control, *Nima and Num*, scored 7.9% in Hindawi and 7.4% in Alwaraq. We found it in Mahdi’s continuation. All other controls scored 0.6% or less in Hindawi and 0.5% or less in Alwaraq.

## Discussion

We accidentally counted common words from the lines that close each night. We skipped the planned repeat of that test.

We did not measure how often shuffled phrases would match. Alwaraq provided only a partial check. We used Hindawi to assign Alwaraq passages to tales. Both counts relied on the same machine transcription of Mahdi’s edition. Only about 90% of its words were legible, so we probably missed matches. An AI read the digital texts for this analysis. No specialist checked its work.

A copy closely related to the Galland manuscript is one candidate source for the Egyptian *Jullanar*. Scribes may simply have changed this tale less. A stronger test would look for distinctive copying errors shared by the Egyptian manuscripts of *Jullanar* and the Galland manuscript.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/arabian-nights/>.
