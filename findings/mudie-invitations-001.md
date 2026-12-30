---
id: mudie-invitations-001
name: "Charles E. Mudie papers, replies to invitations"
batch_count: 6
short_description: "Hughes and Woolner accepted Mudie’s invitation, though the catalogue says both declined"
claim: "For the opening of Mudie’s Great Hall on 17 December 1860 CE, the replies of Thomas Hughes and Thomas Woolner agree with the acceptance list on parties of one and two respectively. Four other letters suggest corrections to dates or attributions, including a narrower range for Charles Darwin’s reply to an unidentified invitation."
claim_type: correction
kind: event
topic: lives
subjects:
  - Victorian
  - British English (language)
  - Letters (correspondence)
  - Invitations
categories:
  - documents
  - handwriting
  - text-analysis
status: candidate
vouched_by: null
location: none
region: null
provenance: documented
provenance_note: >-
  The University of Illinois Urbana-Champaign Rare Book & Manuscript Library describes
  these as the papers of the original collector, London publisher Charles Edward
  Mudie (1818–1890). His incoming correspondence and the list of replies survive
  together. The university’s 1976 Manuscripts Guide, p. 322, records the collection
  there and names the opening and several correspondents. The finding aid gives
  no accession date or intervening chain of custody. These are family and business
  papers, with no archaeological findspot.
human_remains: false
exposes_living_people: false
discoverer: "@yunidev-uk"
discovered_date: "2026-12-29"
viewer: table
coords: {lat_deg: null, lon_deg: null, uncertainty_m: null}
observed_dates: ["2026-12-29", "2026-12-30"]
identifiers:
  - "University of Illinois Urbana-Champaign, Charles E. Mudie papers, MSS00042"
  - "00042_01_75_01"
  - "00042_01_26_04"
  - "00042_01_55_01"
  - "00042_01_01_01"
  - "00042_01_32_01"
  - "00042_01_41_01"
  - "00042_01_15_01"
  - "DCP-LETT-13828"
summary_rows:
  - {label: "Occasion", value: "Great Hall opening, 17 December 1860 CE"}
  - {label: "Darwin’s occasion", value: "Unknown"}
  - {label: "Independent human review", value: "Pending"}
viewer_data:
  table:
    columns: ["Writer", "Catalogue", "Letter", "Places on list"]
    rows:
      - ["Thomas Hughes", "Declined", "Yes, without his wife", "1"]
      - ["Thomas Woolner", "Declined", "Yes, hopes to bring a friend", "2"]
      - ["Wilkie Collins", "Accepted", "Yes, later apologised for absence", "1"]
      - ["George Augustus Sala", "Accepted", "Yes, for Monday the 17th", "1"]
    mark: [1, 2]
    caption: "Replies in December 1860 CE compared with the University of Illinois digital descriptions. The list counts acceptances. Someone could still miss the evening."
reproduce:
  command: "python3 findings/code/mudie-invitations-001/check.py"
  files:
    - path: findings/code/mudie-invitations-001/evidence.csv
      label: "Letters and list, with readings, locations and links to the scans"
    - path: findings/code/mudie-invitations-001/check.py
      label: "Recount the comparisons and check dates. Add --live to check the Illinois records"
    - path: findings/code/mudie-invitations-001/notes.md
      label: "Source references, competing explanations and searches for earlier corrections"
  repo: null
  data_inputs: "Illinois MSS00042 item records and page scans linked in evidence.csv, checked 30 December 2026. The script uses supplied visual readings. It does not recognise handwriting."
credit:
  observed_by: "Charles E. Mudie and correspondents. Scans and catalogue by the University of Illinois Urbana-Champaign Rare Book & Manuscript Library."
  measured_by: "OpenAI Codex read the English scans and compared the guest list. No independent human check yet."
  found_by: "@yunidev-uk with OpenAI Codex. The 1976 Illinois guide already names Sir Francis Palgrave."
data:
  source: "Charles E. Mudie papers, University of Illinois Urbana-Champaign, and the Darwin Correspondence Project, letter 13828"
  release: "Illinois IIIF records and Cambridge online edition checked 2026-12-30"
  license: "Illinois marks the selected scans public domain in the United States. Modern editions and catalogue descriptions retain their respective rights."
  usage_rules: "Original readings from linked scans and paraphrases of the catalogues. No pictures or modern editions reproduced."
known_check:
  date: "2026-12-30"
  sources:
    - "Illinois MSS00042 finding aid, digital records and Brichford, Sutton and Walle, Manuscripts Guide (1976), p. 322"
    - "Darwin Correspondence Project 13828 and person 5313, Oxford Dictionary of National Biography, The Letters of Wilkie Collins 0386"
    - "Wade, Mudie’s Select Library and the Shelf Life of the Nineteenth-Century Novel (2025), section 2.2"
    - "Pastdex index, OpenAlex and web searches in English, French and German. Queries and limits in notes.md."
  result: >-
    The older Illinois guide already names Sir Francis. Wade follows the attribution
    and date also found in the digital catalogue. The Darwin edition identifies the
    couple and separately records their marriage. The searches did not locate a
    published reconciliation of the two refusals with the list. Unindexed books,
    unpublished catalogue work and curators’ knowledge remain open.
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
The University of Illinois catalogue says that writer Thomas Hughes and sculptor Thomas Woolner both turned down an invitation to a London library opening. Hughes accepted for himself and sent his wife’s regrets, while Woolner hoped to bring a friend.

## Introduction
Charles Edward Mudie opened the Great Hall of his circulating library on Monday 17 December 1860 CE. A search for the occasion of an undated reply by Charles Darwin led to Mudie’s list headed “Invitations accepted”.

## Methods
We first looked for independent dates that could narrow the range assigned to Darwin’s letter. We then compared the other replies with the names and party sizes on the list, a test added during the search. Both known acceptances we checked, by Wilkie Collins and George Augustus Sala, matched. Neither of two controls, a donation receipt and an earlier dinner refusal, qualified.

## Results
The page break in Hughes’s [5 December letter](https://images.digital.library.illinois.edu/iiif/2/75463910-030f-013a-7ab5-02d0d7bfd6e4-3/full/!1000,1000/0/default.jpg) separates his acceptance from the explanation about his wife. Woolner’s [3 December reply](https://images.digital.library.illinois.edu/iiif/2/5b83f330-0310-013a-7ab5-02d0d7bfd6e4-7/full/!1000,1000/0/default.jpg) uses a double negative. The [list](https://images.digital.library.illinois.edu/iiif/2/d2413770-0310-013a-7ab5-02d0d7bfd6e4-a/full/!1000,1000/0/default.jpg) gives Hughes one place and Woolner two.

| Writer | Catalogue or edition | Reading from the letter | Proposed correction |
|---|---|---|---|
| Hughes | Declines | “I shall be delighted to come to your opening” | Accepts alone |
| Woolner | Declines | “I shall not fail to take advantage of your kind invitation” | Accepts, hopes for a guest |
| W. Harrison Ainsworth | 17 December 1860 | 7 December, opening on the 17th | Separate the two dates |
| Kingsley | Henry, 16 December 1860 | Cambridge, 14 December, mentions Mrs Kingsley | Probably Charles |
| Palgrave | Francis Turner, 8 December 1869 | 8 December 1860, Public Record Office | Probably his father Sir Francis |
| Darwin | 10 December 1842–45 or 1855–68 | Addresses both Mr and Mrs Mudie | 1855–68 if correctly identified |

All dates are Gregorian CE. Charles Edward Mudie and Mary Kingsford Pawling [married in 1847](https://academic.oup.com/oxford-dictionary-of-national-biography/reference/63486/reference-article-abstract/581323833), eliminating four early years in the [Darwin edition](https://www.darwinproject.ac.uk/view/letters/DCP-LETT-13828).

## Discussion
Collins later apologised for missing the evening, so an acceptance cannot prove attendance. Another December invitation in 1857 shows why Darwin’s exact year remains open. The Cambridge dateline fits Charles Kingsley’s professorship, and the Public Record Office stationery fits Sir Francis Palgrave’s post there. Both attributions need independent handwriting checks. The Palgrave date affects [Karen Wade’s study of Victorian reading](https://doi.org/10.1017/9781009478991), which quotes the letter under the son’s name in 1869.
