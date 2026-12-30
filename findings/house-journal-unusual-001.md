---
id: house-journal-unusual-001
name: "House Journal, August 21, 1789"
short_description: "DocsTeach drops the ‘un’ from ‘unusual’ in a House Journal entry on punishment."
claim: "I propose correcting token 16 of 19 in the DocsTeach transcript of page 167, Article VIII, from ‘usual’ to the journal’s ‘unusual’."
claim_type: correction
kind: transcription-correction
topic: power
subjects: ["Legislative records", "Manuscripts (documents)", "Constitutions"]
categories: [text-analysis, documents]
status: candidate
location: none
region: null
provenance: documented
provenance_note: "The National Archives in Washington, DC holds the 1789 House Journal (RG 233, NAID 5743060) and the Senate’s annotated copy of the House text (RG 46, NAID 3535588). The Archives received early Senate records in 1937 and House records from the First Congress by 1947."
human_remains: false
exposes_living_people: false
tested_on: "The paired readings cover one 19-token sentence. Two later legislative stages and a separate Library of Congress transcription check the adjective."
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"
viewer: figure
images:
  cutout: findings/assets/house-journal-unusual-001/prefix.jpg
  cutout_label: "Last line of page 167, National Archives, public domain"
  figures:
    - label: "House Journal"
      detail: "NAID 5743060 · Aug 21, 1789 · p. 167 · VIII"
      src: findings/assets/house-journal-unusual-001/penalty.jpg
    - label: "Senate copy"
      detail: "NAID 3535588 · Aug 24, 1789 House text · p. 3 · XIII"
      src: findings/assets/house-journal-unusual-001/printXIII.jpg
  figure_caption: "National Archives, Records of the U.S. House of Representatives and U.S. Senate. Public domain."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2026-12-30"]
identifiers: ["National Archives Identifier 5743060, page 167", "National Archives Identifier 3535588, page 3"]
summary_rows:
  - label: "Handwritten record"
    value: "unusual"
  - label: "DocsTeach transcript"
    value: "usual"
  - label: "Printed House text"
    value: "unusual"
viewer_data:
  text_credit: "Codex, an AI assistant, read the English manuscript and printing. No translation was needed. Independent human review is pending."
  highlights:
    - label: "The missing prefix"
      text: "unusual"
      note: "DocsTeach reads ‘usual.’ Look just after ‘and’ on the last line of the journal. The printed copy uses a long s."
      boxes:
        House Journal: [[6.8, 52, 10.5, 23]]
        Senate copy: [[22, 63, 11.5, 24]]
reproduce:
  command: "python3 findings/code/house-journal-unusual-001/verify.py"
  files:
    - path: findings/code/house-journal-unusual-001/verify.py
      label: "Offline checks"
    - path: findings/code/house-journal-unusual-001/readings.csv
      label: "Full sentence readings across witnesses"
    - path: findings/code/house-journal-unusual-001/sources.csv
      label: "Original source hashes and retrieval times"
    - path: findings/code/house-journal-unusual-001/images.csv
      label: "Hashes of the three public-domain crops"
    - path: findings/code/house-journal-unusual-001/comparisons.csv
      label: "Counts for all screening comparisons"
    - path: findings/code/house-journal-unusual-001/differences.csv
      label: "Full token differences, including rejected variants"
    - path: findings/code/house-journal-unusual-001/injections.csv
      label: "Control and injection trials"
    - path: findings/code/house-journal-unusual-001/methods.md
      label: "Reading key and limitations"
  repo: null
  data_inputs: "Python 3 standard library. The CSV tables preserve readings and source hashes. The verifier checks the supplied readings and images offline. It cannot read handwriting."
credit:
  observed_by: "U.S. House and Senate records held by the National Archives. Journal transcript on DocsTeach, hosted by the National Archives Foundation. Additional electronic text from the Library of Congress."
  measured_by: "Brian Jordan with assistance from Codex"
  found_by: "Brian Jordan with assistance from Codex"
data:
  source: "https://docsteach.org/document/2-house-journal-first-session-first-congress/ and https://www.archives.gov/legislative/features/bor"
  release: "Pages retrieved December 30, 2026"
  license: "DocsTeach marks both National Archives primary sources as public domain. Original contributions are CC BY 4.0 for content and MIT for code."
  usage_rules: "Credit the National Archives for the scans and DocsTeach for the short transcript excerpt. The site’s general CC BY-NC-SA 4.0 terms apply to other site content unless otherwise marked."
known_check:
  date: "2026-12-30"
  sources:
    - "DocsTeach, House Journal of the First Session of the First Congress"
    - "National Archives, Congress Creates the Bill of Rights, page 131"
    - "Library of Congress, Printed Ephemera Collection, 212/16"
    - "Pastdex findings and follow-ups, GitHub issue search and English, Spanish and French web searches using DocsTeach, the journal title, NAID 5743060 and variants of the phrase"
  result: "The historical wording is familiar. I found no earlier public notice of this specific DocsTeach omission in the sources searched. OpenAlex was rate limited. Priority remains open."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A teaching transcription drops the first two letters of “unusual” from the phrase “cruel and unusual punishments.” The missing letters turn the adjective into its opposite.

## Introduction

The House Journal records the proposed amendments as members considered them on August 21, 1789. The passage appears at the foot of page 167, where the House numbered it VIII.

## Methods

I compared the [DocsTeach transcript](https://docsteach.org/document/2-house-journal-first-session-first-congress/) with the [handwritten page](https://docsteach.org/wp-content/uploads/documents/5743060/orig_5743060_13456.jpg). I counted each word and punctuation mark as one token, excluding the article label. I then checked the [printed House text](https://www.archives.gov/files/legislative/features/bor/images/bor-3-xl.jpg) and the [joint resolution](https://www.archives.gov/founding-docs/bill-of-rights-transcript). I selected this sentence for closer inspection after comparing versions of the amendments. The attached controls test comparisons of typed text. They cannot measure how reliably an AI assistant reads handwriting.

## Results

Eighteen of 19 tokens agree. At token 16, the journal reads “unusual” and the DocsTeach transcription reads “usual.” The House passed the text as Article XIII on August 24. The order to print it for the Senate appears at the foot of page 3 and is dated August 25. The September 25 resolution retains “unusual” in Article X.

## Discussion

The correction concerns the educational transcript alone. In the journal, “cruel” ends one line and “and unusual” begins the next. The close-up repeats the same scan. This targeted check cannot establish how often errors occur elsewhere in the journal. The later texts corroborate the adjective, although the [Library of Congress electronic text](https://tile.loc.gov/storage-services/service/rbc/rbpe/rbpe21/rbpe212/21201600/21201600.pdf#page=4) has the singular “punishment.” An AI assistant read the images. Independent human review is pending.
