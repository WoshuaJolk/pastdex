---
id: example-finding-001    # Must match the filename. No place names if the location is withheld
name: "Example 1234"       # What the object is called: its museum number, shelfmark or usual name (e.g. "BM 12345"). Not a description
batch_count: null          # Optional integer >= 2 for catalog/batch submissions
short_description: "Plain-English one-liner, shown as the headline (e.g. 'Two halves of one clay tablet, held in different museums')"
claim: One-sentence statement of the finding
claim_type: new discovery  # e.g. new discovery, new reading, correction, rediscovery, confirmation, null-result
kind: unknown              # Pick one from "Which one fits your find" in report-past-discovery.md: new-reading, document-match, re-dating...
topic: lives               # What it teaches us about people: language | ideas | power | trade | craft | lives
                           # (see scripts/topics.json)
subjects:                  # 1-5 Getty AAT terms, spelled as in scripts/subject_terms.json: the culture or period, the
  - Inscriptions           # script or language, and the type of object, such as Old Babylonian, Cuneiform, Ostraka
categories:                # How it was found. 1-3 values, main one first (see scripts/categories.json)
  - text-analysis
status: candidate          # candidate | multi-source | expert-reviewed | source-confirmed | ground-confirmed
vouched_by: null           # Required for expert-reviewed, ground-confirmed and source-confirmed: name, role and date
# withdrawn: true          # Optional: set only if withdrawing a previously published entry

# none:     the find is not about a place, or its object is already in a known collection: a decipherment, a word origin,
#           a join between museum tablets, a corrected date.
# withheld: no coordinates anywhere in the entry, its files, or its git history.
#           Required for unrecorded objects, inscriptions in the field, and clues to an unrecorded site, burial, wreck or hoard. Use it when unsure.
#           The full list is in section 0 of report-past-discovery.md.
# public:   exact coordinates are published below. Only if an official or scholarly source already gives the exact spot
location: withheld
region: null               # Required if withheld: a country or broad region
# country: null            # Optional if withheld: shades the country on the globe. Names are in scripts/countries.json
# location_reason: ""      # Needed if a public or none entry mentions a tomb, temple or similar: why nothing needs protecting
# location_commitment: ""  # Optional if withheld: hash from scripts/commit_location.py, to prove later that you knew the place

# Where the object came from. Required
# documented: it has a known history since 1970 or earlier, or comes from a recorded, legal excavation
# gap:        part of its history is missing. No pictures, inventory numbers, owner's name or sale details anywhere in the entry
# no-object:  the claim is not about an object, such as a word origin or an event
provenance: null
provenance_note: ""        # documented: who holds it, since when, where it was found. gap: what is missing

human_remains: null        # Required. true if the claim uses human remains or ancient DNA. Then no pictures, and
                           # community_contact must name who you consulted, what they said and the date
# human_remains_note: ""   # Needed if the entry mentions remains but does not use them: why
# community_contact: ""    # e.g. "Name of the community or authority, agreed to publication, YYYY-MM-DD"

# Required. Set to false only after checking that the entry does not accuse or give private facts about anyone who could still
# be alive (born in the last 110 years, if you do not know). Researchers you cite and people who agreed to be named are fine
exposes_living_people: null

# tested_on: ""            # Required for scripts and decipherments: the texts you kept aside to test the claim, and how many of
                           # them it explained, e.g. "14 tablets kept aside, 9 explained". If you claim no reading, say so

# For co-authors, include each GitHub handle inline so every author gets credit:
#   discoverer: "Alice Smith (@alice), Bob Jones (@bob)"
discoverer: "Your Name (@github-handle)"
discovered_date: "YYYY-MM-DD"

# Main panel (the cutout goes beside it):
#   (To make the graphic, copy a recipe from "Make the graphic" in report-past-discovery.md)
#   comparison       -> named things on one scale, such as found next to expected (run scripts/compare.py, which fills it in)
#   figure           -> a photo or drawing of a text or object, a sign chart, a family tree (images.figure)
#   data-plot        -> graph of measured data: sign counts, dates, an elevation profile (run scripts/chart.py, which fills in viewer_data.plot for you)
#   before-after     -> two images of the same thing, such as normal light and infrared (images.before and images.after)
#   satellite-cutout -> image only (images.cutout, or coords if the location is public)
#   table            -> rows of text, when there is no picture and nothing to measure (viewer_data.table)
#   earth-map        -> footprints and points on a world map (viewer_data.earth_map, public locations only)
#   sketch           -> illustration drawn by the site (withheld locations only, see `sketch` below)
# Withheld locations can use data-plot or sketch. With data-plot, a sketch is shown beside the chart
viewer: data-plot

# Optional images, <= 150 KB each, under findings/assets/<id>/ (512x512 WebP q=82 works well)
# If the location is withheld: no pictures at all. Leave these null and use `sketch` below
images:
  cutout: null             # e.g. "findings/assets/example-finding-001/cutout.webp"
  cutout_label: null       # e.g. "Front of the tablet, British Museum, CC BY 4.0"
  # cutouts:               # Optional sequence
  #   - src: "findings/assets/example-finding-001/epoch1.webp"
  #     label: "Front"
  before: null
  before_label: null
  after: null
  after_label: null
  width_m: null            # Ground width of the cutout in metres, for pictures of a site
  figure: null
  figure_caption: null
  # No writing on pictures: the site draws the labels
  # figures:               # Instead of `figure`, for 2 to 8 pictures. Two sit side by side, more get tabs
  #   - label: "Front"                        # what it is, in plain words
  #     detail: "BM 12345, about 1750 BCE"    # museum number and date
  #     src: "findings/assets/example-finding-001/front.webp"
  #     large: "findings/assets/example-finding-001/front-large.webp"   # optional
  # figure_large: null     # Optional sharper copy of the figure for zooming into highlights, <= 500 KB, name ends in -large.webp

# Withheld locations only: the site draws an illustration from these rounded facts.
# Make it with `python3 scripts/protect.py sketch --help`. Shapes and settings are in scripts/sketch.json
# sketch:
#   shape: ring
#   size_m: 70
#   height_m: 0.5
#   setting: forest
# evidence_commitment: []  # Optional: fingerprints of private files, from `python3 scripts/protect.py seal`

# Public locations only (WGS84). Leave every value null if the location is withheld
coords:
  lat_deg: null            # -90..+90
  lon_deg: null            # -180..+180
  uncertainty_m: null

observed_dates: []         # Dates the source data was collected, e.g. ["2019-06-01", "2025-06-03"]

# Museum numbers, shelfmarks, corpus numbers and other names (list of strings OR any key: value map).
# The checker uses these to find duplicates and published papers
identifiers: []

# Optional: compact key/value rows shown on the card
summary_rows: []
#  - label: "Held by"
#    value: "Name of the museum, inventory number"
#  - label: "Date of the text"
#    value: "about 1750 BCE"
#    dim: "±50 years"

# Optional: structured viewer payload (fields per viewer are in report-past-discovery.md)
viewer_data: {}
#  highlights:             # Optional with `viewer: figure`: hovering a label lights up its boxes, clicking zooms in
#    - label: "Same name, line 3"
#      note: "Shown when zoomed in"            # optional, as is `doubtful: true`
#      boxes: [[8, 20, 30, 5], [60, 41, 25, 4]]   # [left, top, width, height] in percent of the picture

# Optional: scripts and derived tables under findings/code/<id>/, <= 500 KB each (no GeoTIFF, LAS or NetCDF)
reproduce:
  command: null            # e.g. "python3 findings/code/example-finding-001/analyze.py"
  files: []
  #  - path: findings/code/example-finding-001/analyze.py
  #    label: Main calculation and control checks
  repo: null               # Optional external repo URL pinned to a commit/tag
  data_inputs: null        # Public corpus, version and query for large raw inputs

credit:
  observed_by: ""
  measured_by: ""
  found_by: ""

data:
  source: ""               # e.g. "CDLI transliterations, 2026-11-01"
  release: ""
  license: ""              # License of the source texts, data and images
  usage_rules: ""

known_check:
  date: "YYYY-MM-DD"
  sources: []
  result: ""

reported_to: "not yet"     # Authority or expert, and the date it was sent (YYYY-MM-DD). Required if withheld. Only after the report is sent
community_contact: null    # Speakers, or the Indigenous or local community consulted, if relevant
---

## Plain-language summary
2 sentences: what was found and why it matters to a curious non-specialist.

## Introduction
1-2 sentences: the question, the background a newcomer needs, and where the object or text came from.

## Methods
2-3 sentences: the texts, objects or data, the main steps, and the main control check.

## Results
2-3 sentences (plus an optional compact table): what you observed, with counts and uncertainties, kept apart from what you infer.

## Discussion
2-3 sentences: caveats, other explanations, anything left out, and the one check that would settle it.
