---
id: "cipher-bench-2026"
name: "Four unsolved historical ciphers (Kryptos K4, Voynich, Dorabella, Beale)"
batch_count: 4
short_description: "2.16-billion-check forensic audit falsifies major textbook cipher and hoax families across four famous unsolved texts"
claim: "Across 2,161,630,011 cryptographic checks and 35,000+ permutation nulls with 100% verified positive controls (K1-K3 byte-exact, Beale B2 763/763 with 5 documented 1885 typos), all four targets remain unsolved while ruling out textbook Kryptos K4 single-layer and columnar-periodic pairs (W <= 10, p <= 22; 0 survivors), Voynich simple natural-language and Rugg Cardan-grille hoax models (folio CV 92.6% vs 20.6%), Dorabella uniform noise and stepwise melody (z = -19.08), and chance origin for the Beale B1 alphabetical run (0/1,000,000 permutations, p < 1e-6)."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Cryptograms"
- "Cryptography"
- "Manuscripts (documents)"
categories:
- "text-analysis"
- "sign-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The audit operates exclusively on public canonical transcriptions of Kryptos (1990), Voynich EVA (ZL3b-n.txt), Elgar's Dorabella Cipher (1897), and the 1885 Beale pamphlet, plus Project Gutenberg reference corpora."
human_remains: false
exposes_living_people: false
tested_on: "Positive controls verified 100% byte-exact on Kryptos K1 (63/63), K2 (369/369), and K3 (336/336), Beale B2 on the 1776 Declaration of Independence (758/763 raw, 763/763 with 5 documented 1885 typos), 12 natural languages plus 7 synthetic controls for Voynich, and 1,000 held-out 87-character English monoalphabetic ciphers for Dorabella. No decipherment is claimed for any of the four unsolved targets."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-15"
viewer: table
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "DOI: 10.5281/zenodo.25261991"
- "Kryptos K4 (Jim Sanborn, 1990, 97 chars)"
- "Elgar Dorabella Cipher (1897, 87 symbols)"
- "Beale Ciphers B1/B2/B3 (1885 pamphlet)"
summary_rows:
- label: "Total forensic scale"
  value: "2,161,630,011 checks"
  dim: "+ 35,000+ Voynich permutation nulls"
- label: "Kryptos K4 (1.41B checks)"
  value: "0 exact survivors"
  dim: "All reflectors, 45/48 periods, 1.066B col+per ruled out"
- label: "Voynich (37,427 tokens)"
  value: "h2 = 2.157 bits; 92.6% CV"
  dim: "Below 12 languages (3.04-3.52); Rugg hoax 20.6%"
- label: "Dorabella (747.8M checks)"
  value: "SA -406.78 (+2.67s vs shuf)"
  dim: "Rules out uniform noise & melody; -2.75s vs English"
- label: "Beale B1/B2/B3 (1.00M checks)"
  value: "B1 run p < 1.0e-6"
  dim: "0/1M perms match B2-key alphabetical run in B1"
- label: "Specialist review"
  value: "None yet (blind AI referee ACCEPT)"
viewer_data:
  table:
    columns:
    - "Target"
    - "Checks"
    - "Positive control"
    - "Key falsified models"
    - "Verdict"
    rows:
    - - "Kryptos K4 (1990)"
      - "1,412,869,828"
      - "K1-K3 100% byte-exact"
      - "Involutory reflectors, 45/48 periods, 1.066B col(W<=10)+per(p<=22), 117.8M running keys"
      - "Unsolved"
    - - "Voynich (ZL3b-n)"
      - "37,427 tokens + 35k perms"
      - "12 natural languages + 7 synthetic controls"
      - "Plain natural language (h2=2.157 vs 3.04-3.52), Rugg Cardan-grille hoax (20.6% vs 92.6% CV)"
      - "Unsolved"
    - - "Dorabella (1897)"
      - "747,760,000"
      - "1,000 held-out 87-char English ciphers"
      - "Uniform 24-symbol noise (p=0.0004), stepwise musical melody (z=-19.08); disfavors clean monoalphabetic English (-2.75 sigma)"
      - "Unsolved"
    - - "Beale B1/B2/B3 (1885)"
      - "1,000,183"
      - "B2 on 1776 DoI (758/763 raw; 763/763 w/ 5 typos)"
      - "Chance origin for B1 alphabetical run abcdefghiijklmmnohpp under B2 key (0/1,000,000 perms, p < 1e-6)"
      - "B2 verified; B1/B3 hoax-favored"
reproduce:
  command: "(cd kryptos_k4 && pytest -v) && (cd voynich_manuscript && pytest -v) && (cd dorabella_and_beale && pytest -v)"
  files: []
  repo: "https://github.com/rpinho/cipher-bench"
  data_inputs: "Canonical transcriptions of Kryptos K1-K4, Zandbergen & Landini Voynich EVA (ZL3b-n.txt), Elgar's Dorabella Cipher (87 symbols), 1885 Beale pamphlet (B1/B2/B3), 1776 Declaration of Independence, and public-domain Project Gutenberg corpora."
credit:
  observed_by: "Jim Sanborn (Kryptos), Zandbergen & Landini (Voynich EVA), Edward Elgar (Dorabella), James B. Ward (1885 Beale pamphlet)"
  measured_by: "AI agents, directed by Ricardo Pinho"
  found_by: "Ricardo Pinho (@rpinho), with AI agents"
data:
  source: "Public cipher transcriptions (Kryptos, Voynich ZL3b-n.txt, Dorabella, Beale 1885) and Project Gutenberg corpora."
  release: "v1.0.0 (DOI 10.5281/zenodo.25261991)"
  license: "Code is MIT; reports, data summaries, and figures are CC BY 4.0."
  usage_rules: "All 20 unit tests run offline in rpinho/cipher-bench; full Gutenberg corpora can be re-fetched via per-folder fetch scripts. Archived at Zenodo DOI 10.5281/zenodo.25261991."
known_check:
  date: "2026-12-15"
  sources:
  - "Gillogly (1980) on the Beale B1 alphabetical run under the B2 key"
  - "Rugg (2004) Cardan-grille hoax model and Currier (1976) line-boundary anomalies for Voynich"
  - "Prior Kryptos K4 crib announcements (EASTNORTHEAST, BERLINCLOCK) and Dorabella music/substitution hypotheses"
  result: "Individual anomalies (such as Gillogly's Beale B1 observation and Currier's Voynich rules) are known in the literature; this audit unifies all four ciphers under verified positive controls, exact algebraic impossibility proofs, and 2.16B calibrated C/C++ falsification checks."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We ran 2.16 billion calibrated cryptographic checks and 35,000+ permutation tests across four famous unsolved texts (Kryptos K4, the Voynich Manuscript, Elgar's Dorabella Cipher, and the Beale Ciphers), claiming zero decipherments. Every solver was first validated on exact positive controls, allowing us to rule out major textbook cipher families, musical-melody hypotheses, and naive hoax models with quantified error rates.

## Introduction

Unsolved historical ciphers attract frequent speculative decipherments that rarely test their solvers against positive controls or falsify alternative families systematically. We built a unified forensic benchmark covering Kryptos K4 (1990), the Voynich Manuscript (Beinecke MS 408), Elgar's Dorabella Cipher (1897), and the Beale Ciphers (1885) to establish exact algebraic impossibilities and calibrated Monte Carlo boundaries.

## Methods

Each target was paired with an exact positive control before running large-scale C/C++ and Python sweeps: Kryptos K1 (63/63), K2 (369/369), and K3 (336/336) byte-exact; 12 natural languages plus 7 synthetic cipher/hoax controls on Voynich EVA (`ZL3b-n.txt`, 37,427 clean tokens across 226 folios); 1,000 held-out 87-character English monoalphabetic ciphers for Dorabella; and Beale B2 on the 1776 Declaration of Independence (758/763 raw, 763/763 with 5 documented 1885 typos). Twenty automated pytest checks verify the core proofs and positive controls offline.

## Results

All four ciphers remain unsolved. On Kryptos K4 (1,412,869,828 checks), two exact crib fixed points (`S` at index 32, `K` at 73) algebraically rule out all involutory/Enigma reflectors, while 45/48 periodic periods, 2x2 to 4x4 linear Hill ciphers, 438/438 ciphertext-autokey primers, all 1.066 billion columnar (`W = 2..10`) plus periodic (`p = 1..22`) pairs, 31.2M Gromark primers, and 117.75M running-key windows yield 0 exact survivors (`IoC = 0.03608`, `p = 0.432`). On Voynich, conditional entropy (`h2 = 2.157` bits vs 3.04 to 3.52 across 12 languages), Currier line-position mutual information (`z = +87.27`), paragraph-initial gallows (`82.43%` vs `6.54%`, `OR = 67.0`), and 5-fold folio section-topic CV (`92.6%`, `100.0%` within Currier B vs `20.6%` for a Rugg Cardan-grille hoax) falsify both plain natural language and simple grille hoaxes, with verbose/Naibbe-style syllable ciphers scoring 4/6. On Dorabella (747.76M checks), `IC = 0.05854` rules out uniform 24-symbol noise (`p = 0.0004`) and lag-1 orientation `cos dtheta = -0.1676` rules out stepwise pitch contour (`z = -19.08`), while calibrated simulated annealing (`-406.78`) sits `+2.67` sigma above shuffles (`p = 0.0030`) yet `-2.75` sigma below clean monoalphabetic English (`p = 0.0190`). On Beale (1,000,183 checks), applying the B2 Ward-DoI key to B1 yields the 20-character alphabetical run `abcdefghiijklmmnohpp` at valid positions 181 to 200 (`0/1,000,000` permutations, `p < 1.0e-6`), and a 61-text 18th/19th-century sweep isolates only B2 on the Declaration of Independence.

## Discussion

Falsifying textbook single-layer and bounded two-layer families does not rule out bespoke multi-layer, non-standard, or physical-key systems for Kryptos K4, nor shorthand/polyphonic systems for Dorabella or a verbose rule-governed cipher for Voynich. Independent cryptographic specialists have not yet reviewed this release. AI agents wrote the C/C++/Python audit suites and performed a blind clean-room referee audit (`REFEREE.md`) under Ricardo Pinho's direction (Zenodo DOI 10.5281/zenodo.25261991).
