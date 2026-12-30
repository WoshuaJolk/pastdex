---
id: "linear-a-linear-b-inscriptions-001"
name: "Linear A and Linear B inscriptions"
batch_count: null
short_description: "With Greek prose as a guide, a test for Linear A missed Greek in all 200 Linear B samples"
claim: "Using prose by Diodorus, a test of sign sequences identified Greek in 0 of 200 Linear B samples drawn to approximate Linear A word counts and lengths. This null result fell below the preset 90% minimum, so we stopped before scoring Linear A with this method."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Minoan"
- "Linear A"
- "Mycenaean"
- "Linear B"
- "Tablets (information artifacts)"
categories:
- "language-comparison"
- "sign-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns a language test on published digital transcriptions of Linear A and Linear B. The word from Pylos tablet PY Ta 641 illustrates the test."
human_remains: false
exposes_living_people: false
tested_on: "We held Linear B, Ugaritic and 15 unrelated languages out of development. The test identified Greek in 0 of 200 Linear B samples. It recognised Ugaritic as Semitic in 0 of 200 samples under each of two spelling rules. We tested 200 samples per unrelated language. The test wrongly named a language in 6.5% of those samples overall. Linear A supplied word counts and lengths only for this test. We claim no new reading."
discoverer: "Zesen Huang (@huangzesen)"
discovered_date: "2026-12-23"
viewer: "table"
images:
  cutout: null
  figure: null
coords:
  lat_deg: null
  lon_deg: null
  uncertainty_m: null
observed_dates: []
identifiers:
- "PY Ta 641"
- "10.5281/zenodo.24375016"
summary_rows:
- label: "Distinct words"
  value: "Linear A target of 697. The median Linear B sample had 695."
- label: "Greek prose as a guide"
  value: "Greek in 0 of 200 Linear B samples. We required at least 90%."
- label: "With Greek off the list"
  value: "The test chose Hattic in 96% of Linear B samples."
- label: "Later comparison"
  value: "With other Linear B lists as examples, the test chose Greek in all 200 samples even after we excluded shared words."
- label: "Main weakness"
  value: "Both sets of lists came from the same collection. The test may recognise the names and word endings typical of those lists."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Sample or comparison"
    - "Answer counted"
    - "Preset target"
    - "Observed"
    rows:
    - - "Linear B against Greek prose"
      - "Greek"
      - "At least 90%"
      - "0%"
    - - "Linear B with 20% of sign readings scrambled"
      - "Greek"
      - "At least 80%"
      - "0%"
    - - "Linear B with Greek off the list"
      - "Any language"
      - "At most 10%"
      - "96%, all Hattic"
    - - "15 unrelated languages held aside"
      - "Any language"
      - "At most 5% on average"
      - "6.5%, all from Māori"
    - - "Ugaritic under each spelling rule"
      - "Semitic"
      - "At least 80%"
      - "0%"
    - - "Linear B with signs shuffled between words"
      - "Any language"
      - "At most 5%"
      - "0%"
    - - "Later test with a Greek dictionary"
      - "Greek"
      - "No preset target"
      - "0%"
    - - "Later test with other Linear B lists"
      - "Greek"
      - "No preset target"
      - "100%"
    - - "Other Linear B lists, shared words excluded"
      - "Greek"
      - "No preset target"
      - "100%"
    mark:
    - 1
    - 3
    - 9
    caption: "The last column shows how often the test gave the answer in the second column. Of the six required checks, only the shuffle test passed. The last three rows use samples from half the Linear B documents and a fresh cutoff for each Greek source."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "We used data downloaded on 2026-12-23. The Linear A and Linear B inscription collections supplied the transcriptions, including PY Ta 641. Tom di Mino’s comparative data (Zenodo DOI 10.5281/zenodo.24375016) supplied the reference texts and Ugaritic. Greek came from Diodorus Siculus, Bibliotheca Historica, books 1 to 5 (Perseus), and later from Liddell, Scott and Jones, A Greek-English Lexicon (Logeion). The Open Richly Annotated Cuneiform Corpus supplied Akkadian and Sumerian. We used the Open Scriptures Hebrew Bible and Electronic Ugaritic Poetic Texts. Thesaurus Linguarum Hethaeorum digitalis 0.3 supplied Hittite, Luwian, Hurrian and Hattic. Bible Corpus translations supplied the unrelated languages."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We used data downloaded on 2026-12-23. The Linear A and Linear B inscription collections supplied the transcriptions, including PY Ta 641. Tom di Mino’s comparative data (Zenodo DOI 10.5281/zenodo.24375016) supplied the reference texts and Ugaritic. Greek came from Diodorus Siculus, Bibliotheca Historica, books 1 to 5 (Perseus), and later from Liddell, Scott and Jones, A Greek-English Lexicon (Logeion). The Open Richly Annotated Cuneiform Corpus supplied Akkadian and Sumerian. We used the Open Scriptures Hebrew Bible and Electronic Ugaritic Poetic Texts. Thesaurus Linguarum Hethaeorum digitalis 0.3 supplied Hittite, Luwian, Hurrian and Hattic. Bible Corpus translations supplied the unrelated languages."
  release: ""
  license: "For the Linear A and Linear B inscription texts and the individual Bible translations, licence not recorded in our notes. The Linear A copyright disclaimer covers code. The source notes list CC BY-SA 4.0 for Diodorus, the Logeion lexicon and Electronic Ugaritic Poetic Texts. The Akkadian and Sumerian texts are CC0. The Open Scriptures Hebrew Bible and Thesaurus Linguarum Hethaeorum digitalis are CC BY 4.0. Tom di Mino’s original data are CC BY 4.0 and the code is Apache 2.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Tom di Mino’s published tests of the language of Linear A. We read the overview, tests A, I and D, and parts of the code."
  - "Brent Davis, Investigations into the Language(s) behind Cretan Hieroglyphic and Linear A. We read the chapter on neighbouring signs."
  - "Elizabeth J. W. Barber’s comments in Decipherment of Linear A on Language Log. We read the discussion of how much text a decipherment needs."
  - "Independent test notes on consonant matches in Linear A and Greek names. We read the comparison with Semitic words."
  - "Aaradh Nepal and Francesco Perono Cacciafoco in Information. We read the abstract and conclusions on consonant matches across languages."
  - "P. B. Lerner, Determination of language families using deep learning. We read the study, which includes Cypro-Minoan."
  - "A Dataset of Mycenaean Linear B Sequences and Restoring Mycenaean Linear B ‘A&B’ series tablets using supervised and transfer learning. We read the opening pages of both papers."
  - "We saw only search summaries for Firth in Minos on personal names and for Davis in The Wor(l)ds of Linear A on language structure."
  result: "Tom di Mino’s work came closest. The study already used Linear B as a Greek control and drew samples to match Linear A word lengths. Brent Davis compared neighbouring signs across scripts. We measured how often our test named a language when the correct answer was absent. We read only part of di Mino’s code and did not check the calculation in Barber’s book. The notes identify English sources but give no list of search languages. We claim no priority. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Using Greek prose as a guide, our test missed Greek in all 200 samples of Linear B drawn to resemble Linear A. We stopped before using this method on Linear A.

## Introduction

On tablet PY Ta 641 from Pylos, a scribe wrote *ti-ri-po*, the Greek word for a tripod. Here *ti* leads to *ri*, then *ri* to *po*. Could pairs like these tell us which language the Minoans wrote in Linear A?

Brent Davis compared neighbouring signs across scripts. Tom di Mino had already used Linear B to check language tests for Linear A.

## Methods

Linear B records Greek, making it our main control. We counted 697 distinct, complete Linear A words of at least two signs. Each sign needed a Linear B counterpart that suggested a sound. We matched word counts and lengths as closely as possible. A typical Linear B sample had 695 distinct words.

We applied the same spelling rules to six languages or groups. We used Greek prose by Diodorus. We scored how well each candidate predicted initial signs and neighbouring pairs. We used 15 unrelated languages to set a minimum score. Below it the test answered “none”. We decided in advance to stop if the test identified Greek in fewer than 90% of samples.

## Results

In the main test, the answer was “none” in 99.5% of samples and Hattic in the rest. The test still missed Greek when we scrambled 20% of sign readings. With Greek off the list, it chose Hattic 96% of the time.

Among 15 other unrelated languages, only Māori fooled the test. It labelled 98% of Māori samples Hattic. It failed to recognise Ugaritic as Semitic. Only one check passed. Shuffling signs between words always gave “none”.

The test occasionally identified Greek in much smaller samples. With all 3,005 usable Linear B words together, it answered “none”.

We then drew samples from half the Linear B documents. With a dictionary as a guide, Greek ranked first in 172 of 200 samples but never reached the minimum score. With the other half as a guide, the test chose Greek every time, even after we excluded shared words.

## Discussion

After the failure we chose new Greek sources and set a fresh minimum score for each. Both halves share a dialect and similar names and endings. The test may recognise the style of these lists. Another method might do better with prose.

The next check would use independent lists in the same dialect, with rules fixed beforehand and shared words excluded. Without such a comparison for Linear A, we cannot say how much text would suffice.

An AI read the published transcriptions. No specialist checked its work.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/linear-a/>.
