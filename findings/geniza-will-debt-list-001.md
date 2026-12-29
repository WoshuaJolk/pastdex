---
id: geniza-will-debt-list-001
name: A Cairo Geniza debt list and a possible match for its missing will
batch_count: null
short_description: "A list of debts from medieval Cairo may belong to a torn will of 1219/20 that is catalogued separately"
claim: "Candidate link, not a physical join: the debt list T-S NS 325.8, whose will is catalogued as not found, may belong with the will T-S NS J347 (1219/20 CE). Eight of the list's 11 entries appear in the same order in the will, and the five amounts that could be confirmed in the will's photograph agree. No specialist has checked it."
claim_type: proposed link between two documents
kind: document-match
topic: texts
subjects:
  - Ayyubid
  - Hebrew alphabet
  - Wills
  - Lists (document genres)
  - Manuscripts (documents)
categories:
  - text-analysis
  - documents
status: candidate
vouched_by: null
location: none
region: null
provenance: documented
provenance_note: "Both are in the Taylor-Schechter Genizah Collection at Cambridge University Library, given by Solomon Schechter and Charles Taylor in 1898. They come from the Cairo Genizah."
human_remains: false
exposes_living_people: false
discoverer: "Joshua Wolk (@WoshuaJolk)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  cutout_label: null
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null
  figure: "findings/assets/geniza-will-debt-list-001/manuscripts.webp"
  figure_caption: "The fronts of the debt list (left) and the torn will (right), not to the same scale. Photographs: Cambridge University Library, T-S NS 325.8 and T-S NS J347. Shown with permission and not covered by this entry's license."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
  - "T-S NS 325.8"
  - "T-S NS J347"
  - "PGPID 4287"
  - "PGPID 4321"
summary_rows:
  - label: "Held by"
    value: "Cambridge University Library"
  - label: "Photo rights"
    value: "Cambridge University Library"
  - label: "Transcriptions"
    value: "S. D. Goitein, Princeton Geniza Project"
  - label: "Entries that line up"
    value: "8 of 11, in the same order"
  - label: "Amounts that agree"
    value: "5 of 5 confirmed in the photograph"
  - label: "Main conflict"
    value: "One debtor's name differs"
  - label: "Specialist review"
    value: "None yet"
viewer_data: {}
reproduce:
  command: "python3 findings/code/geniza-will-debt-list-001/check_match.py PGP_TEXT_DIR PGP_METADATA_DIR"
  files:
    - path: findings/code/geniza-will-debt-list-001/check_match.py
      label: Search, shuffled-text control and entry-by-entry comparison
  repo: null
  data_inputs: "princetongenizalab/pgp-text at 4a3f8a42b2afe78f7a2294b0f9ef6ac71cd1c5fb and princetongenizalab/pgp-metadata at f12cb364c3cccebca6ecc9e607532bc2d5444eda"
credit:
  observed_by: "S. D. Goitein, who transcribed both documents; Princeton Geniza Project, which published the transcriptions"
  measured_by: "Claude (Anthropic AI model), from the transcriptions and Cambridge's online photographs"
  found_by: "Claude (Anthropic AI model), working for Joshua Wolk"
data:
  source: "Princeton Geniza Project transcriptions and catalogue; Cambridge University Digital Library photographs"
  release: "2026-12-28"
  license: "Princeton Geniza Project data: CC BY-NC 4.0. Cambridge photographs: rights rest with Cambridge University Library, shown with permission as confirmed by the submitter, and not covered by this entry's CC BY 4.0 license"
  usage_rules: "To reuse the photographs, contact Cambridge University Library. Otherwise only facts and short credited quotations are given here. Follow the links for the full texts and photographs"
known_check:
  date: "2026-12-28"
  sources:
    - "Princeton Geniza Project pages for both documents: neither cites the other, and each lists no related documents"
    - "Goitein's index cards 11951 and 12151: neither mentions the other document"
    - "Goitein, A Mediterranean Society, vol. III, machine-read text: cites the will, with no mention of the list found"
    - "OpenAlex (both shelfmarks) and general web searches in English: no link found"
    - "NOT checked: Goitein, A Mediterranean Society, vol. I, p. 264, which discusses the list; Hebrew-language scholarship"
  result: "No earlier link found, but the check is incomplete. Goitein worked on both documents and may have noted it already."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary
A list of debts from medieval Cairo was catalogued with a note that the will it belonged to had not been found. A torn will from 1219/20, catalogued separately, has a very similar run of debts, so the two may concern the same person's estate.

## Introduction
Both papers come from the Cairo Geniza, a synagogue store of worn-out writings, and are in Judaeo-Arabic (Arabic in Hebrew letters). [T-S NS 325.8](https://geniza.princeton.edu/en/documents/4287/) is an undated list of 11 debts owed to Abū l-Baqāʾ. The catalogue says it once accompanied his will. [T-S NS J347](https://geniza.princeton.edu/en/documents/4321/) is the left half of a will made in Fustat (Old Cairo).

Cambridge University Library has larger photographs of [the debt list](https://cudl.lib.cam.ac.uk/view/MS-TS-NS-00325-00008/1) and [the will](https://cudl.lib.cam.ac.uk/view/MS-TS-NS-J-00347/1). Rights in the photographs rest with the library, and this entry's license does not cover them. The transcriptions and catalogue descriptions come from the Princeton Geniza Project (CC BY-NC 4.0).

## Methods
An AI model searched 7,906 transcribed Geniza documents for pairs that share rare names, then compared this pair entry by entry. The name search was designed after a broader phrase search returned mostly standard formulas. As a control, the same search was run on text with its words shuffled.

## Results
The search gave 105 pairs that the catalogue does not link, and this one ranked 22nd. Five shuffled runs gave 0 to 2. We chose it by reading the candidates, not by its rank. Two full names, Sayyid al-Ahl al-Qāhirī and Makārim al-Maḥallī, occur in only these two of the transcribed documents.

![Diagram: the debts in each document, side by side. Amounts are in gold dinars unless marked silver (dirhams). Struck-out numbers were corrected in the list.](findings/assets/geniza-will-debt-list-001/debts-compared.webp)

| List entry | List | Will (lines 15–19) |
|---|---|---|
| 2. Manṣūr b. al-Nāʾila | 14, corrected from 24 | …al-Nāʾila, 14 |
| 3. Futūḥ al-Qalyūbī | 6 | Futūḥ b. … (rest lost) |
| 4. b. al-Kabīna, Indian indigo | 28 and a fraction | … Indian indigo, 28 … |
| 5. b. Duwayra | 8 | (name lost), 8 |
| 6. Sayyid al-Ahl al-Qāhirī | 80 dirhams | same name (amount lost) |
| 7. Abū l-Ḥasan al-Qāhirī | 60 dirhams | …rī, 60 dirhams |
| 8. Makārim al-Maḥallī | 40, corrected from 60 | same name (amount lost) |
| 9. Muʿammar al-Qalyūbī | 76, corrected from 80 | …mr al-Qalyūbī, 76 |

Entry 5 is matched by its position and amount only. In entries 2 and 9 the will has the corrected figure: `עינא ארבעה עשר` ("gold, fourteen") and `עינא סתה וסבעין` ("gold, seventy-six"), in Goitein's transcription.

## Discussion
- **Conflict:** the list ends with Mufaḍḍal b. Abū Ghālib, 3 dinars. The will has a "b. Abū Ghālib", also 3 in Goitein's transcription, but the letters before it look like Dāwūd. The catalogue takes them as the end of a title. We could not confirm the 3, so this entry is not counted.
- **Also not counted:** Goitein read entry 1's name, Bahā, in the will, but the word is damaged. Entry 10 was not found where expected.
- **Testator:** the will does not clearly name Abū l-Baqāʾ. Goitein restored its damaged name as Abū l-Surūr.
- **Other explanations:** two related people, or partners, could share debtors.
- **Inference only:** the corrected figures could mean that the list was a draft for the will, which would date it to about 1219/20.

No specialist in Judaeo-Arabic has checked this, and AI readings of the photographs are not independent evidence. A specialist's comparison of both originals, with Goitein's vol. I, p. 264, would settle it.
