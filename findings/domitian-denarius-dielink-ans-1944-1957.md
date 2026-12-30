---
id: domitian-denarius-dielink-ans-1944-1957
name: "Domitian denarii ANS 1944.100.42498 and 1957.172.1600"
short_description: "Two Roman denarii from 92 CE show a close portrait match and a less certain match on the Minerva side"
claim: "The two ANS denarii show strong evidence for a shared obverse die and a possible shared reverse die. No explicit die link was found in the records checked."
claim_type: new discovery
kind: same-maker
topic: craft
subjects:
  - Denarii
  - Coins (money)
  - Silver (metal)
categories:
  - fragment-matching
  - material-analysis
status: candidate
vouched_by: null
location: none
provenance: documented
provenance_note: "The American Numismatic Society in New York holds both coins. A entered through the Edward T. Newell bequest on July 15, 1944 and B through the Hoyt Miller bequest on December 1, 1957. Neither record gives an ancient findspot."
human_remains: false
exposes_living_people: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-30"
viewer: figure
images:
  figures:
    - label: "A obverse"
      detail: "ANS 1944.100.42498, 3.64 g"
      src: findings/assets/domitian-denarius-dielink-ans-1944-1957/coin_a.webp
      large: findings/assets/domitian-denarius-dielink-ans-1944-1957/coin_a-large.webp
    - label: "B obverse"
      detail: "ANS 1957.172.1600, 3.40 g"
      src: findings/assets/domitian-denarius-dielink-ans-1944-1957/coin_b.webp
      large: findings/assets/domitian-denarius-dielink-ans-1944-1957/coin_b-large.webp
    - label: "A reverse"
      detail: "ANS 1944.100.42498, Minerva"
      src: findings/assets/domitian-denarius-dielink-ans-1944-1957/reverse_a.webp
      large: findings/assets/domitian-denarius-dielink-ans-1944-1957/reverse_a-large.webp
    - label: "B reverse"
      detail: "ANS 1957.172.1600, Minerva"
      src: findings/assets/domitian-denarius-dielink-ans-1944-1957/reverse_b.webp
      large: findings/assets/domitian-denarius-dielink-ans-1944-1957/reverse_b-large.webp
    - label: "Whitened difference overlay"
      detail: "Obverses only, with rim differences suppressed"
      src: findings/assets/domitian-denarius-dielink-ans-1944-1957/difference.webp
  figure_caption: "American Numismatic Society photographs, Public Domain Mark. The aligned views use local contrast adjustment and a common tint. The obverse overlay blends A with the stretched absolute Fourier-whitened difference inside a tapered overlap. Its brightness has no statistical calibration."
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
  - "ANS 1944.100.42498"
  - "ANS 1957.172.1600"
  - "RIC II.1(2) Domitian 728"
  - "BMC Domitian 187"
summary_rows:
  - label: "Obverse"
    value: "Strong candidate"
    dim: "Portrait, wreath, ribbon and lettering"
  - label: "Reverse"
    value: "Possible link"
    dim: "Wear and glare obscure fine detail"
  - label: "Catalog weights"
    value: "3.64 g and 3.40 g"
    dim: "Different rims and wear"
viewer_data:
  highlights:
    - label: "Wreath and forehead curl"
      boxes:
        A obverse: [[30,10,34,23]]
        B obverse: [[30,10,34,23]]
        Whitened difference overlay: [[30,10,34,23]]
      note: "Compare the contours of the paired leaf lobes and the small curl at the front of the wreath."
    - label: "Ear, knot and ribbon ends"
      boxes:
        A obverse: [[21,30,31,28],[18,51,16,27]]
        B obverse: [[21,30,31,28],[18,51,16,27]]
        Whitened difference overlay: [[21,30,31,28],[18,51,16,27]]
      note: "Follow the notch in the ear back to the knot, then compare the bends of the two trailing ties."
    - label: "Profile and base of the bust"
      boxes:
        A obverse: [[52,23,23,37],[26,76,43,14]]
        B obverse: [[52,23,23,37],[26,76,43,14]]
        Whitened difference overlay: [[52,23,23,37],[26,76,43,14]]
      note: "The narrow nose, lip contours and sloping cut at the base of the neck occupy similar positions."
    - label: "Spacing near GERM and TR P"
      boxes:
        A obverse: [[60,6,32,31],[63,55,32,35]]
        B obverse: [[60,6,32,31],[63,55,32,35]]
        Whitened difference overlay: [[60,6,32,31],[63,55,32,35]]
      note: "Compare the tilt and spacing on the photographs. Much of the lettering lies outside the scored region and the overlay fades near the edge."
    - label: "Differences in the coin blanks"
      boxes:
        A obverse: [[6,64,27,25],[87,55,11,14]]
        B obverse: [[6,64,27,25],[87,55,11,14]]
      note: "A has a small spur at the right edge. Compare the lower left outline with B's rounder rim. Different blanks alone cannot authenticate the strikes."
      doubtful: true
    - label: "Minerva’s helmet and raised spear"
      boxes:
        A reverse: [[40,8,26,32],[21,13,29,32]]
        B reverse: [[40,8,26,32],[21,13,29,32]]
      note: "Trace the crest below XVI and the angle of the spear and arm below COS. Glare on A limits the comparison."
    - label: "Shield arcs, skirt folds and feet"
      boxes:
        A reverse: [[55,33,24,29],[37,55,29,37]]
        B reverse: [[55,33,24,29],[37,55,29,37]]
      note: "The double curve of the shield and the skirt folds look similar. The ground line is clearer on B."
    - label: "Three Ps on the reverse"
      boxes:
        A reverse: [[76,53,19,29]]
        B reverse: [[76,53,19,29]]
      note: "Look at the unequal gaps on the lower right rim. Wear makes the letter shapes harder to compare."
      doubtful: true
reproduce:
  command: "python3 findings/code/domitian-denarius-dielink-ans-1944-1957/verify_dielink_summary.py"
  files:
    - path: findings/code/domitian-denarius-dielink-ans-1944-1957/comparison.json
      label: "Image links, transforms, sector scores, exclusions and recovery summary"
    - path: findings/code/domitian-denarius-dielink-ans-1944-1957/obverse_comparisons.csv
      label: "All 100 exploratory obverse comparisons with accession numbers"
    - path: findings/code/domitian-denarius-dielink-ans-1944-1957/verify_dielink_summary.py
      label: "Measure the attached plates and check the archived search summaries"
  data_inputs: "Python 3 with NumPy, SciPy and Pillow. The default reads the attached files. For the original pair scores, save screen_url and plate_url JPEGs as <accession>_<side>.jpg in separate folders and add --screen-dir and --plate-dir with those folders. The wider search and synthetic trials are summarized from stored results."
credit:
  observed_by: "American Numismatic Society, MANTIS collection photographs and records"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  source: "American Numismatic Society, MANTIS and OCRE, accessed 2026-12-30"
  release: ""
  license: "Public Domain Mark on each submitted specimen’s photographs. Open Database License (ODbL) for catalog metadata."
  usage_rules: "Credit the American Numismatic Society and retain the catalog attribution and license."
known_check:
  date: "2026-12-30"
  sources:
    - "ANS MANTIS 1944.100.42498 and 1957.172.1600, OCRE RIC II.1² 728 and BMC 187"
    - "Nomisma type assignments and direct and face-to-die annotations in the graphs checked"
    - "Accession, alias and die-link searches in English, German, French and Italian"
    - "Bibliographic records for Carradice (1983) and Carradice and Buttrey (2007)"
    - "Wider screening context only, PELLA Price 79, 1355 and 1932"
  result: "No explicit link found in the catalog records checked. Nomisma returned type assignments but no direct or face-to-die link in the tested queries. Die coverage is incomplete. OpenAlex was unavailable during review. Printed plates, specialist files and private annotations remain incompletely checked. Priority remains open."
reported_to: "not yet"
---

## Plain-language summary

A die is the engraved tool that stamps a coin. Two silver denarii of Domitian share small details in the emperor’s portrait that suggest the same tool struck both fronts. The evidence for a common tool on the back is weaker.

## Introduction

The American Numismatic Society received [A](https://numismatics.org/collection/1944.100.42498) through the [Newell bequest](https://numismatics.org/lot/1944.100.rdf) and [B](https://numismatics.org/collection/1957.172.1600) through the [Hoyt Miller bequest](https://numismatics.org/lot/1957.172.rdf). Both belong to [RIC II.1² 728](https://numismatics.org/ocre/id/ric.2_1%282%29.dom.728.xml), Rome, 92 CE. That type already predicts a laurel portrait and advancing Minerva. The comparison turns on finer details.

## Methods

An exploratory screen used accession prefixes to select 1,588 records, including 900 Republican denarii, 499 early Imperial denarii and 189 Alexander issues. Prefixes can misdate acquisitions. The two submitted coins were checked individually for provenance and image rights.

The search compared 1,260,078 pairs on each face across 128 angular shifts, or 2,520,156 pair-side comparisons. It ranked circular patterns of contrast and gradients, then refined rotation, scale and translation for selected pairs. Normalized cross-correlation (NCC) measures how closely brightness variations agree. The screen used locally normalized detail between radii 10 and 96 on a 256-pixel grid. The rim needs visual inspection.

## Results

The front shows corresponding leaf lobes, ear notch, angled ribbons and tilted letters. On the back, compare the crest below XVI, spear below COS, shield arcs and feet. Glare and wear obscure detail on A.

| Comparison | Obverse | Reverse |
|---|---:|---:|
| Screen NCC | 0.82 | 0.64 |
| Weakest of eight sectors | 0.70 | 0.48 |
| Plate NCC | 0.74 | 0.56 |

All eight sectors exceeded 0.35 on each face. Processing larger photographs on an 800-pixel grid and rescoring a central disk at 256 pixels lowered both scores. These are repeat measurements of selected images. The script also measures the compressed display plates separately.

Among 60 obverse pairs drawn from adjacent records grouped by shortened title and lot, median NCC was 0.335, the 90th percentile was 0.473 and the maximum was 0.688. Two passed all eight sectors. Records overlap and die identities are unknown. Among 40 Greek–Roman comparisons, the median was 0.175 and maximum 0.250. None passed all eight. The search recovered only 9 of 25 rotated, relit, tinted and noisy obverses at rank one and the same 9 within five. These tests cannot estimate a search-wide or reverse false-positive rate.

## Discussion

Two higher-scoring obverse pairs showed repeated marks on both faces and were excluded as possible repeated specimens. Here, different rims, wear and weights favor two objects. A specialist would need to examine edges, fabric, seams and repeated defects to evaluate casting or transfer dies. The proposed link awaits that review and a fuller literature check.
