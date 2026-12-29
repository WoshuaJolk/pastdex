---
id: "aspr-eebo-blue-001"
name: "Old English poems (ASPR) and a sample from Early English Books Online (EEBO-TCP)"
batch_count: null
short_description: "Our test of first mentions missed the late arrival of English “blue”"
claim: "None of 52 tests in Greek, Latin, Hebrew, Sanskrit and Icelandic met the preset cutoff for an unusually late first match (p < 0.01). The test also missed the known late arrival of English “blue” (p = 0.24), so the order in which languages acquired colour terms remains open."
claim_type: "null-result"
kind: "null-result"
topic: "language"
subjects:
- "Old English (culture or style)"
- "Anglo-Saxon (language)"
- "Early Modern English (language)"
- "Poems"
- "Corpora (writings)"
categories:
- "text-analysis"
- "language-comparison"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "We counted word matches in digital collections of texts. The claim concerns word use across those collections."
human_remains: false
exposes_living_people: false
tested_on: "We held out no texts or words. We counted matches and proposed no new reading. English was a control because the late arrival of “blue” was already known."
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
- "Diorisis Ancient Greek Corpus, figshare 6187256"
- "LatinISE, LINDAT 11234/1-2506"
- "EEBO-TCP A23587, Chronicles of England (1480)"
summary_rows:
- label: "Main test"
  value: "None of 52 tests across five languages flagged a first match as unusually late."
- label: "English control"
  value: "The test missed “blue” and “orange”. The search found no match for “pink” as a colour."
- label: "Old English poetry"
  value: "After we excluded one uncertain word, we had no matches for “blue” in 175,780 words. At the later rate we would expect one or two."
- label: "Main weakness"
  value: "A rare word can take a long time to appear in writing. The test could miss a real change in vocabulary."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Order of texts"
    - "Words before first match"
    rows:
    - - "Shuffled order, median"
      - "148,129"
    - - "Date order, median"
      - "325,582"
    - - "Shuffles, 99th percentile"
      - "1,074,588"
    mark:
    - 2
    - 3
    caption: "We searched Old English poems and early printed books for “blue”. The median is the middle wait for a possible match. We varied the order of works tied by date. About a quarter of 10,000 shuffles gave waits at least as long as in date order. About 1% reached the last row."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "The English control used Old English poems (ASPR) and a sample from Early English Books Online, Text Creation Partnership (EEBO-TCP). We also used the Diorisis Ancient Greek Corpus, LatinISE, the Open Scriptures Hebrew Bible, the Digital Corpus of Sanskrit and the Icelandic Parsed Historical Corpus (IcePaHC). We used these collections on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "The English control used Old English poems (ASPR) and a sample from Early English Books Online, Text Creation Partnership (EEBO-TCP). We also used the Diorisis Ancient Greek Corpus, LatinISE, the Open Scriptures Hebrew Bible, the Digital Corpus of Sanskrit and the Icelandic Parsed Historical Corpus (IcePaHC). We used these collections on 2026-12-23."
  release: ""
  license: "ASPR poems, CC BY-NC-SA 3.0. EEBO-TCP, CC0. Diorisis, CC BY-SA 3.0 US. LatinISE, CC BY-SA 4.0. Open Scriptures Hebrew Bible, public domain text and CC BY 4.0 dictionary forms. Digital Corpus of Sanskrit, CC BY 4.0. The IcePaHC release names CC BY 4.0. Our notes also list LGPL and GPL. We did not check which licence covers the Icelandic texts we used."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "David G. Hays, Enid Margolis, Raoul Naroll and Dale Revere Perkins (1972), Color Term Salience, American Anthropologist. One page read, including the conclusions on word frequency."
  - "Arya D. McCarthy and colleagues (2019), Modeling Color Terminology Across Thousands of Languages, arXiv 1910.01531. Abstract read."
  - "Viti (2024), comparative study of colour terms in 70 Indo-European languages. Search extracts only."
  - "Haynie and Bowern (2016), study of colour terms in Australian languages. Search extracts only."
  result: "Hays and colleagues came closest. In one literary language, writers used terms early in Berlin and Kay’s proposed order more often. McCarthy and colleagues also reported that their measures tracked the proposed order. We could not read the full studies by Viti or by Haynie and Bowern. The notes do not say which languages we searched in. We could not tell whether anyone had already run the same shuffle test."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Our test missed the known late arrival of the English word *blue*. In five other languages, first mentions could not tell us which colours people named first.

## Introduction

In 1969, Brent Berlin and Paul Kay proposed that languages tend to acquire basic colour terms in a particular order. They placed red before blue. In 1972, David Hays and colleagues found that writers in one language used words early in that order more often.

Our English search found 2,264 possible matches for *red* and just 103 for *blue*. Even in shuffled books, we would probably meet *red* first.

## Methods

English was our main control. We expected *blue*, *orange* and *pink* to appear late. We arranged Old English poems and early printed books by date. We counted the words before each colour’s first match.

We shuffled whole works 10,000 times so repeated mentions stayed together. We tried different orders for works tied by date. For each order, we counted how often shuffles gave waits at least as long. We decided in advance to flag a word only if that share averaged less than 1%.

We used the same rule for Greek, Latin, Hebrew, Sanskrit and Icelandic. We repeated the Sanskrit test after dropping *kāla*, which usually meant “time”.

## Results

For English *blue*, the middle wait in date order was 325,582 words. On average, about a quarter of shuffles gave waits at least as long. For *orange*, the share was about 2%. We found no match for *pink* as a colour. As expected, the test left *white*, *black*, *red* and *green* unflagged. False alarms were rare when we assigned dates at random.

None of the 52 tests in the other languages crossed the cutoff. The failed English control means we could have missed late arrivals elsewhere.

## Discussion

We excluded a possible Old English equivalent of *blue* because its meaning was uncertain. That left no matches in the poems. At the later rate of about seven per million words, we would expect only one or two.

Our first match for *blue* in the 1480 *Chronicles of England* was a verb. Two squires *blewe* their horns. An AI ran the counts, read sample passages and translated a Vedic passage. No specialist checked its readings or translation.

After the control failed, we explored how closely first mentions followed word frequency. In each language, frequency matched their order at least as well as Berlin and Kay’s sequence did. We compared only eight to ten colours per language.

The key check is to repeat the test with dated texts spanning the arrival of *blue*. We lacked enough Middle English writing for that.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/colour-words/>.
