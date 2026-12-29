---
id: "chinese-folk-songs-essen-001"
name: "Anthology of Chinese Folk Songs and Essen Folksong Collection"
batch_count: null
short_description: "Two Chinese tunes matched Western songs. Chance could explain both."
claim: "A search of about 95,000 tunes found no clear excess of matches over chance between traditions with no known musical link. At 32 bits, Chinese tunes matched Western songs at 0.0024 per million pairs, compared with 0.0062 per million in a smaller sample of reversed Chinese tunes."
claim_type: "null-result"
kind: "null-result"
topic: "craft"
subjects:
- "Songs (musical compositions)"
- "Chinese (culture or style)"
- "Japanese (culture or style)"
- "Musical notation"
- "Songbooks"
categories:
- "text-analysis"
- "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "no-object"
provenance_note: "The claim concerns melodies in public digital collections. We compared the notes and catalogue entries without examining the original books."
human_remains: false
exposes_living_people: false
tested_on: "No tunes were held out for an independent test of the final cutoff. We fixed the rule for choosing it before seeing the main results."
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
- "MTC Dutch tunes and tune families (Zenodo 3551003)"
- "British Folk Database (Zenodo 14692025)"
- "Galician folk tunes (Zenodo 19151894)"
- "Modern Japanese songbooks, public domain selection (Zenodo 20078158)"
summary_rows:
- label: "Search"
  value: "About 95,000 tunes from public collections"
- label: "China and Western collections"
  value: "2 matches forwards and 1 in a smaller backwards sample. The backwards rate was higher."
- label: "Older Japanese folk songs"
  value: "No Western matches forwards or backwards"
- label: "Modern Japanese songbooks"
  value: "1.52 Western matches per million pairs and none backwards. The songbooks include known imports."
- label: "Failed test"
  value: "Songs marked as foreign matched Western tunes 1.9 times as often as the others. We had required at least 3 times. We then changed the cutoff rule."
- label: "Main weakness"
  value: "Only about 16% of songs marked as foreign in the modern songbooks had a Western match at the final cutoff."
- label: "Specialist review"
  value: "None yet"
viewer_data:
  table:
    columns:
    - "Collections compared"
    - "Original tunes"
    - "Backwards tunes"
    - "Notes"
    rows:
    - - "China and the West"
      - "0.0024 per million"
      - "0.0062 per million"
      - "2 matches forwards, 1 backwards"
    - - "Older Japanese folk songs and the West"
      - "0 per million"
      - "0 per million"
      - "No matches"
    - - "Turkish songs against other groups"
      - "0 matches"
      - "1 match"
      - "Excludes one group of smaller collections"
    - - "Sioux songs against all other groups"
      - "0 matches"
      - "1 match"
      - "Small collection"
    - - "China and older Japanese folk songs"
      - "0.078 per million"
      - "0.020 per million"
      - "5 distinct pairs, each counted twice. Too few to tell."
    - - "Modern Japanese songbooks and the West"
      - "1.52 per million"
      - "0 per million"
      - "Includes known imports"
    - - "Finland, Galicia and smaller sets against other Western tunes"
      - "0.198 per million"
      - "0.0025 per million"
      - "About 80 times the backwards rate. Some Galician tunes occur in both sets."
    mark:
    - 1
    - 2
    - 3
    - 4
    caption: "At 32 bits, rates count matches per million pairs and adjust for sample size. The Turkish and Sioux rows give raw counts. We reversed one tune in each pair for the control. Western collections include North American songs."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "We used public collections gathered on 2026-12-23. These included the Anthology of Chinese Folk Songs (v251103), the Essen Folksong Collection, MTC Dutch tunes and tune families (Zenodo 3551003) and Suomen Kansan eSävelmät. We used EsAC collections from Luxembourg, Lorraine, Warmia and Ireland. We also used Japanese and English-language melodies from Patrick Savage and colleagues, The Session, the British Folk Database (Zenodo 14692025) and Galician folk tunes (Zenodo 19151894). Other sources were SymbTr Turkish folk songs, modern Japanese songbooks (public domain selection, Zenodo 20078158), Teton Sioux Music and Songs and Ballads from Nova Scotia."
credit:
  observed_by: "See the data sources"
  measured_by: "AI agents (mainly Claude), directed by Zesen Huang"
  found_by: "Zesen Huang (@huangzesen; X: x.com/zesenhuang), with AI agents (mainly Claude)"
contact: "https://x.com/zesenhuang, huangzs1997@gmail.com"
data:
  source: "We used public collections gathered on 2026-12-23. These included the Anthology of Chinese Folk Songs (v251103), the Essen Folksong Collection, MTC Dutch tunes and tune families (Zenodo 3551003) and Suomen Kansan eSävelmät. We used EsAC collections from Luxembourg, Lorraine, Warmia and Ireland. We also used Japanese and English-language melodies from Patrick Savage and colleagues, The Session, the British Folk Database (Zenodo 14692025) and Galician folk tunes (Zenodo 19151894). Other sources were SymbTr Turkish folk songs, modern Japanese songbooks (public domain selection, Zenodo 20078158), Teton Sioux Music and Songs and Ballads from Nova Scotia."
  release: ""
  license: "MTC Dutch tunes carry CC BY-NC-SA 3.0. The Essen collection has a CCARH licence for non-commercial research with credit. Suomen Kansan eSävelmät allows non-commercial research with attribution. SymbTr and the digital edition of Teton Sioux Music carry CC BY-NC-SA 4.0. The British Folk Database and modern Japanese songbook dataset carry CC BY-NC 4.0. The notes describe The Session's terms as ODbL-type. The MIT licence accompanying the Savage collection covers software and documentation. Its scope for melodies is unclear. For the Savage melodies, the Anthology of Chinese Folk Songs, EsAC, Galician folk tunes and Songs and Ballads from Nova Scotia, licence not recorded in our notes."
  usage_rules: "Only our own derived numbers are attached. The source data keep their own licences."
known_check:
  date: "2026-12-23"
  sources:
  - "Zoltán Juhász (2024), a comparison of melody types across cultures."
  - "Patrick Savage and colleagues (2022), a search for close pairs of tunes within Japanese and English-language traditions."
  - "Peter van Kranenburg and colleagues (2013), a study of families of Dutch folk songs."
  result: "The study plan of 2026-12-23 lists these three as the closest earlier work. It found no open tune-by-tune search across borders with a measured chance rate for each match. The search terms and languages were not recorded, so we make no claim of priority."
reported_to: "not yet"
community_contact: null
---

## Plain-language summary

We searched about 95,000 tunes and found no convincing matches between places without a known musical link. Two Chinese tunes matched Western songs, but the match rate was higher when we played Chinese tunes backwards.

## Introduction

Zoltán Juhász (2024) compared broad types of melody across cultures. Patrick Savage and colleagues (2022) looked for close pairs within Japanese and English-language traditions. Peter van Kranenburg and colleagues (2013) studied families of Dutch folk songs. Could we distinguish shared tunes from chance matches across borders?

## Methods

We aligned passages across different keys and speeds. A shared note earned more points if it was hard to predict in both traditions. We counted a repeated phrase once. A higher score in bits meant a more surprising match.

For our main control, we reversed one tune in each pair to estimate chance matches. We also made up tunes that followed local patterns. We used about one tune in 20 from the British, Dutch and German collections as starting points. We set the main cutoff using searches that started elsewhere.

## Results

In those searches, backwards tunes matched 97% as often as the originals at 16 bits. At 32 bits, that fell to 4.1%. No invented tune matched at 32 bits.

Two Chinese tunes matched songs from Kentucky and Maine. A smaller sample of reversed Chinese tunes yielded one match. Older Japanese folk songs yielded no Western matches.

Modern Japanese songbooks yielded 1.52 Western matches per million pairs and none backwards. Some strong Western matches were Galician tunes listed in two collections.

## Discussion

Familiar turns of melody survive reversal. Chance could explain both Chinese matches with Western songs. China and Japan had known contact. Five distinct pairs were too few to interpret.

We tried four versions of the method. Our test on modern Japanese songbooks failed when invented tunes alone set the cutoff. Songs marked as foreign matched Western tunes 1.9 times as often as the others. We had required at least three times.

Before seeing the main results, we changed the rule. Both backwards and invented tunes had to match at most 5% as often as the originals. The songbook cutoff rose to 27 bits. The ratio rose from 1.9 to 27. The same backwards tunes helped set the main cutoff and estimate chance.

At 32 bits, we found Western matches for only about 16% of songs marked as foreign. We could miss short or heavily changed tunes. The older Japanese songs lacked rhythm data. We searched just 285 Turkish and 244 Sioux songs. We should repeat the test on larger independent collections with rhythm data.

An AI read the research notes and catalogue entries. No specialist checked that reading.

AI agents (mainly Claude) did this analysis and an AI drafted the entry. No specialist has reviewed it. A longer write-up is at <https://explore.xhelio.ai/folk-tunes/>.
