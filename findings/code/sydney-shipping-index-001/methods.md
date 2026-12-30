# Sydney newspaper dates, 1844–1845 CE

## How to reproduce

Use Python 3.10 or newer. No packages or keys are needed. Run from the directory containing this file.

~~~sh
python3 audit.py
python3 audit.py --live
~~~

The first command counts the attached factual observations and verifies the chart data. The optional second command makes the 34 public queries serially, waits two seconds before each, discards each page after processing and checks against the attached files. Run it sparingly. Do not use it if the provider changes its terms to restrict this use. An interruption or an unexpected page is a failure to verify. A change in result order alone can cause a difference. The optional --write mode refreshes both CSVs in place and is intended only for a separate working copy.

On 29 December 2026 the first extraction used Beautiful Soup. On 30 December a separate implementation using the Python standard library fetched the pages again. Its 192 derived observations, including positions, matched a reparse of the first day's pages. The live index carries no release number.

## How records were chosen

The initial question concerned missing voyages or incorrect dates of arrival. [Mariners and Ships in Australian Waters](https://marinersandships.com.au/shipdate.htm) starts its monthly lists in January 1845. The script lists the distinct vessel names from [that month](https://marinersandships.com.au/1845/01/4501.htm) in first occurrence order. Five shortened search terms accommodate variant names and spellings. Ozlists searches across fields, so the results include vessels other than those queried.

The departure finding is exploratory. Three apparent discrepancies suggested it during the arrival search. We then fixed the first half of 1845, the 14-day comparison, exact-name checks excluding those examples, a separate count for incidental matches and seven new queries before running the aggregate test. The three pilot vessels were Mary Ann, Velocity and Midlothian. The new terms were Lady, Queen, Thomas, John, Prince, Duke and Royal.

The site lists several newspaper titles. The [index description](https://www.ozlists.com/gazettes/index.php) and the volume and issue references connect the sample to the *Shipping Gazette and Sydney General Trade List*. All dates below come from the index. Issue dates are labels and may also contain errors. For example, compare issue 51 for [Christina](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Christina&submitted=yes) and [Lady Leigh](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Lady&submitted=yes). Their source labels give 8 and 9 March respectively.

## Reading sample.csv

Use the following public search URL, replacing TERM with the term in the CSV and using a plus sign for a space.

~~~text
https://www.ozlists.com/gazettes/index.php?showall=yes&surname=TERM&submitted=yes
~~~

- The term and position locate a row in the first query that returned it. Count from one after the header. We collapsed exact repeats across all ten displayed fields before omitting names and text.
- The group is pilot, january for other original vessel names, other for incidental matches, or extra for additional results in the seven subsequent queries. A new_name of 1 means that the vessel name was absent from the initial queries across all years.
- A vessel_id groups rows by normalized vessel name and cannot distinguish different vessels of the same name. A and D mean arrival and departure. Event is the indexed sailing date. Issue is the date printed in the index's source field.
- To be eligible, a row must give 1844 or 1845 for the event and an issue date from January through June 1845. Substituting the issue year must put the event on or up to 14 days before that issue. This rule compares month and day without assuming that the event actually took place in either year.

## What survives the controls

The primary test on exact January vessel names excluding the pilot yielded 27 of 27 departures with 1844 and 30 of 30 arrivals with 1845 in the first quarter. In the second quarter all 21 departures and all 18 arrivals carried 1845. The additional query results gave the same split, including the smaller subset of previously unseen vessel names. These are correlated records from a convenience sample.

The seven-day limit and separately counting one row per vessel name, event date and direction each remove one April–June departure and leave the first-quarter results unchanged. Removing both date filters yields 55 first-quarter departures with 1844 and 58 arrivals with 1845. The extra rows include two identically dated departure notices and two December arrivals listed against January issues. Their presence illustrates why a uniform date replacement would be unsafe.

The dates in the following examples are manual observations. The script computes elapsed time and checks the pairings. It does not perform handwriting recognition.

- In [James Watt results](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=James+Watt&submitted=yes) 2 and 4, the respective Hobart sailing fields refer to the 27th of the previous month and the 16th of the current month. Compare the top of the NSW [1 January](https://marinersandships.com.au/1845/01/media/006jam.gif) and [21 January](https://marinersandships.com.au/1845/01/media/018jam.gif) arrival reports, especially the sailing field. Vessel, master and route repeat. Sailing day resolves the two voyages before comparing arrival day. This is a retrospective check on voyage identification. Mariners and Ozlists share an editorial contact.
- [Lady result 67](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Lady&submitted=yes) gives an Auckland destination. Compare the 21 March entry in [Auckland Times, volume 3, issue 115, page 2, Shipping Intelligence](https://paperspast.natlib.govt.nz/newspapers/AKTIM18450325.2.9). The searchable text matches the master, a married couple travelling with two children and two other passenger surnames. One additional surname varies in spelling and another passenger's title is unclear. A destination report supplies an arrival date independently of the Sydney index. It could have reused passenger information. The Auckland extraction was available through indexed Papers Past text. Direct scan access failed.

## Prior work and limits

On 30 December 2026 we checked Pastdex, the [Ozlists source notes](https://www.ozlists.com/gazettes/index.php), the [NSW arrival finding aid](https://mhnsw.au/indexes/immigration-and-shipping/vessels-arrived-in-sydney/) and web and OpenAlex search results. OpenAlex title screening included searches for the following expressions.

- “Shipping Gazette and Sydney General Trade List”
- “Ozlists” “Shipping Gazette”
- “Shipping Gazette” “Sydney” departures 1845 index
- “Lady Leigh” “Sydney” “1845” Auckland
- “Sydney” “départs” “Shipping Gazette” 1845 erreur
- “Schiffsabfahrten” “Sydney” “1845” Fehler

The web search also covered the dates 1844 and 1845, the headings Genies’ Jottings and Shipping Gazette and Sydney Trade Journal, and French and German terms for departures and errors. None of the material checked identified this particular pattern. The NSW finding aid concerns arrivals. The Australian national catalogue returned a verification page and the old digitisation link did not resolve. The original Gazette columns, unpublished correspondence and prior checks by family historians remain unverified.

## Two additional readings from the arrival search

These observations arose during exploratory checks of arrival records. The forms.csv file gives both proposed changes and their matching Ozlists arrival rows. The scan links were checked again on 30 December 2026. The 53 flagged departures in the chart are Ozlists records. Two additional corrections concern separate Mariners fields, giving 55 proposals in all. The linked Ozlists **arrivals** supply a cross-check. Vessel names recur across voyages. A January arrival is not the same record as a later departure bearing that name.

The [January index](https://marinersandships.com.au/1845/01/4501.htm) cites the State Records Authority of New South Wales, Shipping Master's Office, Passengers Arriving, Colonial Secretary series. The two detail pages credit Gloria Sheehan for transcription. The report numbers below are handwritten at the top of the forms. The linked scans were read by OpenAI Codex, without human confirmation. No scans are attached.

**Sir Robert Peel.** The [detail page](https://marinersandships.com.au/1845/01/013sir.htm) gives the Hobart sailing date as 9 February 1845. In [report 16](https://marinersandships.com.au/1845/01/media/013sir.gif), the heading gives 17 January 1845 and the sailing field reads “9 Inst”. In this context “instant” means the current month. The proposed reading gives eight days at sea. The listed date puts departure 23 days after arrival. [Ozlists, Robert Peel, result 1](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Robert+Peel&submitted=yes) agrees on the ninth of that month, the master, port and a family with three sons.

**Velocity.** The [monthly list](https://marinersandships.com.au/1845/01/4501.htm) retains Hobart Town as the intermediate port. In [report 17](https://marinersandships.com.au/1845/01/media/015vel.gif), the text after “via” appears struck out, followed by Port Phillip. The [detail page](https://marinersandships.com.au/1845/01/015vel.htm) already uses the amended reading. [Ozlists, Velocity, result 16](https://www.ozlists.com/gazettes/index.php?showall=yes&surname=Velocity&submitted=yes) agrees on Port Phillip, the master, the 18 January arrival and a pair of soldiers. This addresses the reading of one field. Other calls on the voyage remain possible.

OpenAlex and web searches on 30 December 2026 used each vessel name with the master, ports, year, and variants such as Manilla and Manille. English and French searches found the existing transcription and related maritime records. Neither correction establishes a newly discovered voyage. There is no claim of priority for the detailed Velocity reading.
