---
id: old-bailey-pages-001
name: "Old Bailey Proceedings Online, six London trials, 1811–1909 CE"
batch_count: 6
short_description: "Mary Wright’s Old Bailey shoplifting record appears to include another defendant’s sentence"
claim: "Six proposed corrections to the digital edition concern one repeated page image and five transcripts that diverge from print. In the 1811 session the edition appears to assign a different defendant’s sentence to Mary Wright."
claim_type: correction
kind: transcription-correction
topic: lives
subjects:
  - "Judicial records"
  - "Proceedings (reports)"
  - "English (language)"
categories: [text-analysis, documents]
status: candidate
vouched_by: null
location: none
region: null
provenance: no-object
provenance_note: "The claims concern the text and indexing of a published digital edition. Each reference identifies a public trial record."
human_remains: false
exposes_living_people: false
discoverer: "@yunidev-uk"
discovered_date: "2026-12-29"
viewer: table
images: {}
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: ["2026-12-29", "2026-12-30"]
identifiers:
  - "t18111204-13"
  - "t18601217-103"
  - "t18730818-565"
  - "t18790331-394"
  - "t19081020-53"
  - "t19091207-42"
summary_rows:
  - label: "Edition"
    value: "Old Bailey Online"
  - label: "Proposed corrections"
    value: "Six trial records"
  - label: "Mary Wright’s verdict"
    value: "Unresolved"
viewer_data:
  table:
    columns: ["Trial", "Online record", "Printed evidence"]
    rows:
      - ["Wright, 1811", "Iron theft penalty", "Linen charge, p. 18 missing"]
      - ["Cooke, 1860", "Stolen alpaca cloth", "A return from hospital"]
      - ["Ralph, 1873", "Page 401 twice", "Cook testifies on 403"]
      - ["Sutherland, 1879", "Page 459 twice", "Four witnesses on 458"]
      - ["Head, 1908", "Railway parcels", "Donkeys and a pony"]
      - ["Mack, 1909", "Blouse maker’s evidence", "Burgess gives evidence"]
    mark: [1]
    caption: "Each row names the first defendant. Page numbers refer to print. In Wright’s record the link for page 18 shows page 12."
reproduce:
  command: "python3 findings/code/old-bailey-pages-001/verify.py"
  files:
    - path: findings/code/old-bailey-pages-001/cases.csv
      label: "Six trial records, comparison records, scan links and proposed repairs"
    - path: findings/code/old-bailey-pages-001/verify.py
      label: "Check the six live transcripts and controls with Python 3.11 or later"
  repo: null
  data_inputs: "Discovery used Old Bailey Online XML 7.2, https://doi.org/10.15131/shef.data.4775434.v2. The targeted script reads live XML from the Digital Humanities Institute API. Open the CSV links to check printed page numbers, witnesses and sentence boundaries by eye. Changes to the edition can change the results."
credit:
  observed_by: "The reporters and printers of the Old Bailey Proceedings and the Proceedings of the Central Criminal Court"
  measured_by: "Old Bailey Online project, Universities of Sheffield and Hertfordshire and The Open University. Sharon Howard published the bulk XML. OpenAI Codex compared the text and scans."
  found_by: "@yunidev-uk with OpenAI Codex"
data:
  source: "Old Bailey Proceedings Online, https://www.oldbaileyonline.org/ and Sheffield’s Digital Humanities Institute"
  release: "Bulk XML 7.2 accessed 29 December 2026. Live trial records rechecked 30 December 2026."
  license: "Bulk XML under CC BY-NC 4.0. Early images credited to Harvard University Library via Harvester Microform, later images to Old Bailey Online."
  usage_rules: "Use the source material for non-commercial research with attribution. The entry links to the images and publishes only analysis, references and code."
known_check:
  date: "2026-12-30"
  sources:
    - "Pastdex index, Old Bailey Online live records, Digital Panopticon and Sharon Howard’s 2013 and 2015 project notes on errors and corrections"
    - "English, French and German web searches on duplicate and missing transcripts, plus searches by trial reference, names and case details"
    - "OpenAlex in English and French, including all six references, individual name and subject combinations, duplicate pages and erreurs de transcription"
  result: "Missing pages and tagging errors are known. I found no earlier public notice of these specific six discrepancies. Search indexes omit material, including private correction reports. Priority remains uncertain."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Mary Wright faced a charge of stealing linen in London in 1811. Her online record ends with a year in the house of correction and a one-shilling fine, apparently taken from an iron theft case.

## Introduction

The [Old Bailey Proceedings](https://www.oldbaileyonline.org/) pair searchable trial reports with scans of the printed pages. A search for reporters reusing testimony turned up six cases where the digital record needs checking.

## Methods

We searched the [bulk edition](https://doi.org/10.15131/shef.data.4775434.v2) for runs of at least 30 matching words across trials, ignoring case and punctuation. Counts include numbers and split words at breaks in the electronic text. A second search compared pages of at least 100 words within each session. We flagged pairs sharing at least 65% of the smaller set of distinct eight-word sequences. We chose examples for scan review after seeing the matches. All six pairs still matched in the live edition. These cases give no evidence that reporters recycled testimony between unrelated trials. None passed either test after we shuffled one side of each pair. The search also found genuine repetition in print. Alice Wilson’s case appears under [number 198](https://www.dhi.ac.uk/san/ob/1810s/181102200012.gif) and [number 245](https://www.dhi.ac.uk/san/ob/1810s/181102200041.gif).

## Results

[Wright’s case](https://www.oldbaileyonline.org/record/t18111204-13) starts as number 13 on [page 17](https://www.dhi.ac.uk/san/ob/1810s/181112040017.gif). [Image 18](https://www.dhi.ac.uk/san/ob/1810s/181112040018.gif) shows [page 12](https://www.dhi.ac.uk/san/ob/1810s/181112040012.gif) again. [Page 19](https://www.dhi.ac.uk/san/ob/1810s/181112040019.gif) describes a male worker and iron from a smith’s shop. The sentence immediately precedes case 17. The headings for cases 14–16 are missing. Both versions of page 12 agree in 1,167 of 1,168 word positions.

| Record | What the scans suggest checking |
|---|---|
| [Cooke](https://www.oldbaileyonline.org/record/t18601217-103) | [Page 122](https://www.dhi.ac.uk/san/ccc/18601217/186012170040.jpg) leads straight into [123](https://www.dhi.ac.uk/san/ccc/18601217/186012170041.jpg). Remove 176 words of [burglary evidence](https://www.dhi.ac.uk/san/ccc/18601217/186012170050.jpg). |
| [Ralph](https://www.oldbaileyonline.org/record/t18730818-565) | The text runs 401, 401, 402, 404. Restore [403](https://www.dhi.ac.uk/san/ccc/18730818/187308180201.jpg), including Jane Cook’s account of yellow wax. |
| [Sutherland](https://www.oldbaileyonline.org/record/t18790331-394) | Two identical blocks of 724 words reproduce page 459. [Page 458](https://www.dhi.ac.uk/san/ccc/18790331/187903310018.jpg) names four missing witnesses, including a detective who describes footprints. |
| [Head](https://www.oldbaileyonline.org/record/t19081020-53) | Remove 523 words of [railway testimony](https://www.dhi.ac.uk/san/ccc/19081020/190810200080.jpg) interrupting a sentence about [donkeys](https://www.dhi.ac.uk/san/ccc/19081020/190810200090.jpg) and [a pony](https://www.dhi.ac.uk/san/ccc/19081020/190810200091.jpg). |
| [Mack](https://www.oldbaileyonline.org/record/t19091207-42) | After 96 words, material from page 253 displaces the rest of [291](https://www.dhi.ac.uk/san/ccc/19091207/190912070073.jpg), including the start of John Burgess’s defence. |

## Discussion

[Digital Panopticon](https://www.digitalpanopticon.org/life?id=obpt18111204-13-defend183) draws Wright’s trial outcome from the same edition. A complete page 18 or an independent register could settle her verdict. [Earlier correction work](https://crimeinthecommunity.wordpress.com/2013/03/15/45424235231/) identifies similar risks. The sample gives no error rate and leaves open when the mistakes arose. OpenAI Codex read the English scans and checked the references. No independent human reader has verified the proposed repairs.
