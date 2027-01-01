---
id: "beham-prodigal-son-copy-001"
name: "The Return of the Prodigal Son, Cleveland print"
batch_count: null
short_description: "Cleveland's unnamed print may copy Beham's engraving from a different plate"
claim: "The Cleveland print, listed without an artist, is a candidate for a line-by-line copy of Sebald Beham's 1540 engraving of The Return of the Prodigal Son. Two genuine Beham impressions shared 1,789 fine points, while the Cleveland print shared 18 and 23 with them, consistent with a second plate."
claim_type: "new discovery"
kind: "identification"
topic: "craft"
subjects:
- "German Renaissance-Baroque styles"
- "Engravings (prints)"
- "Prints (visual works)"
categories:
- "fragment-matching"
- "manuscript-imaging"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "documented"
provenance_note: "The print is in the Cleveland Museum of Art, accession number 1925.43, given by Ralph King. The accession number dates from 1925. We compared images, not the sheets."
human_remains: false
exposes_living_people: false
tested_on: "Ten known visual pairs were kept aside, and 9 were explained by the matching rule. No text was held out, and no reading or translation is claimed."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: comparison
images:
  cutout: "findings/assets/beham-prodigal-son-copy-001/print.webp"
  cutout_label: "Cleveland Museum of Art 1925.43, CC0"
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "Cleveland Museum of Art 1925.43"
summary_rows:
- label: "Candidate object"
  value: "Cleveland print, listed without an artist"
- label: "Fine-detail control"
  value: "Two genuine Beham impressions, 1,789 matching points"
- label: "Candidate comparisons"
  value: "18 and 23 points with the two Beham impressions"
- label: "Search sample"
  value: "6,530 pre-1850 works and 98,486 image pairs"
- label: "Main weakness"
  value: "The contour check was tuned on known cases, and print catalogues were not checked"
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/beham-prodigal-son-copy-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Fine-detail points that match"
    mark: [2, 3]
    rows:
      - "Two Beham impressions (same plate)"
      - "Unnamed print and Beham impression A"
      - "Unnamed print and Beham impression B"
    series:
      - label: "Matching points"
        values: [1789, 18, 23]
  table:
    columns:
    - "Comparison"
    - "Matching points"
    - "What it tests"
    rows:
    - - "Two Beham impressions"
      - "1,789"
      - "Same-plate control"
    - - "Unnamed print vs Beham impression A"
      - "18"
      - "Candidate different-plate comparison"
    - - "Unnamed print vs Beham impression B"
      - "23"
      - "Candidate different-plate comparison"
    - - "Random pairs"
      - "3 of 3,000"
      - "False-positive control"
    - - "Same subject, different artist"
      - "20 of 1,500"
      - "Lookalike control"
    mark:
    - 1
    - 2
    - 3
    caption: "Fine-detail matching points counted between prints. The first row is the same-plate control. The lower counts support a different plate, while the last two rows show false matches in broader controls."
reproduce:
  command: null
  files:
    - path: findings/code/beham-prodigal-son-copy-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Met Open Access collection data, National Gallery of Art open data, Art Institute of Chicago public collection data and Cleveland Museum of Art Open Access data, accessed 2026-12-23. Public object images from the Met, Cleveland and National Gallery of Art records were compared."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Met Open Access collection data, National Gallery of Art open data, Art Institute of Chicago public collection data and Cleveland Museum of Art Open Access data, accessed 2026-12-23. Public object images from the Met, Cleveland and National Gallery of Art records were compared."
  release: ""
  license: "Cleveland Museum of Art, Metropolitan Museum of Art and National Gallery of Art open data are CC0. For the Art Institute of Chicago data, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Search summary for Shen (2019), ArtMiner, a search for repeated details in art collections."
  - "Search summary for John Resig's TinEye run on the Frick photo archive, which reported copies and cataloguing errors."
  - "Search summary for Jenicek and Chum (2019), a study of image retrieval across paintings, drawings and prints."
  - "Preprint rs-10759054, a discussion of whether a same-print image is one question."
  - "Search summaries for Replica/Cini, MIT Met and Rijksmuseum, and Pharos/ArtVision, covering image-copy and collection-matching tools."
  result: "Search summaries named ArtMiner and Resig's Frick search as the closest published precedents. About five web searches found no published drawing-against-print search across open museum collections, but this absence is weak evidence. The Cleveland print was not checked in Hollstein or Pauli, and print-only catalogues were not checked. Priority is unknown. We have not contacted the cited authors or the curators."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A Cleveland print listed without an artist repeats Sebald Beham's 1540 engraving of The Return of the Prodigal Son, including Beham's initials. Fine-detail matches suggest that it was cut from a different plate, but the identification remains a candidate.

## Introduction

An impression is one print pulled from an engraved plate. The National Gallery of Art and another Cleveland print are attributed to Beham. The Cleveland print shows the same scene, includes the HSB initials, and lacks the small plate number 4. Its public record gives no artist or model.

The question is whether this sheet copied Beham's design from a fresh plate. A new plate requires the cutter to remake the tiny lines, so direct print comparisons can separate a copy from another impression of the same plate.

## Methods

We compared public collection images. A matcher split each image into small patches, found similar patches and counted those that still agreed after alignment. We then compared much finer points directly between the prints. The main control was two genuine Beham impressions expected to come from one plate.

The wider search used 6,530 works made before 1850 and produced 98,486 candidate pairs after titles or artist names were used to find likely partners. A contour check was added after the first score and tuned on 20 known hard cases. One analyst judged the remaining candidates by eye. No text was transcribed or translated.

## Results

The two Beham impressions shared 1,789 fine points. The Cleveland print shared 18 points with one and 23 with the other. The visible HSB initials remain, while plate number 4 is absent. In the broader controls, random pairs passed 3 times in 3,000, and works with the same subject but different artists passed 20 times in 1,500.

The measured result is the large gap between the same-plate control and the Cleveland comparisons. The inference is that the Cleveland image follows Beham's composition but was made from another plate.

## Discussion

The sample favoured works whose titles or artists already resembled each other, so it cannot estimate how many hidden copies have different labels. The contour check was tuned on the same known cases used to test it. Image quality, alignment and a skilled copyist could affect the fine-point counts. The curators may already know the link for reasons outside the public record, and we have not contacted them.

The decisive check would be a print specialist's comparison of the original Cleveland sheet with the Beham copy listings in Hollstein or Pauli and with Cleveland's object file. That check could establish both whether the different-plate copying is recorded and whether this candidate is already known.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/museum-twins/>.

