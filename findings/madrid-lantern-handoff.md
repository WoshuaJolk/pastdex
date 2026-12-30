---
id: madrid-lantern-handoff
name: Codex Madrid I, folios 11v and 81r
short_description: One end tooth changes which pin layout passes more tests in a model of Leonardo’s drive at zero assembly error
claim: "In a candidate model with the shaft held between contacts, filling 68 of 136 positions gave 6 staggered versus 0 aligned passes at nominal settings, but 67 gave 691 versus 712. With 67 teeth, 674 of 1,681 staggered settings and no aligned settings passed all five tested pin offsets."
claim_type: "new observation"
kind: mechanical-reconstruction
topic: craft
subjects:
  - Technical drawings
  - Renaissance
  - Notebooks
categories:
  - documents
  - text-analysis
status: candidate
location: none
provenance: documented
provenance_note: The Biblioteca Nacional de España holds MSS/8937. Its manuscript department located both codices in 1965, and the library confirmed their identification in 1967. See the UNESCO history below.
human_remains: false
human_remains_note: All teeth discussed are parts of a drive wheel.
exposes_living_people: false
discoverer: Brian Jordan (@bcjordan)
discovered_date: '2026-12-30'
observed_dates: ['2026-12-30']
identifiers:
  - Biblioteca Nacional de España MSS/8937
  - Leonardo da Vinci, Codex Madrid I, 11v and 81r
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/madrid-lantern-handoff/chart.csv", "x": "spacing", "y": ["aligned", "staggered", "staggered_all", "aligned_all"]}
    mode: "scatter"
    x_label: "Tooth center spacing at handoff (pitches)"
    y_label: "Passing settings out of 1,681"
    series:
      - label: "Aligned"
        style: points
        points:
          [[0, 0], [0.5, 0], [1, 0], [1.5, 260], [2, 712], [2.5, 742], [3, 742]]
      - label: "Staggered"
        style: points
        points:
          [[0, 0], [0.5, 0], [1, 6], [1.5, 359], [2, 691], [2.5, 742], [3, 742]]
      - label: "Staggered at all five offsets"
        style: points
        points:
          [[0, 0], [0.5, 0], [1, 0], [1.5, 323], [2, 674], [2.5, 742], [3, 742]]
      - label: "Aligned at all five offsets"
        style: points
        points:
          [[0, 0], [0.5, 0], [1, 0], [1.5, 0], [2, 0], [2.5, 0], [3, 0]]
reproduce:
  command: python3 findings/code/madrid-lantern-handoff/check.py --solve
  files:
    - path: findings/code/madrid-lantern-handoff/chart.csv
      label: The numbers in the chart
    - path: findings/code/madrid-lantern-handoff/check.py
      label: Replay the model and check the chart
    - path: findings/code/madrid-lantern-handoff/reference.py
      label: Contact equations and synthetic controls
    - path: findings/code/madrid-lantern-handoff/masks.csv
      label: Pass flags by clearance, assembly offset and sector spacing
    - path: findings/code/madrid-lantern-handoff/model.md
      label: Geometry and conventions
  data_inputs: Two e-Leo plates and their Italian transcriptions guided the choice of mechanism. All dimensions in the test are hypothetical.
credit:
  observed_by: Drawings by Leonardo da Vinci. Manuscript held by Biblioteca Nacional de España. Facsimile consulted via Biblioteca Leonardiana’s e-Leo.
  measured_by: Brian Jordan with AI assistance on the reconstruction and numerical tests
  found_by: Brian Jordan with AI assistance on the model comparison
data:
  source: Codex Madrid I, MSS/8937, 11v and 81r. e-Leo book 22, sheets 2700 and 2823, from the 1974 McGraw-Hill facsimile edited by Ladislao Reti.
  release: Viewed December 30, 2026
  license: "e-Leo provides study access. No CC BY permission verified for its scans or editorial text. Original results and prose under CC BY 4.0, code under MIT."
  usage_rules: "Source links only for e-Leo images and text. See https://www.leonardodigitale.com/descrizione-del-progetto/"
known_check:
  date: '2026-12-30'
  sources:
    - Biblioteca Nacional de España and e-Leo
    - RWTH Aachen critical edition, clock index and essay on gearing
    - Rubio, Bustos, Castejón and Meneses on Madrid I mechanisms
    - Reti, The Madrid Codices (1974), and Moon, The Machines of Leonardo Da Vinci and Franz Reuleaux (2007), catalog and publisher records
    - Mario Taddei’s 11v study listing and Leonardo3’s 27v clock
  result: "The pin rule, alternating drive and clock interpretation have precedents. English, German, Italian and Spanish searches found no equivalent comparison in the material checked. The detailed Aachen folio pages, full books and automated literature lookup were unavailable for this review. Priority remains open."
reported_to: not yet
---

## Plain-language summary

Leonardo warned that a wheel could miss a pin during a change of direction. In this model, putting pins opposite gaps helped with small errors in gear position in one version, but neither layout passed every error test in the version with one more tooth.

## Introduction

On [11v, upper drawing](https://www.leonardodigitale.com/sfoglia/madrid-I/0011-v/), Leonardo places the upper pins over lower gaps. On [81r, central screw](https://www.leonardodigitale.com/sfoglia/madrid-I/0081-r/), the screw changes direction while the wheel keeps turning one way. Applying the first rule to the second sketch is a hypothesis. The [Aachen index](https://www.codex-madrid.rwth-aachen.de/katalog_e/indices/lst_titl_abc.html) suggests a striking clock. [UNESCO](https://www.unesco.org/en/articles/strange-vicissitudes-leonardos-manuscripts) documents the manuscript history. No independent check of the Italian by a specialist is documented here.

## Methods

I modeled a partly toothed wheel driving two gears at opposite sides. I assumed round tips, ten pins per gear and a sliding friction coefficient of 0.20. The partly hidden rim leaves the end count uncertain. Half a pin spacing represents the center of a gap. At each of 1,681 combinations of tooth play and radial separation, I tested both layouts as designed and with the second gear shifted by 1% and 5% of one pin spacing in each direction. A pass requires two transfers without interference and positive driving torque at pickup and during each driven stroke. The shaft stays still between contacts and returns by symmetry. Removing an interior tooth caused a missed step.

## Results

The primary test used 68 teeth in 136 positions. Six staggered settings passed at the intended offset, compared with none aligned. Neither layout passed all five offsets at any one setting. A shift to 0.55 of a pin spacing gave 19 passes. Sixteen random offsets gave 246 passes in 26,896 trials, a higher fraction than the centered layout.

Removing one end tooth reversed the nominal ranking. With 67 teeth, 691 staggered and 712 aligned settings passed. Requiring the same setting to pass all five offsets left 674 staggered and zero aligned. A pin that just grazes at exact alignment can strike from the wrong side after a shift. In the model’s sign convention, shifting the aligned pins by +1% gave zero passes and −1% gave 733.

## Discussion

These grid counts cannot show that a historical clock worked. Points overlap where the two layouts tie, including 742 nominal passes each at spacings of 2.5 and 3 pitches. The drawings leave the end teeth, tooth shape and motion between contacts uncertain. A bench test with an adjustable pinion and removable end tooth could compare the two directions of error with the shaft held and free. Earlier work includes the [Aachen gearing essay](https://www.codex-madrid.rwth-aachen.de/essays/getriebe/txt.html), [Taddei’s 11v study](https://www.davinciacademy.net/machines-softwares-studies/) and [Rubio and colleagues’ survey](https://doi.org/10.1007/s10699-022-09896-4).
