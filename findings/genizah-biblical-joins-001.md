---
id: genizah-biblical-joins-001
name: "Cairo Genizah fragments T-S NS 294.122 and T-S NS 294.125"
batch_count: 9
short_description: "A Yom Kippur heading appears to span a tear in one of nine proposed manuscript matches"
claim: "Six pairs may each come from a single torn leaf, including two Cambridge pieces that appear to share a Yom Kippur heading, and three other pairs may preserve consecutive leaves of books now divided between libraries."
claim_type: proposed manuscript joins and leaf sequences
kind: fragment-join
topic: ideas
subjects: ["Hebrew alphabet", "Manuscripts (documents)", "Judaism"]
categories: [fragment-matching, text-analysis, manuscript-imaging]
status: candidate
vouched_by: null
location: none
region: null
location_reason: "The objects have public library shelfmarks. The claim concerns the order of their text."
provenance: documented
provenance_note: "Cambridge University Library received the Taylor-Schechter Cairo Genizah collection in 1898. The Jewish Theological Seminary acquired the Elkan Nathan Adler collection in 1923. Strasbourg's Bibliothèque nationale et universitaire holds Ms. 4068, which falls within the numbered series covered by its 1923 catalogue. The precise acquisition date and Cairo origin of the Strasbourg piece remain uncertain."
human_remains: false
exposes_living_people: false
tested_on: "Exploratory matching. No decipherment or independent test set. The heading fell outside the matched biblical passage. One alternative passed in 150 further comparisons using the same split test."
discoverer: "@benvchurch"
discovered_date: "2026-12-30"
viewer: table
images: {}
coords: {lat_deg: null, lon_deg: null, uncertainty_m: null}
observed_dates: []
identifiers:
  - "T-S NS 294.122"
  - "T-S NS 294.125"
  - "T-S AS 44.65"
  - "ENA 3631.2"
  - "T-S NS 294.94"
  - "T-S AS 196.325"
  - "T-S AS 190.382"
  - "T-S AS 193.219"
  - "ENA 2721.14"
  - "T-S A29.55"
  - "T-S NS 29.119"
  - "T-S NS 30.184"
  - "T-S NS 332.72"
  - "T-S NS 296.216"
  - "T-S AS 195.17"
  - "T-S NS 295.131"
  - "Strasbourg Ms. 4068.32"
  - "T-S A26.151"
summary_rows:
  - label: "Possible torn leaves"
    value: "6 pairs in Cambridge"
  - label: "Possible consecutive leaves"
    value: "3 pairs across libraries"
  - label: "Jeremiah 31"
    value: "17 switches on one side, 13 on the other"
  - label: "Specialist review"
    value: "None yet"
viewer_data:
  table:
    columns: ["Image 1", "NS 294.122", "NS 294.125", "Read together", "English"]
    rows:
      - ["Line 1", "מ", "תנודד", "mitnoded", "lamenting"]
      - ["Line 8", "פרשת יום", "כפור", "parashat Yom Kippur", "Reading for the Day of Atonement"]
    mark: [2]
    caption: "Read the right-hand scrap (294.122) first. Line numbers count nonblank MiDRASH lines. These tentative readings at the torn edges supply no missing letters. The heading on line 8 was outside the search."
reproduce:
  command: "python3 findings/code/genizah-biblical-joins-001/check.py"
  files:
    - path: findings/code/genizah-biblical-joins-001/pairs.csv
      label: "Shelfmarks, page IDs, links and specific checks for each pair"
    - path: findings/code/genizah-biblical-joins-001/check.py
      label: "Recalculate the comparisons or rebuild them from both source archives"
    - path: findings/code/genizah-biblical-joins-001/anchors.json
      label: "Matched letter positions for the shortlist and alternative pairings"
  repo: null
  data_inputs: "MiDRASH 0.8 and Open Scriptures Hebrew Bible, revision db6c5c9b46b8f39346f10915ddb1a70dcd429901. Run the script with both ZIP paths in that order to repeat the text search for the listed items and all competing passages. Archive links are inside the script. The CSV supplies line measurements and ranks."
credit:
  observed_by: "Cambridge University Library, Jewish Theological Seminary via Princeton Digital Library, and Bibliothèque nationale et universitaire de Strasbourg. The Strasbourg piece was checked through transcription and catalogue data only."
  measured_by: "D. Stoekl Ben Ezra et al. (MiDRASH), Open Scriptures, Friedberg Jewish Manuscript Society and GenizahSearch (Hillel Gershuni and Dicta)."
  found_by: "@benvchurch with OpenAI Codex, which implemented the search and proposed the readings and translations. No independent Hebrew reader or manuscript specialist has verified them."
data:
  source: "MiDRASH Automatic Transcriptions of the Cairo Geniza Fragments, https://doi.org/10.5281/zenodo.17734473 and Open Scriptures Hebrew Bible, https://github.com/openscriptures/morphhb. Friedberg measurements and prior visual suggestions via https://github.com/gershuni/GenizahSearch/releases/tag/data-test"
  release: "MiDRASH 0.8 (2025), Friedberg enrichment 5.1.1 and visual similarity 1.0.0"
  license: "MiDRASH and Open Scriptures under CC BY 4.0. The underlying Westminster Leningrad Codex text is public domain. Short extracts and normalized alignment positions are adaptations. Original photographs remain subject to each library's terms."
  usage_rules: "Credit the source editions and indicate changes. Only derived comparisons and links are supplied. Obtain permission from Cambridge before republishing its images."
known_check:
  date: "2026-12-30"
  sources:
    - "Friedberg join groups and visual suggestions via GenizahSearch"
    - "Princeton Geniza Project fragment metadata revision b6ab892f9685c7a0c27d0525ca6f5ba2ed684fe7"
    - "Cambridge Digital Library and JTS image records, Pastdex and web searches by paired shelfmarks including English and Hebrew queries"
  result: "None of the nine pairs shared a direct Friedberg join group or a Princeton document in the mapped records. Earlier Friedberg image suggestions include the Jeremiah pair and all three sequences. Coverage and shelfmark matching are incomplete, especially for biblical texts. Earlier scholarship may already identify these pairs."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

On one Cambridge scrap, a large Hebrew heading breaks off after “reading for the day of.” A second scrap appears to supply “atonement,” suggesting a single page of synagogue readings.

## Introduction

Many copies of the same biblical verses survive among the papers of the Cairo Genizah. If torn pieces complete a series of lines on one side, they should do so again when turned over.

## Methods

The search aligned [MiDRASH transcriptions](https://doi.org/10.5281/zenodo.17734473) from 522,560 images with the consonants of the Hebrew Bible. It counted a switch when neighboring matches came from different scraps with 0–38 letters between them, requiring at least two switches per side and six overall. A separate search for consecutive leaves used short textual gaps, similar line heights and counts, and existing Friedberg image suggestions.

## Results

Compare image 1 of [T-S NS 294.122](https://cudl.lib.cam.ac.uk/view/MS-TS-NS-00294-00122/1) on the right with [T-S NS 294.125](https://cudl.lib.cam.ac.uk/view/MS-TS-NS-00294-00125/1) on the left. The text switches pieces 13 times above the heading and 17 times on image 2. The first line appears to divide a word in Jeremiah 31:18. After selection, the same test passed in one of 150 other comparisons with overlapping passages on both sides, pairing T-S NS 332.72 with T-S AS 194.256 in Isaiah.

| Passage | First piece | Second piece | Evidence |
| --- | --- | --- | --- |
| Jeremiah 31 | T-S NS 294.125 | T-S NS 294.122 | 17 and 13 switches |
| 2 Kings 2–3 | T-S NS 294.94 | T-S AS 196.325 | 10 and 11 |
| Isaiah 57–58 | T-S AS 190.382 | T-S AS 193.219 | 11 and 26 |
| Genesis 37–38 | T-S NS 29.119 | T-S NS 30.184 | 23 and 24 |
| Isaiah 61–63 | T-S NS 332.72 | T-S NS 296.216 | 19 and 17 |
| Numbers 4–6 | T-S AS 195.17 | T-S NS 295.131 | 19 and 30 |
| Psalms 50–51 | T-S AS 44.65 | ENA 3631.2 | Next leaf, 0-letter gap |
| Deuteronomy 10–11 | ENA 2721.14 | T-S A29.55 | Next leaf, 0-letter gap |
| Leviticus 13 | Strasbourg Ms. 4068.32 | T-S A26.151 | Next leaf, 14-letter gap |

## Discussion

A separate test for a horizontal tear recovered the recorded Exodus join T-S AS 22.22 with T-S NS 284.108 before catalogue lookup, but that single example cannot establish accuracy. Machine errors and similar copies could mimic the matches, especially in the three proposed sequences, where the gaps measure unmatched letters in a reference text. A specialist could test the six proposed tears by comparing the edges, fibers, thickness and ruling on both sides at the same scale, then check the handwriting and binding order of the separate leaves.

The [Cambridge](https://www.artefacts.divinity.cam.ac.uk/world-of-manuscripts.html) and [JTS](https://dpul.princeton.edu/cairo_geniza) collection histories document their acquisition. For Strasbourg see the [1923 catalogue range](https://initiale.irht.cnrs.fr/it/biblio/839) and the [library inventory under 4068](https://bnu.hypotheses.org/files/2023/02/court-releve-dinformation-incomplet-sur-la-serie-de-manuscrits-attribuables-a-la-Gueniza-du-Caire.pdf).
