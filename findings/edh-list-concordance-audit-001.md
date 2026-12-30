---
id: "edh-list-concordance-audit-001"
name: "Epigraphic Database Heidelberg (EDH) and LIST v1.2"
batch_count: 28
short_description: "28 high-similarity duplicate Latin inscription pairs remain unmerged in EDH and LIST v1.2 despite 25 EDCS links"
claim: "Across 80,407 unique EDH records in LIST v1.2 (33,043 filtered monumental texts), 28 high-similarity pairs remain active and uncross-referenced in cached live EDH JSON (2026-12-29), including 4 independently corroborated single stones and 25 pairs already grouped under one EDCS-ID in LIST partner_link."
claim_type: "new-find"
kind: "document-match"
topic: "lives"
subjects:
- "Roman (ancient Italian culture or period)"
- "Latin (language)"
- "Inscriptions"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
location_reason: "Digital metadata concordance audit of published Roman inscription corpora (EDH, EDCS, and LIST v1.2); reveals no new site or object locations."
provenance: "no-object"
provenance_note: "The finding concerns digital database concordance records in published corpora (LIST v1.2 and EDH JSON) and makes no object-level ownership or excavation claims."
human_remains: false
exposes_living_people: false
tested_on: "No new reading or decipherment is proposed; the detector was calibrated against 19 pairs already sharing a Trismegistos URI in LIST v1.2 and a 10,000-pair stratified random baseline."
discoverer: "Ricardo Pinho (@rpinho_sci)"
discovered_date: "2026-12-29"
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
- "Zenodo 25773231"
- "HD048596"
- "HD050944"
- "HD048593"
- "HD050778"
- "HD045137"
- "HD038080"
- "HD020292"
- "HD023741"
summary_rows:
- label: "Corpus audited"
  value: "80,407 unique EDH records in LIST v1.2 (33,043 filtered monumental texts)"
- label: "Retained duplicate pairs"
  value: "28 pairs (4 independently corroborated, 24 probable candidates)"
- label: "Already linked by EDCS"
  value: "25 of 28 pairs grouped in LIST partner_link yet unmerged in EDH and LIST"
- label: "Spatial discrepancies"
  value: "3 cross-country or lost-country pairs (up to 326.8 km apart)"
- label: "Manual exclusions"
  value: "14 genuine ancient twin monuments and multi-copy series removed"
- label: "Specialist review"
  value: "None yet (candidate)"
reproduce:
  command: "python3 scripts/reproduce_epigraphy_audit.py"
  files:
  - path: findings/code/edh-list-concordance-audit-001/pastdex_similarity_distribution.csv
    label: The numbers in the chart
  - "findings/code/edh-list-concordance-audit-001/confirmed_edh_duplicates.csv"
  repo: "https://github.com/rpinho/history/tree/main/epigraphy_audit_2026"
  data_inputs: "LIST v1.2 (Zenodo 10473706, CC BY 4.0) and cached live EDH JSON responses fetched 2026-12-29T23:49:00Z."
credit:
  observed_by: "Epigraphic Database Heidelberg (EDH), Epigraphic Database Clauss-Slaby (EDCS), and SDAM LIST v1.2"
  measured_by: "Ricardo Pinho with AI coding and adversarial review agents"
  found_by: "Ricardo Pinho (@rpinho_sci)"
contact: "https://github.com/rpinho/history"
data:
  source: "LIST v1.2 (Zenodo 10473706) and Epigraphic Database Heidelberg JSON API (https://edh.ub.uni-heidelberg.de/). Archived bundle at Zenodo 10.5281/zenodo.25773231."
  release: "LIST v1.2; EDH JSON fetched 2026-12-29"
  license: "CC BY 4.0"
  usage_rules: "Derived concordance tables and scripts are CC BY 4.0; source corpora retain their original licenses."
known_check:
  date: "2026-12-29"
  sources:
  - "Epigraphic Database Heidelberg (EDH) live JSON API checked 2026-12-29 (0/28 reciprocal HD cross-references)"
  - "LIST v1.2 partner_link column from EDCS (25/28 pairs already grouped under one EDCS-ID)"
  - "Ubi Erat Lupa 9095 (confirms HD045137 and HD038080 share museum inventory 2000.204.1)"
  - "P. Pilhofer, Philippi 2 (2000/2009), Nr. 638 and Nr. 644; Naddari and Hamrouni (p. 426) and Khanoussi and Mastino (p. 161) on CIL VIII 26415; Cooley and Salway, JRS 102 (2012), p. 291 n. 600 and EDR on Tarracina"
  result: "Searched in English, German, French, and Italian. EDCS partner_link already groups 25 of the 28 pairs under one EDCS-ID, and Ubi Erat Lupa 9095 concords the Vetus Salina tablet, yet all 28 pairs remain unmerged in cached live EDH JSON and duplicated as separate rows in LIST v1.2."
reported_to: "not yet"
community_contact: null
viewer_data:
  plot:
    made_from: {"file": "findings/code/edh-list-concordance-audit-001/pastdex_similarity_distribution.csv", "x": "similarity_pct", "y": ["retained_duplicates_pct", "random_control_pct"]}
    mode: "scatter"
    x_label: "Normalized Indel similarity (%)"
    y_label: "Share of pairs (%)"
    series:
      - label: "Retained duplicate pairs (%)"
        style: points
        points:
          [[2.5, 0], [7.5, 0], [12.5, 0], [17.5, 0], [22.5, 0], [27.5, 0], [32.5, 0], [37.5, 0],
           [42.5, 0], [47.5, 0], [52.5, 0], [57.5, 0], [62.5, 0], [67.5, 0], [72.5, 0], [77.5, 0],
           [82.5, 0], [87.5, 0], [92.5, 3.57], [97.5, 96.43]]
      - label: "Stratified random baseline (%)"
        style: points
        points:
          [[2.5, 0.24], [7.5, 0.27], [12.5, 0.33], [17.5, 0.91], [22.5, 2.02], [27.5, 5.15], [32.5, 14.97], [37.5, 33.36],
           [42.5, 30.53], [47.5, 7.9], [52.5, 2.79], [57.5, 0.82], [62.5, 0.38], [67.5, 0.23], [72.5, 0.03], [77.5, 0.01],
           [82.5, 0.01], [87.5, 0.02], [92.5, 0.01], [97.5, 0.02]]
---

## Plain-language summary

Major Roman inscription databases sometimes list the same carved stone twice under different ID numbers and even in different modern countries. Auditing 80,407 Heidelberg records inside LIST v1.2 turned up 28 high-similarity unmerged pairs, including 25 that the Clauss-Slaby database already links together.

## Introduction

Quantitative studies of Roman history rely on aggregated datasets like LIST v1.2, which combines the Epigraphic Database Heidelberg (EDH) and the Epigraphic Database Clauss-Slaby (EDCS). When the same inscription is cataloged twice from two print publications without a cross-reference, automated pipelines emit two separate records and can place the same stone in two regions or countries.

## Methods

From 80,407 unique EDH records in LIST v1.2, we excluded mass-produced or formulaic types (tiles, milestones, diplomas, stamps) and kept 33,043 monumental texts with at least 40 normalized characters (including spaces) and 7 words. Pairs sharing at least 3 rare tokens (length at least 5, corpus frequency 2 to 40) and at least 85% normalized Indel similarity (`rapidfuzz.fuzz.ratio`) yielded 263 pairs: 19 already linked by Trismegistos URI (positive calibration) and 244 checked against cached live EDH JSON (fetched 2026-12-29). After removing 25 pairs with fetch errors, 65 heuristic twin or consecutive-bibliography pairs, and 4 multi-copy series pairs, 150 active candidates remained. Partitioning all 150 candidates (`150 = 3 + 10 + 95 + 14 + 28`) left 42 high-similarity Tier-A pairs (`>= 95%` or exact shared catalog number), from which 14 genuine ancient twin monuments or parallel series (such as Avianius Vindicianus bases at Tarracina and Fondi, Bonn Matronae altars, and Barcino statue bases) were manually excluded. We also drew a 10,000-pair stratified random baseline across 112 non-null province-by-type strata.

## Results

The 28 retained pairs have a median normalized Indel similarity of 99.11% (versus 38.96% in the 10,000-pair stratified random baseline, where only 1 pair of related family bases at Byllis passed both gates). All 28 pairs remain unmerged in cached live EDH JSON with zero reciprocal HD cross-references, and 26 carry two distinct Trismegistos URIs. Four pairs are independently corroborated as single stones: two sharing exact Pilhofer *Philippi 2* numbers (`HD048596`/`HD050944`, Nr. 644; `HD048593`/`HD050778`, Nr. 638), one concorded to museum inventory `2000.204.1` in Ubi Erat Lupa 9095 (`HD045137`/`HD038080`), and one Uchi Maius lintel (`HD020292`/`HD023741`, `CIL VIII 26415`). Crucially, 25 of the 28 pairs are already grouped under a single EDCS-ID inside LIST v1.2's `partner_link` field yet appear as two rows in LIST v1.2, including cross-country discrepancies between Bulgaria and Greece (`HD028117`/`HD050419`) and Algeria and Tunisia (`HD025090`/`HD023760`, 326.8 km apart).

## Discussion

This audit documents a digital concordance gap between EDH, EDCS, and LIST v1.2 rather than new print discoveries. Only 4 pairs are independently corroborated as single stones; the remaining 24 are classified as probable duplicate candidates pending object-level verification, and live EDCS or Trismegistos web records were not independently queried beyond LIST v1.2 and cached EDH JSON. AI coding and review agents assisted with the analysis and drafting; no epigraphic specialist has reviewed the entry yet.
