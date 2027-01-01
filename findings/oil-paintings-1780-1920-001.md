---
id: "oil-paintings-1780-1920-001"
name: "Oil paintings, 1780–1920 CE (The Met, National Gallery of Art, Art Institute of Chicago and Cleveland Museum of Art)"
batch_count: null
short_description: "Paintings flagged for dusk or dawn showed nearly as much extra red outside the sky as in the low sky"
claim: "Among 412 paintings, the 19 flagged by title for dusk or dawn had higher red-to-green ratios than the same painters’ other works (+9.1% in the low sky, +8.8% elsewhere). The remaining difference (+0.3%, shuffle p = 0.46) failed our planned check, so we did not test these paintings against eruption dates."
claim_type: "null-result"
kind: "null-result"
topic: "craft"
subjects:
- "Oil paintings (visual works)"
- "Modern (generic time frame)"
- "Digital images"
- "English (language)"
categories:
- "manuscript-imaging"
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We compared colour measurements across digital images from four museum collections. We used published catalogue records to select the sample."
human_remains: false
exposes_living_people: false
tested_on: "No paintings or titles were held out for a separate test."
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
- "The Met object ID 11325"
- "National Gallery of Art object ID 231681"
summary_rows:
- label: "Sample"
  value: "412 of 1,486 oil paintings with available images qualified for comparison."
- label: "Title search"
  value: "19 matches for words suggesting dusk or dawn, including an accidental match."
- label: "Extra red"
  value: "The red-to-green ratio was 9.1% higher in the low sky and 8.8% higher elsewhere."
- label: "Main weakness"
  value: "Painters may have carried evening light across the whole scene, including the areas used for comparison."
- label: "Eruption dates"
  value: "The difference left after accounting for the rest of the picture was small (+0.3%, p = 0.46). We stopped before testing eruption dates."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/oil-paintings-1780-1920-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Change in red-to-green ratio (%)"
    unit: "%"
    mark: [3]
    rows:
      - "Lowest quarter of the sky"
      - "Outside the sky (control)"
      - "Low sky relative to control"
    series:
      - label: "Change"
        values: [9.1, 8.8, 0.3]
  table:
    columns:
    - "Part of the picture"
    - "Change in red-to-green ratio"
    - "Title shuffle (p)"
    rows:
    - - "Lowest quarter of the sky"
      - "+9.1%"
      - "0.001"
    - - "Outside the sky (control)"
      - "+8.8%"
      - "0.00999"
    - - "Low sky relative to control"
      - "+0.3%"
      - "0.46"
    mark:
    - 2
    - 3
    caption: "Of 412 paintings, 19 matched the title search for dusk or dawn. We compared them with other works by the same painters. Each p value estimates how often shuffling titles within each painter’s work would give a result at least as large."
reproduce:
  command: null
  files:
    - path: findings/code/oil-paintings-1780-1920-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "We used catalogue records and images from The Metropolitan Museum of Art, the National Gallery of Art in Washington, the Art Institute of Chicago and the Cleveland Museum of Art. We collected the images on 2026-12-23. The separate analysis used colour, year and sun angle from Table B1 in Zerefos and colleagues (2007), DOI 10.5194/acp-7-4027-2007."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We used catalogue records and images from The Metropolitan Museum of Art, the National Gallery of Art in Washington, the Art Institute of Chicago and the Cleveland Museum of Art. We collected the images on 2026-12-23. The separate analysis used colour, year and sun angle from Table B1 in Zerefos and colleagues (2007), DOI 10.5194/acp-7-4027-2007."
  release: ""
  license: "The notes list the images as public domain or CC0. They list CC0 for catalogue records from The Met and the Cleveland Museum of Art. The National Gallery of Art records are listed as open data (licence not recorded in our notes). For Art Institute of Chicago records, the licence is not recorded in our notes. The 2007 paper containing Table B1 states a Creative Commons licence without specifying the version."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "C. S. Zerefos and colleagues (2007), Atmospheric effects of volcanic eruptions as seen by famous artists and depicted in their paintings. Parts of the paper and Table B1 were read."
  - "C. S. Zerefos and colleagues (2014), Further evidence of important environmental information content in red-to-green ratios as depicted in paintings by great masters. Parts of the paper were read. DOI 10.5194/acp-14-2987-2014."
  - "Albright and Huybers (2023), study of air pollution and contrast in paintings by Turner and Monet. We read only search summaries."
  - "Marmor, response on artistic style in paintings by Turner and Monet. We read only search summaries."
  result: "The closest work was by Zerefos and colleagues. They linked the red-to-green ratio near painted horizons to volcanic haze. We could read 300 rows of their 2007 table. Only 13 painters had works both inside and outside the eruption periods. We counted the eruption year and the next three years, using midpoints for date ranges. After allowing for painter and sun position, the ratio was 8.8% higher in those periods. Shuffling colours within painters matched or beat that result about once in 1,000 tries. Shifting all eruption dates together did so in 4 of 112 trials (3.6%). This missed our requirement of under 1% on both tests. We could not tell whether dates were hidden during selection and measurement. The authors may have had reasons for their choices that we cannot see. We have not contacted them. We saw only search summaries of the work on smoke and style. The notes do not document a wider search for studies comparing the sky with the rest of a painting. They do not list search languages."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In paintings flagged by title for dusk or dawn, we found nearly as much extra red outside the sky as in the low sky. We could not isolate a change specific to the sky, so we stopped before comparing these paintings with eruption dates.

## Introduction

In John Frederick Kensett’s *Sunset on the Sea*, the sky glows orange near the horizon. Flecks of gold catch the same light on the water. That reflection matters if we want to use painted sunsets to study the air.

Particles from volcanic eruptions scatter sunlight and can make sunsets unusually vivid. Zerefos and colleagues linked the colour of painted horizons to volcanic haze. But varnish or photography can give a whole picture a warm tint. Could we pick out the colour of an ordinary sunset against that background?

## Methods

We selected oils from four museum catalogues without looking at the pictures. Each record gave a single year between 1780 and 1920 CE. We obtained 1,486 images. An AI model marked the sky. We checked 24 outlines by eye and judged 23 correct. Before seeing any colour results, we added filters for black-and-white photos and plain borders mistaken for sky.

We required enough sky and another qualifying work by the same painter. We searched titles for words such as “sunset”, “twilight” and “sunrise”. We compared works by the same painter, allowing for museum and year.

We measured the ratio of red to green in the lowest quarter of the sky. Our main control was the rest of the picture. We shuffled titles among each painter’s works. The p value estimates how often a shuffle would match or exceed the observed difference. We required p below 0.01 both for extra red in the low sky and for the difference left after accounting for the control.

## Results

Of 412 qualifying paintings, 19 matched the title search. The red-to-green ratio was 9.1% higher in the low sky (p = 0.001) and 8.8% higher elsewhere (p just below 0.01). Only +0.3% remained after accounting for the control (p = 0.46). The method failed its check.

## Discussion

We kept an accidental match. The search found “evening” inside “Scheveningen” in *Low Tide at Scheveningen*. A painter might also spread evening light across water or land. Using those colours as a reference could hide the effect we sought.

An AI read the notes and quoted titles. No specialist checked that reading. In our separate analysis of the 2007 table, we split the sample by sun height after seeing the results.

We could repeat the comparison using cleaned paintings photographed alongside a colour chart. The chart would give us a reference even when the artist painted the whole scene in warm light.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/painted-skies/>.
