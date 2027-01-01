---
id: "western-painting-catalogues-001"
name: "Western paintings in seven museum collections"
batch_count: null
short_description: "The outer shapes of 71,215 paintings show no clear preference for the golden ratio"
claim: "Of 71,215 dated Western paintings, 1,024 had a long-to-short side ratio within 1% of the golden ratio, against 1,101 ± 33 in shuffled measurements. This null result shows no clear overall excess in the recorded outer dimensions, though rare deliberate choices could go undetected."
claim_type: "null-result"
kind: "null-result"
topic: "craft"
subjects:
- "Paintings (visual works)"
- "Western European"
- "Canvas paintings"
- "Museum catalogs"
categories:
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns the distribution of measurements in seven published museum datasets. It depends on no single painting."
human_remains: false
exposes_living_people: false
tested_on: "No catalogue items were held out, so no held-out items were explained. Detection was checked by planting golden rectangles in shuffled samples, with 40 trials at each setting."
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
identifiers: []
summary_rows:
- label: "Sample"
  value: "71,215 dated Western paintings in seven collections"
- label: "Within 1% of the golden ratio"
  value: "1,024 paintings (1.4 %)"
- label: "Chance comparison"
  value: "1,101 ± 33 matches after shuffling side lengths"
- label: "Adjusted comparison"
  value: "About 1,003 expected matches using nearby shapes, a check added after seeing the counts"
- label: "Main weakness"
  value: "A standard canvas can give a close match. Surviving edges alone cannot tell us what a painter intended."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/western-painting-catalogues-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Paintings within 1% of the golden ratio"
    mark: [1, 2]
    rows:
      - "All paintings"
      - "All paintings, adjusted for nearby shapes"
      - "22,107 French records initially missed"
      - "1600 to 1799 CE"
      - "1600 to 1799 CE, each size once per painter"
    series:
      - label: "Found"
        values: [1024, 1024, 330, 241, 201]
      - label: "Expected by chance"
        values: [1101, 1003, 363, 220, 190]
  table:
    columns:
    - "Catalogue sample"
    - "Observed matches"
    - "Expected by chance"
    rows:
    - - "All paintings"
      - "1,024"
      - "1,101 ± 33"
    - - "All paintings, adjusted for nearby shapes"
      - "1,024"
      - "About 1,003"
    - - "22,107 French records initially missed"
      - "330"
      - "363 ± 17"
    - - "1600 to 1799 CE"
      - "241"
      - "220 ± 15"
    - - "1600 to 1799 CE, each size once per painter"
      - "201"
      - "190 ± 13"
    mark:
    - 1
    - 2
    caption: "Matches fall within 1% of the golden ratio. The ± figures give one standard deviation, a measure of how much counts varied across shuffles. The adjustment and the count of distinct sizes came later. The French records and period samples are part of the total."
reproduce:
  command: null
  files:
    - path: findings/code/western-painting-catalogues-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Museum data used on 2026-12-23 included the Metropolitan Museum of Art Open Access catalogue, National Gallery of Art (Washington) open data, Art Institute of Chicago collection data, Cleveland Museum of Art Open Access data, Tate artwork data (2014 release), Museum of Modern Art (MoMA) collection data and the French Ministry of Culture's Collections des musées de France, base Joconde."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Museum data used on 2026-12-23 included the Metropolitan Museum of Art Open Access catalogue, National Gallery of Art (Washington) open data, Art Institute of Chicago collection data, Cleveland Museum of Art Open Access data, Tate artwork data (2014 release), Museum of Modern Art (MoMA) collection data and the French Ministry of Culture's Collections des musées de France, base Joconde."
  release: ""
  license: "The Metropolitan Museum of Art, National Gallery of Art (Washington) and Cleveland Museum of Art datasets are CC0. Joconde uses Licence Ouverte 2.0. Art Institute of Chicago (licence not recorded in our notes). Tate (licence not recorded in our notes). MoMA (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Olariu (1999), study of painting proportions, arXiv physics/9908036"
  - "Trott (18 November 2015), Wolfram blog comparison of collections, including an account of Fechner's 1876 gallery measurements"
  - "Jensen (2015), study of painting proportions, DOI 10.1007/978-3-319-18836-2_16"
  - "Dang (2015), study of French commercial canvas sizes, arXiv 1508.00718"
  - "Wikipedia, Section d'Or, an overview of the painters and claims about golden proportions"
  - "Larousse, Paul Sérusier, a biographical entry on his interest in the golden ratio"
  - "Fischler, a history of the golden number in France, which could not be accessed"
  result: "Fechner, Olariu, Trott and Jensen had already found that the typical painting was far from golden. Jensen came closest by showing that paintings became less common as ratios increased through the golden ratio. The brief search found no earlier upper limit on a small minority of deliberate choices. Fischler's history of the golden number in France was inaccessible. The National Portrait Gallery page was inaccessible, so the British size check relied on search excerpts and museum records. We have not contacted the authors of the cited studies or catalogues."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

A golden rectangle has a long side about 1.618 times the length of its short side. The outer dimensions of 71,215 paintings showed no clear preference for this shape.

## Introduction

Reynolds used a canvas about 94 by 58 inches for a portrait. Turner used much the same size sideways for a landscape.

Earlier studies found that the typical painting was far from golden. Could a small group of painters still have chosen that shape often enough to leave a cluster of extra matches? We have not contacted the authors of those studies.

## Methods

Before comparing ratios, we defined a match as a long-to-short side ratio within 1% of the golden ratio. AI read the catalogue records and supporting texts. No specialist checked that reading.

Our main control was to shuffle side lengths. We kept each long side and drew a short side at random from paintings in the same collection and period with a similar long side. This kept popular lengths common while breaking up the original pairs. We also planted golden rectangles in shuffled samples to test how often we could detect them.

## Results

We counted 1,024 matches across seven collections. Shuffling gave about 1,101 on average. We initially missed 22,107 French records because they listed sizes differently. Checked separately, they yielded 330 matches against 363 expected.

For 1600 to 1799 CE, we counted 241 against 220 expected. The golden ratio ranked in the top 5% by percentage above chance, meeting our preset cutoff. Twelve matches belonged to one set by van der Meulen for Louis XIV, all listed at 321 by 517 centimetres. Counting each size once per painter left 201 against 190 expected.

The test detected the extra matches in 98% of trials when we planted 1 in 200 and 62% at 1 in 400. It gave no false alarms in 40 trials without planted matches. A rare preference could therefore escape detection.

## Discussion

Two checks came after we saw the results. We counted repeated sizes once per painter and used nearby shapes to adjust the overall expectation to about 1,003. Counting uncertainty alone allowed about 1 deliberate choice in 900 paintings. Other ratios varied about twice as much as expected, so we roughly doubled that upper limit to about 1 in 400. The share could be zero.

French museums hold three quarters of the sample. Museums measure differently, and some canvases were cut down. The test says nothing about lines inside a picture.

Paul Sérusier had no matches among 15 paintings before 1896 and four among 19 after. We chose that cutoff after seeing the dates. Two matches form a pair. The key check is whether Guicheteau's full catalogue shows more matches outside standard sizes after Sérusier's visits to Beuron.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/golden-ratio/>.
