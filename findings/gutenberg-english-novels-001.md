---
id: "gutenberg-english-novels-001"
name: "Project Gutenberg English-language novels"
batch_count: null
short_description: "Models predicted shorter sentences in later novels even with punctuation hidden"
claim: "Sentences averaged about 26 words in 29 novels dated 1800–1830 CE and 15 in 146 dated 1900–1930 CE. A candidate estimate assigns about 60% (54–65%) of the predicted decline in log sentence length to changes in the prose and about 40% to punctuation habits."
claim_type: "new discovery"
kind: "technique"
topic: "language"
subjects:
- "British (modern)"
- "American (North American)"
- "Modern English (language)"
- "Novels"
- "Punctuation marks"
categories:
- "text-analysis"
- "machine-reading"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The study compares sentence lengths in digital texts from Project Gutenberg and the Text Creation Partnership. It makes no claim about a physical copy."
human_remains: false
exposes_living_people: false
tested_on: "No reading is claimed. For each prediction in the main sample, we held out the author during punctuation training. The models matched 2 of 2 period averages within 1%. The early test covered 79 books dated 1800–1849 and the later test covered 146 dated 1900–1930. We did not score how many individual books the models explained. In a separate check, predictions differed by less than 5% for 17 of 17 edition pairs with the early model and 15 of 17 with the later model. Some of these books also appeared in training."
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
- "NovelTM DOI 10.5281/zenodo.3766610"
- "Text Creation Partnership K059793.000 (Moll Flanders)"
- "Project Gutenberg 370 (Moll Flanders)"
- "Text Creation Partnership K018256.000 (The Farther Adventures of Robinson Crusoe)"
- "Project Gutenberg 561 (The Further Adventures of Robinson Crusoe)"
- "Text Creation Partnership K106754.001 (A Simple Story, volume 1)"
- "Project Gutenberg 22002 (A Simple Story)"
- "Project Gutenberg 11323 (Caleb Williams)"
- "Project Gutenberg 5050 (State of the Union messages)"
summary_rows:
- label: "Observed average"
  value: "About 26 words per sentence in 1800–1830 and 15 in 1900–1930"
- label: "Estimated share from prose"
  value: "About 60% of the predicted proportional decline (54–65%)"
- label: "Estimated share from punctuation"
  value: "About 40% of the predicted proportional decline"
- label: "Separate punctuation check"
  value: "Counting semicolons and colons as endings reduced the measured proportional decline by 42% (35–49%)."
- label: "Main weakness"
  value: "Only 29 books represent the early period. Their assigned dates can differ from the dates of the editions used."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  comparison:
    made_from: {"file": "findings/code/gutenberg-english-novels-001/comparison.csv", "rows": "row", "value": ["value", "comparison"]}
    x_label: "Predicted words per sentence"
    rows:
      - "Early model (1800–1849)"
      - "Later model (1900–1930)"
    series:
      - label: "Novels from 1900–1930"
        values: [19.6, 15.3]
      - label: "Novels from 1800–1830"
        values: [26.2, 21.8]
  table:
    columns:
    - "Prose or test"
    - "Early model (1800–1849)"
    - "Later model (1900–1930)"
    rows:
    - - "Novels from 1800–1830"
      - "26.2 words per sentence"
      - "21.8 words per sentence"
    - - "Novels from 1900–1930"
      - "19.6 words per sentence"
      - "15.3 words per sentence"
    - - "Prose share of predicted decline"
      - "54%"
      - "66%"
    - - "Edition pairs with predictions less than 5% apart"
      - "17 of 17"
      - "15 of 17"
    - - "Missed checks on Defoe"
      - "None"
      - "6.4% and 5.1%"
    mark:
    - 1
    - 2
    - 3
    caption: "The first two rows show predictions. Read across to change the model and down to change the prose. Both misses were in Defoe novels. In a separate test, 94.4% of 1,000 shuffles of book dates showed no clear trend. The target was at least 95%."
reproduce:
  command: null
  files:
    - path: findings/code/gutenberg-english-novels-001/comparison.csv
      label: The numbers in the chart
  repo: null
  data_inputs: "Project Gutenberg novels in English, matched to dates inferred from HathiTrust records in NovelTM Datasets for English-Language Fiction, 1700–2009. The edition check paired Text Creation Partnership transcriptions with Gutenberg texts. A separate check used Gutenberg’s US State of the Union messages (1790–2008). Accessed 2026-12-23."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "Project Gutenberg novels in English, matched to dates inferred from HathiTrust records in NovelTM Datasets for English-Language Fiction, 1700–2009. The edition check paired Text Creation Partnership transcriptions with Gutenberg texts. A separate check used Gutenberg’s US State of the Union messages (1790–2008). Accessed 2026-12-23."
  release: ""
  license: "The data notes list Project Gutenberg texts as public domain in the US and NovelTM metadata under the MIT licence. The Text Creation Partnership transcriptions specify CC0 1.0."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Karolina Rudnicka (2018), Variation of sentence length across time and genre, a study of the Corpus of Historical American English."
  - "Mark Liberman (2022), Historical trends in English sentence length and syntactic complexity, presentation slides."
  - "The LessWrong essay “Why Have Sentence Lengths Decreased?”"
  result: "Rudnicka documented shorter sentences across genres and considered whether punctuation alone could explain the change. Liberman also raised that question. The closest account was Douglas Biber and Susan Conrad’s Register, Genre, and Style (2009). As quoted by Rudnicka, they attributed much of the shortening in novels to punctuation. The brief search found no comparable numerical split. The notes document only English sources and no print search. Access to the Bielefeld novel collection was blocked. This search cannot establish priority. We have not contacted the authors."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

Sentences in these novels averaged about 26 words in 1800–1830 CE and 15 in 1900–1930 CE. Two models linked about 40% of the proportional drop they predicted to changing punctuation habits.

## Introduction

Replace a semicolon with a full stop and one sentence becomes two. In matching passages of Daniel Defoe’s *Moll Flanders*, sentences averaged 92 words in the 1722 edition and 45 in the Project Gutenberg text. Most pairs differed far less.

Karolina Rudnicka documented shorter sentences across genres. Douglas Biber and Susan Conrad had already linked much of the change in novels to punctuation. How much shorter would sentences look if punctuation habits stayed the same?

## Methods

We used NovelTM dates to compare 29 early Gutenberg novels with 146 later ones. We took at most one book per author per 20-year period.

Our first method used short word patterns. It missed too many endings, so we dropped it. Two AI models then read lowercase passages with punctuation between words removed. One learned to predict sentence endings from novels dated 1800–1849, the other from 1900–1930. No specialist checked the predictions.

Our main control used matching passages from 17 pairs of editions. Predicted lengths had to differ by less than 5% within each pair.

## Results

Both models predicted shorter sentences in later prose. For authors excluded from punctuation training, each model predicted its period’s average within 1%. The early model passed all 17 edition checks. The later model passed 15, missing twice on Defoe. Of 1,000 random shuffles of book dates, 94.4% showed no clear trend. The target was at least 95%.

We compared ratios of sentence lengths. Keeping the early model fixed left 54% of the predicted decline. Keeping the later one fixed left 66%. Their average suggests a 60% share for prose. Drawing new samples of authors gave a range of 54–65%. Counting semicolons and colons as endings reduced the observed proportional decline by 42% (35–49%).

## Discussion

More dialogue alone accounted for an estimated 2% of the change (−1% to 5%). The prose estimate combines grammar, word choice and subject. Both models had learned from modern texts. A follow-up extended the early period to 1849 and put the prose share at 56%. An unplanned check of US presidential messages mixed speeches with written reports.

Gutenberg volunteers choose the books. We pooled British and American novels. Our sample dates *A Simple Story* to 1820, but the Gutenberg edition dates from 1908. The edition check covered works from the 1700s. Some also appeared in training. The next test should compare first and later editions of novels from 1800–1850.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/sentence-shrink/>.
