---
id: page-faden-boston-siege-1775-001
name: "The Page manuscript and Faden engraving of Boston’s 1775 defenses"
short_description: "The printed plan adds a wharf outline and battery label at Windmill Point and revises Boston’s church key"
claim: "Comparing the Page-attributed manuscript with the plan published for William Faden on October 1, 1777 reveals a new wharf outline and battery label at Windmill Point, revised Boston Neck lettering and several civic corrections. Pelham’s plan also marks a battery near the point, leaving the source of the edits open."
claim_type: "new observation"
kind: document-match
topic: power
subjects:
  - Military maps
  - Manuscript maps
  - Copper engravings (visual works)
  - Sieges
  - American (North American)
categories:
  - historical-maps
  - manuscript-imaging
status: candidate
vouched_by: null
location: none
location_reason: "The observations concern the ink and lettering on two cataloged sheets in a public collection."
region: null
provenance: documented
provenance_note: "Library of Congress, Geography and Map Division, Washington, D.C. Catalog entries 933 and 934 carry call numbers G3764.B6S3 1777 .P3 and .P31. Pelham’s contextual plan is entry 935, G3764.B6S3 1777 .P4."
human_remains: false
exposes_living_people: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"
viewer: figure
images:
  figures:
    - label: "Manuscript"
      detail: "Attributed to Thomas Hyde Page, 1777? (933)"
      src: findings/assets/page-faden-boston-siege-1775-001/manuscript.webp
      large: findings/assets/page-faden-boston-siege-1775-001/manuscript-large.webp
    - label: "Engraving"
      detail: "Published for William Faden, October 1, 1777 (934)"
      src: findings/assets/page-faden-boston-siege-1775-001/engraving.webp
      large: findings/assets/page-faden-boston-siege-1775-001/engraving-large.webp
  figure_caption: "Library of Congress, Geography and Map Division, public domain. The engraving was warped to the manuscript using 94 screened points. Both views share a crop. The highlights give context beyond the original measurement windows."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
  - "Library of Congress gm71000621"
  - "Library of Congress gm71000620"
  - "Library of Congress gm71000619"
  - "G3764.B6S3 1777 .P3"
  - "G3764.B6S3 1777 .P31"
  - "G3764.B6S3 1777 .P4"
summary_rows:
  - label: "Windmill Point"
    value: "Wharf projection and battery label in the print"
  - label: "Boston Neck"
    value: "Letters g and k disappear from the right bastion"
  - label: "Visual review"
    value: "19 of 22 windows show no clear change in military geometry"
  - label: "Town key"
    value: "N and O reversed in the key, Q added"
  - label: "Specialist review"
    value: "Pending"
viewer_data:
  highlights:
    - label: "Windmill Point and Hatchs Wharf"
      boxes:
        Manuscript: [[57.5,65.2,13.0,6.1]]
        Engraving: [[57.5,65.2,13.0,6.1]]
      note: "Both show nearby wharves. Only the print shows this heavy-edged projection, Hatchs Wharf and the words Windmill Point & Battery. The drawing leaves the boundary between wharf and battery unclear."
    - label: "Boston Neck bastion and fortification key"
      boxes:
        Manuscript: [[1.3,84.2,11.4,7.3],[30.3,86.9,16.9,7.5]]
        Engraving: [[1.3,84.2,11.4,7.3],[30.3,86.9,16.9,7.5]]
      note: "The map letters g and k disappear at the right bastion. The square magazine symbol persists. Both keys retain g and kk. Compare the western shading, obstacle marks and wording for wolf pits."
    - label: "West Meeting House"
      boxes:
        Manuscript: [[42.5,29.1,6.0,4.0]]
        Engraving: [[42.5,29.1,6.0,4.0]]
      note: "The print places a building footprint and Q in a block left vacant on the manuscript. Look for the matching entry at the end of the town key."
    - label: "Tea Wharf and Minot’s T."
      boxes:
        Manuscript: [[77.3,40.2,11.8,4.4]]
        Engraving: [[77.3,40.2,11.8,4.4]]
      note: "The projecting wharf keeps much the same outline. Tea Wharf becomes Minot’s T."
    - label: "Fox Hill beside the Island"
      boxes:
        Manuscript: [[20.4,52.4,8.0,5.0]]
        Engraving: [[20.4,52.4,8.0,5.0]]
      note: "The pentagonal redoubt persists. The print adds Fox Hill beside the Island."
    - label: "Town key entries N through Q"
      boxes:
        Manuscript: [[63.7,93.6,16.3,5.5]]
        Engraving: [[63.7,93.6,16.3,5.5]]
      note: "N and O stay in place on the map. The manuscript key gives N New South and O Trinity. The print gives N Trinity and O New South, then appends Q West Meeting."
    - label: "Copp’s Hill Battery"
      boxes:
        Manuscript: [[68.8,15.9,7.7,4.8]]
        Engraving: [[68.8,15.9,7.7,4.8]]
      note: "The battery outline and adjoining barracks correspond despite differences in the strokes offshore."
    - label: "Common shore, rejected as a change in defenses"
      boxes:
        Manuscript: [[22.8,45.6,6.6,4.0]]
        Engraving: [[22.8,45.6,6.6,4.0]]
      note: "Parallel lines in the water make this window score higher than Windmill Point. The zigzag breastwork and square redoubt are visible on both sheets."
      doubtful: true
reproduce:
  command: "python3 findings/code/page-faden-boston-siege-1775-001/reproduce_metrics.py"
  files:
    - path: findings/code/page-faden-boston-siege-1775-001/feature_audit.csv
      label: "Visual judgments for all 22 military windows"
    - path: findings/code/page-faden-boston-siege-1775-001/landmarks.csv
      label: "94 point pairs in master pixels with sectors and split"
    - path: findings/code/page-faden-boston-siege-1775-001/window_scores.csv
      label: "Original boxes and directional and pooled distances in micrometers"
    - path: findings/code/page-faden-boston-siege-1775-001/registration_summary.json
      label: "Source links and hashes, Pelham crop, methods and original calibration totals"
    - path: findings/code/page-faden-boston-siege-1775-001/reproduce_metrics.py
      label: "Refit the alignment, test overlap and recompute paired comparisons"
  data_inputs: "Python 3 with NumPy. The script starts from the screened ties and stored ink-distance measurements. The source manifest identifies the three Library of Congress masters and pixel bounds. It preserves aggregate calibration results only."
credit:
  observed_by: "Manuscript attributed to Thomas Hyde Page, print published for William Faden, contextual plan by Henry Pelham engraved by Francis Jukes. Library of Congress, Geography and Map Division."
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  source: "Library of Congress, Geography and Map Division, gm71000621, gm71000620 and gm71000619, accessed 2026-12-30"
  release: ""
  license: "Public domain. No restrictive rights advisory in the three Library of Congress records."
  usage_rules: "Credit the Library of Congress, Geography and Map Division."
known_check:
  date: "2026-12-30"
  sources:
    - "Library of Congress records gm71000621, gm71000620 and gm71000619, including manuscript annotations"
    - "The Memorial History of Boston, vol. III, original drawing in the Faden collection"
    - "Boston Rare Maps, https://bostonraremaps.com/inventory/a-fine-and-important-plan-of-occupied-boston/"
    - "Leventhal Map & Education Center, https://www.leventhalmap.org/digital-exhibitions/we-are-one/"
    - "Encyclopedia Virginia, https://encyclopediavirginia.org/4702hpr-66c692627255665/"
  result: "English-language references already connect the manuscript and print. No quantitative window-by-window inventory surfaced in those sources. OpenAlex was unavailable during review. Specialist literature and archival proofs remain incompletely checked."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

At Windmill Point the manuscript names the point and shows nearby wharves. The printed plan adds a projecting outline, the name *Hatchs Wharf* and the words *Windmill Point & Battery*. The print records a change in depiction. It cannot tell us when a battery was built or where its footprint ended.

## Introduction

The Library of Congress tentatively dates the [manuscript attributed to Thomas Hyde Page](https://www.loc.gov/item/gm71000621/) to 1777. An unidentified hand names William Faden as publisher. The [engraving](https://www.loc.gov/item/gm71000620/) appeared for Faden on October 1, 1777. Both sheets describe the 1775 defenses and include a post-evacuation note about Fort Hill and South Battery. The note gives no date for Windmill Point. The relationship between the sheets was [already documented](https://bostonraremaps.com/inventory/a-fine-and-important-plan-of-occupied-boston/).

## Methods

A thin-plate spline (TPS) allows the engraving to bend locally to fit the manuscript. A second, affine fit applies one transformation across the sheet. Three rounds of error filtering preceded a split of 94 points in seven sectors into 67 training and 27 held-out points. Leaving out one point at a time selected the TPS smoothing.

These errors describe the screened points only. At North Battery, the exclusion ends at pixel 3490 and the scoring window at 3500. One center falls inside at x = 3498. Five 89 × 89 pixel matching patches intersect six military windows, including Windmill Point. Fourteen centers lie in civic comparison windows. TPS root mean square error was 0.21 mm leaving out one point, 0.27 mm leaving out one sector and 0.22 mm on the split.

For each window, measure distances from ink to the nearest ink on the other sheet in both directions. Take the larger 90th percentile and subtract the paired civic value. This captures all ink, including lettering and shading.

## Results

Visual review found no clear military geometry change in 19 of 22 windows. Eleven matched, six apparent changes reflected drawing style and two labels changed over similar outlines. The other three were the Windmill Point addition and two Boston Neck revisions, one minor. At the right bastion, g and k disappear while the magazine square remains.

Eight of the 19 exceeded 0.20 mm in absolute paired difference under TPS. Across all 22, the median paired excess was +0.19 mm with TPS and +0.20 mm with the affine fit. Using pooled median distances gave zero under both. Windmill Point scored +0.98 mm with TPS. Parallel water lines at the Common produced a larger discrepancy of +1.75 mm.

The town key switches the names for N and O while the letters stay put along Summer Street. West Meeting gains a footprint and Q. Near South Battery, Rowes Wharf replaces Apthorp’s.

## Discussion

[Pelham’s plan](https://www.loc.gov/item/gm71000619/), published June 2, 1777, marks a four-gun battery near the point. It does not identify Hatchs Wharf by name. Publication order alone cannot establish copying or independent testimony.

A separate calibration used the median of window means. At the original 0.40 mm cutoff, 0 of 200 nulls triggered and 0 of 200 injected 0.75 mm shifts were recovered. The null 95th percentile was 0.1099 mm and the injection 5th percentile was 0.2336 mm. The test missed every shift. It provides no calibration for the 90th percentile comparison.
