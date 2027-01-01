---
id: "google-books-english-001"
name: "Google Books Ngram v3, English"
batch_count: null
short_description: "In Google Books, words clustered in fewer volumes were more likely to fade by the 2010s"
claim: "Among 38,492 English words in Google Books, clustering within volumes after adjustment for frequency was a candidate predictor of decline. By the 2010s, 22.6% of the most clustered fifth fell to half their expected share or less, against 1.3% of the most widely spread fifth."
claim_type: "new discovery"
kind: "event"
topic: "language"
subjects:
- "Modern (generic time frame)"
- "Modern English (language)"
- "Books"
- "Corpora (writings)"
- "Words (language-related concepts)"
categories:
- "text-analysis"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The finding concerns changes in word use across Google Books. It comes from published counts of words and volumes."
human_remains: false
exposes_living_people: false
tested_on: "No reading is claimed. We held out the 2010s outcomes for 38,492 English words in Google Books. Of the 3,232 words that faded, the forecast placed 291 in its top 500. It ranked the fading word higher in 88% of pairs with one fading word and one that did not fade."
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
- label: "Words tested"
  value: "38,492 English words in Google Books"
- label: "Starting period"
  value: "The decade ending in 1990"
- label: "Most clustered fifth"
  value: "22.6% faded by the 2010s"
- label: "Most widely spread fifth"
  value: "1.3% faded by the 2010s"
- label: "Main weakness"
  value: "Changes in the mix of books Google scanned could explain much of the pattern."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/google-books-english-001/comparison.csv", "rows": "row", "value": ["value"]}
    x_label: "Words that faded by the 2010s (%)"
    unit: "%"
    mark: [1, 5]
    rows:
      - "Most spread out"
      - "Somewhat spread out"
      - "Middle fifth"
      - "Somewhat clustered"
      - "Most clustered"
    series:
      - label: "Share"
        values: [1.3, 2, 4.8, 11.3, 22.6]
  table:
    columns:
    - "Spread across books by 1990"
    - "Share that faded by the 2010s"
    rows:
    - - "Most spread out"
      - "1.3%"
    - - "Somewhat spread out"
      - "2.0%"
    - - "Middle fifth"
      - "4.8%"
    - - "Somewhat clustered"
      - "11.3%"
    - - "Most clustered"
      - "22.6%"
    mark:
    - 1
    - 5
    caption: "Each row covers about a fifth of 38,492 words, grouped after allowing for frequency. A separate forecast ranked the fading word higher in 88% of pairs where only one faded. Frequency, trend and fiction use gave 81%. Random guessing would get half right."
reproduce:
  command: null
  files:
    - path: findings/code/google-books-english-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Google Books Ngram v3 (20200217), single-word counts for English, English fiction and British English, 1800 to 2019. Webster’s 1913 dictionary via the GNU Collaborative International Dictionary of English 0.54. English Wiktionary entries via Kaikki. HistWords data on word meanings from Hamilton and colleagues (2016). We accessed these sources on 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Google Books Ngram v3 (20200217), single-word counts for English, English fiction and British English, 1800 to 2019. Webster’s 1913 dictionary via the GNU Collaborative International Dictionary of English 0.54. English Wiktionary entries via Kaikki. HistWords data on word meanings from Hamilton and colleagues (2016). We accessed these sources on 2026-12-23."
  release: ""
  license: "Google Books Ngram v3 (CC BY 3.0). GNU Collaborative International Dictionary of English (GPL). Wiktionary contributors via Kaikki (CC BY-SA). HistWords (licence not recorded in our notes)."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "David Francis and colleagues (2021), Quantifying Cognitive Factors in Lexical Decline, arXiv 2110.05775. This paper compares declining words with matched stable words."
  - "Alexander M. Petersen and colleagues (2012), Statistical Laws Governing Fluctuations in Word Use from Word Birth to Word Death, arXiv 1107.3707. This paper tracks changes in word use in Google Books."
  result: "We read two papers in English. Francis and colleagues came closest. They used 210 years of data to select 300 declining English words and 300 matched stable words. Their scores cannot be compared directly with a forecast across a whole vocabulary. The brief search found no earlier forecast of that kind. It leaves open whether others had reported the pattern across volumes. The notes record no search in other languages or in print-only sources."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

In Google Books, words clustered in fewer volumes faded more often, even after we allowed for how common they were. Changes in the mix of books Google scanned could explain much of that gap.

## Introduction

David Francis and colleagues found that declining words appeared alongside a shrinking variety of other words. They used the full history to pair declining words with stable ones. Could we spot a later decline using counts through 1990?

## Methods

We studied 38,492 English words in the decade ending in 1990. We counted lowercase uses per volume containing each word. After allowing for overall frequency, we sorted words by this measure into five roughly equal groups.

We tracked each word’s share of all words in Google’s English books. We compared words with a similar tendency to appear in fiction. Their typical change gave us an expected share for each word in the 2010s. A word counted as fading if its share fell to half that expectation or less.

Our first test used counts through 1930 without adjusting for fiction. We expected 5,963 words to halve in frequency by the 1950s. Only 1,960 did. We shuffled the labels marking which words faded. The score was still too far above chance to pass.

We stopped predicting totals and adjusted for fiction. In earlier decades, 20 shuffles per test averaged near chance. These shuffles used a different method from the final ranking.

The main control ranked words by frequency, past trend and relative use in fiction. The full model added clues including spread across books and yearly swings in use. We fixed the rules and ran the 1990 test once.

## Results

The share that faded rose with each step from the most widely spread fifth (1.3%) to the most clustered fifth (22.6%).

In pairs where only one word faded, the full model ranked it higher 88% of the time. The control scored 81%. Frequency and trend alone scored 73%. The scores do not isolate the effect of spread.

## Discussion

The model ranked *rotatably* and *hereinabove* near the top. Fewer patents or legal documents could make those words look rarer even if writers used them just as often. We have not checked Google’s book lists. Google may have reasons for its choices that the counts cannot show. We have not contacted Google or the authors. Spelling changes can also look like declines. Today’s Wiktionary helped shape the word list.

After seeing the results, we tested fiction separately and made a watch list. We also compared each of 27,819 words with the 50 closest in meaning. The model scored 79%. A control including trends among related words scored 75%.

The key check is to repeat the test with a fixed mix of novels, news, magazines and nonfiction each decade.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/dying-words/>.
