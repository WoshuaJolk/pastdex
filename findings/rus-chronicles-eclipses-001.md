---
id: "rus-chronicles-eclipses-001"
name: "PSRL Vols. 1 to 3 (Laurentian, Hypatian, Novgorod First Chronicles)"
batch_count: 51
short_description: "JPL DE422 audit of 51 medieval Rus' eclipse and sky-veil records, with Michell & Forbes (1914) errata"
claim: "Across the Laurentian, Hypatian, and Novgorod First Chronicles (1064 to 1430 CE), 37 of 38 solar eclipse records are compatible with locally visible eclipses under JPL DE422 and HMNAO 2021 Delta T, while exact Danjon lunar U3 geometry flags a below-horizon tension in Novgorod's 1150 March 15 record and isolates three textual discrepancies in Michell & Forbes (1914)."
claim_type: "correction"
kind: "re-dating"
topic: "ideas"
subjects:
  - "Medieval (European)"
  - "Slavic (language)"
  - "Chronicles"
  - "Solar eclipses"
  - "Lunar eclipses"
categories:
  - "astronomical-dating"
  - "documents"
status: "candidate"
vouched_by: null
location: "none"
region: null
provenance: "documented"
provenance_note: "Published critical editions of medieval manuscripts held in public state archives since before 1970: Laurentian Codex (1377, National Library of Russia, F.p.IV.2, PSRL Vol. 1, Karsky 1926-1928), Hypatian Codex (c. 1425, Library of the Russian Academy of Sciences, 16.4.4, PSRL Vol. 2, Shakhmatov 1908), and Novgorod First Chronicle Synod MS (13th-14th c., State Historical Museum, Sin. 786) and Commission MS (15th c., SPbII RAN, Nasonov 1950)."
human_remains: false
exposes_living_people: false
tested_on: "Nothing was held out. This is an astronomical dating and primary-text concordance audit, not a decipherment."
discoverer: "Ricardo Pinho (@rpinho)"
discovered_date: "2026-12-29"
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
  - "RNB F.p.IV.2 (Laurentian Codex, PSRL Vol. 1)"
  - "BAN 16.4.4 (Hypatian Codex, PSRL Vol. 2)"
  - "GIM Sin. 786 (Novgorod First Chronicle, Elder Synod MS)"
  - "DOI: 10.5281/zenodo.25773816"
summary_rows:
  - label: "Corpus scope"
    value: "38 solar, 10 lunar, and 3 sky-veil records (1064 to 1430 CE)"
  - label: "Local solar visibility"
    value: "37 of 38 compatible (23 unique eclipses, 23/23 matched in NASA 5MCSE)"
  - label: "Severity vs. magnitude"
    value: "City-level rho = 0.54 (p = 0.0018); stratified event permutation p = 0.135"
  - label: "Michell & Forbes (1914) audit"
    value: "3 textual discrepancies vs. Nasonov (1950), 4 calendar-style shifts, 3 MS errors"
  - label: "Lunar U3 tension"
    value: "Novgorod 1150 Mar 15 set at -2.16 deg before totality ended"
  - label: "Zenodo DOI"
    value: "10.5281/zenodo.25773816"
viewer_data:
  table:
    columns:
      - "Record"
      - "Primary text vs. M&F (1914)"
      - "JPL DE422 + HMNAO 2021"
    rows:
      - - "S12 (Novgorod AM 6639)"
        - "Nasonov: March 30; M&F prints March 20"
        - "1131 Mar 30 solar eclipse, VisMag 0.62 at Novgorod"
      - - "S16 (Hypatian AM 6670)"
        - "August 17, Thursday (AM 6670 = 1162 CE)"
        - "Unresolved: no Aug eclipse in 1161-1163; Berezhkov proposes 1162 Jan 17 (0.64)"
      - - "S21 (Hypatian AM 6695)"
        - "Stars in Galich; nobody saw it in Kiev (Sep 15)"
        - "1187 Sep 4: Galich 1.01 (total) vs. Kiev 0.95 (observational tension)"
      - - "S26 (Novgorod AM 6779)"
        - "Nasonov: mid-morning / Sunday; M&F prints Wednesday"
        - "1270 Mar 23 (Sunday), VisMag 0.90 at Novgorod (Ultra-March)"
      - - "L03 (Novgorod AM 6657)"
        - "Recorded as February, recovered during matins"
        - "1150 Mar 15 peaked 05:23 (+4.6 deg) but Danjon U3 set at -2.16 deg"
      - - "L07 (Laurentian AM 6715)"
        - "February 3, St. Simeon's Day (winter of AM 6715)"
        - "1208 Feb 3 total lunar eclipse, umb 1.71, Alt +30.4 deg at Vladimir"
      - - "L08 (Novgorod AM 6767)"
        - "Printed under 1259; followed by winter/autumn"
        - "3 candidates: 1258 Nov 12 (total, Samalas), 1258 May 18 (total), 1259 Nov 1 (partial)"
      - - "L09 (Novgorod AM 6868)"
        - "Nasonov: covered with dark blood; M&F omits blood"
        - "1360 Nov 23 total lunar eclipse, umb 1.11, Alt +10.6 deg, U3 +13.60 deg"
      - - "V01-V03 (1223, 1384, 1430)"
        - "Multi-day darkness and falling birds"
        - "1223 and 1430 explicitly cite forest/soil fires (confounder for 1384)"
    mark:
      - 1
      - 4
      - 5
      - 8
    caption: "Selected highlights from the 51-record primary-text concordance across PSRL Vols. 1 to 3 (1064 to 1430 CE)."
reproduce:
  command: "./fetch_data.sh && .venv/bin/python scripts/build_master_audit.py && .venv/bin/python scripts/verify_ephemeris.py"
  files: []
  repo: "https://github.com/rpinho/history/tree/main/chronicles_astronomy_audit_2026"
  data_inputs: "JPL DE422 ephemeris (de422.bsp), HMNAO 2021 Delta T table (hmnao_a_2021.eop), NASA Five Millennium Catalog of Solar Eclipses (5MCSEcatalog.txt), eVolv2k_version4 (Sigl & Toohey 2024, DOI 10.1594/PANGAEA.971968), digitized PSRL Vols. 1-3 on litopys.org.ua, and Michell & Forbes (1914) on Internet Archive."
credit:
  observed_by: "Medieval Rus' chroniclers (Laurentian, Hypatian, and Novgorod First Chronicles)"
  measured_by: "Ricardo Pinho (@rpinho) with AI coding and blind-referee agents (Gemini, Claude Opus, GPT-6.3 Astra)"
  found_by: "Ricardo Pinho (@rpinho)"
contact: "https://github.com/rpinho/history"
data:
  source: "Digitized critical editions of PSRL Vol. 1 (Karsky 1926-1928), PSRL Vol. 2 (Shakhmatov 1908), and PSRL Vol. 3 (Nasonov 1950) via litopys.org.ua; Michell & Forbes (1914) via Internet Archive; JPL DE422; HMNAO 2021; NASA 5MCSE; eVolv2k_version4 (PANGAEA.971968)."
  release: "v5 (final), DOI 10.5281/zenodo.25773816"
  license: "CC BY 4.0 (derived concordance, code, and tables; public-domain primary texts and ephemerides retain their original terms)"
  usage_rules: "Derived tables and normalized excerpts are released under CC BY 4.0."
known_check:
  date: "2026-12-29"
  sources:
    - "D. O. Svyatsky (1915), Astronomicheskie yavleniya v russkikh letopisyakh (Russian)"
    - "A. N. Vyssotsky (1949), Astronomical Records in the Russian Chronicles from 1000 to 1600 A.D. (English)"
    - "N. G. Berezhkov (1963), Khronologiya russkogo letopisaniya (Russian)"
    - "F. R. Stephenson (1997), Historical Eclipses and Earth's Rotation (English)"
    - "S. Guillet et al. (2023), Nature 616, 90-95 (PMC10076221, English)"
    - "A. V. Zhuravel (2010), Aki mesyats v nebesi (Russian)"
  result: "Checked in English and Russian. Prior scholarship already cataloged individual eclipses using Oppolzer's 1887 Canon (Svyatsky 1915, Vyssotsky 1949), established March vs. Ultra-March chronology (Berezhkov 1963), used selected totalities for Delta T (Stephenson 1997), and linked 1258 to Samalas (Guillet et al. 2023, Zhuravel 2010). This entry contributes a reproducible JPL DE422 + HMNAO 2021 (+/-3 sigma) and +/-100 km computational synthesis, a machine-readable primary-text concordance, an explicit Danjon U3 check, a structured Michell & Forbes (1914) errata taxonomy, and a multiplicity-stratified statistical audit."
reported_to: "not yet"
community_contact: null
---

## What we audited

We extracted every solar eclipse (n = 38), lunar eclipse (n = 10), and multi-day sky-darkening or wildfire-smoke record (n = 3) from the primary codices of the three foundational medieval East Slavic chronicles (1064 to 1430 CE): the Laurentian Codex proper (PSRL Vol. 1, 852 to 1305 CE), the Hypatian Codex (PSRL Vol. 2, 852 to 1292 CE), and the Novgorod First Chronicle (Nasonov 1950 / PSRL Vol. 3, Elder Synod and Younger Commission recensions, 1016 to 1446 CE). Non-eclipse atmospheric optical signs (1102, 1104, 1137, 1141, 1142, and 1230 May 10) and the separate 15th-century Academic continuation (1305 to 1419 CE) are documented in an explicit exclusion table in the linked report.

All 51 normalized primary-text excerpts were extracted programmatically from non-apparatus chronicle body paragraphs and evaluated with **JPL DE422** and **HMNAO 2021 Delta T** across an 11-point +/-3 sigma uncertainty grid, plus +/-100 km spatial sensitivity for solar eclipses and numerical Danjon (`1.01 * pi_moon`) U3 contact solving for total lunar eclipses.

## Key findings

1. **Local solar visibility (37 of 38 compatible):** Thirty-seven of 38 solar records (23 unique eclipses, 31 unique city-eclipse pairs) match solar eclipses locally visible at the chronicler's nominal site (VisMag 0.35 to 1.02; 23/23 matched on exact Julian date in NASA 5MCSE). One record (S16, Hypatian AM 6670, August 17 Thursday) has no solar eclipse near August 17 in 1161 to 1163 and remains unresolved (Berezhkov 1963 proposes month corruption for 1162 January 17, VisMag 0.64 at Kiev).
2. **Qualitative severity vs. local magnitude:** Grouping the 31 deduplicated city-eclipse records into three pre-defined textual tiers gives city-level Spearman rho = 0.54 (p = 0.0018, ignoring within-event dependence) and Mann-Whitney U = 113.0 (one-sided p = 0.0037) for Tier 3 vs. Tiers 1-2. Across the 23 independent eclipse clusters, unrestricted permutation gives p = 0.021 while a multiplicity-stratified permutation gives p = 0.135 (sensitive to reporting multiplicity and coding rules). On 1187 September 4, Hypatian reports stars in Galich (VisMag 1.01, total) but non-observation in Kiev where DE422 gives VisMag 0.95 (an observational tension, plausibly cloud cover).
3. **Michell & Forbes (1914) discrepancies vs. Nasonov (1950):** Separating textual discrepancies from calendar-style shifts isolates three translation/typesetting discrepancies already reflected in Vyssotsky (1949): 1131 "March 20" vs. Old East Slavic `марта въ 30` (March 30); 1270 "Wednesday morning" vs. `средѣ утра` (mid-morning; Younger MS explicitly gives Sunday); and 1360 "dark covering" omitting `кровию` ("with blood"). Four further Novgorod entries reflect mechanical AM - 5508 shifts (1236, 1258 [conditional on 1258 ID], 1270, 1386), and three reflect inherited manuscript date slips (1187 Sep 9, 1423 for 1424, and 1149 Feb for 1150 Mar 15).
4. **Lunar eclipses and eVolv2k v4 (Sigl & Toohey 2024):** Exact Danjon U3 contact geometry shows that on 1150 March 15 (L03), the Moon set at -2.16 deg before totality ended, conflicting with Novgorod's reported recovery during matins. For Novgorod AM 6767 (L08), we document three competing Novgorod-visible candidates: 1258 November 12 (total, Samalas aftermath, favored by "that same winter/autumn"), 1258 May 18 (total), and 1259 November 1 (partial, no year shift). Multi-day darkness records with falling birds in 1223 and 1430 explicitly cite burning forests and soil, flagging regional wildfire smoke as a confounder for 1384.

## Verification and review

An independent zero-shared-code verifier (`scripts/verify_ephemeris.py`) passes 6 of 6 checks (51/51 non-apparatus excerpts, 23/23 NASA 5MCSE dates, 5/5 NASA greatest-eclipse diameter ratios to < 0.003, 4 city-level DE422 magnitudes to < 0.0002, Danjon U3 altitudes for L03 and L09 to < 0.05 deg, and multiplicity-stratified permutation). Two independent cross-lab blind AI referees (GPT-6.3 Astra and Claude Opus) audited the v5 release and both returned `VERDICT: ACCEPT`. No human medievalist specialist has yet vouched for this entry (`status: candidate`).
