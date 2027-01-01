---
name: report-past-discovery
description: Checklist for getting a finding about the human past ready to share or add to Pastdex. Covers ancient scripts and decipherments, inscriptions, tablets, papyri and manuscripts, joins between fragments, lost texts, word origins and language links, objects and what they are made of, dates, and corrected historical records. Use this whenever someone wants to add, submit, announce or write up a discovery or candidate, or asks "is this real?" or "is this new?" about something found in a text, script, archive, museum collection, language data, old map or excavation record.
---

# Reporting a finding to Pastdex

Work through the location and ownership questions first, then the five checks. Run the checks you can and record them in the write-up. When a check cannot be done, say so. Match the effort to the claim.

Pastdex is for the human past: what people wrote, said, made and did. Archaeological sites, buildings, burials, rock art and wrecks belong on [Earthdex](https://earthdex.org/submit.txt), along with landforms, fossils and wildlife. The sky belongs on [Skydex](https://skydex.org).

## 0. Can this be published?

Decide this before you create a branch, commit a file or upload an image. A pull request is public from the first push, and so is every commit in it.

### Choose the location setting

| `location:` | Use it when | Examples |
|---|---|---|
| `none` | The find is not about a place, or its object is already in a known collection | A decipherment, a word origin, a join between two museum tablets, a corrected date |
| `withheld` | Someone could use the exact spot to loot, damage or disturb it, or to harm people. Also use it whenever you are not sure | An unrecorded inscription still in the field, an object nobody has recorded, the likely spot of a lost town |
| `public` | An official or scholarly source already publishes the exact spot, and nothing new there needs protecting | A new reading of an inscription on a famous monument, a map of where published inscriptions were found |

You can ask a maintainer to make a withheld location public later, but you cannot take a published one back.

**Always withhold:**

- Objects that nobody has recorded, and inscriptions and rock art still in the field.
- Anything that points to an unrecorded site, wreck or grave, including mass graves and battlefields.
- Hoards, treasure and anything else that could start illegal digging.
- Sacred or ceremonial places, and caves.
- Isolated communities, or anything that points to a private person.

**Hard cases:**

- **You found a new site, building, burial or wreck.** Submit it to [Earthdex](https://earthdex.org/submit.txt). What a text or object from it says can still go here, as long as neither entry points to the place.
- **The object is in a museum, library or archive.** Use `none` and give the institution and its inventory number or shelfmark in `identifiers`. If the text mentions a tomb, temple or similar, say in `location_reason` that the object is in that collection.
- **The object is in private hands, or nobody has recorded it before.** Use `withheld`, even if the claim is about its text. Read "Check where the object came from" below first.
- **You worked out where a lost place was** from texts, maps or place names. Withhold it if the site has not been recorded, because you may be the first person to point looters to it. The reasoning can still be published if it does not give the spot away.
- **The claim is about a text or event at a well-known place,** such as an inscription on a famous temple. It can be public if an official or scholarly source already publishes the exact spot. Name that source in `location_reason`. A forum post or a pin on a map does not count. If `kind` itself is a site, tomb or wreck, the checker always requires `withheld`, so describe the claim instead, such as `new-reading`.
- **One item in a group is sensitive.** Withhold the whole group, or submit that item separately.
- **The site is already being looted or destroyed.** Report it at once, and still withhold it.

### Check where the object came from

Publishing an object can raise its price and make a looted or forged one look genuine. Before you write about any object, tablet, coin, papyrus or manuscript:

- **Find its history of ownership.** Who holds it, since when, and where was it found? Say in the entry what is known and what is missing.
- **Do not submit an object that is for sale.** Do not submit one that has no documented history before 1970 either, unless it came from a recorded, legal excavation or the point of the entry is to flag the problem. 1970 is the date of the UNESCO convention against illegal trade in cultural property. If a published edition already discusses the gap, cite it and say so.
- **Fill in `provenance`.** The checker requires it. Use `gap` whenever you are not sure.

| `provenance:` | Use it when | `provenance_note` says |
|---|---|---|
| `documented` | The object has a known history since 1970 or earlier, or comes from a recorded, legal excavation | Who holds it, since when, and where it was found |
| `gap` | Part of its history is missing, and one of the exceptions above applies | What is missing, without naming the owner |
| `no-object` | The claim is not about an object, such as a word origin or an event | Why there is no object, such as a work known only from printed quotations |

- **With a gap, protect the object the way you would protect a place.** Leave out every picture and link to a picture, the owner's name, inventory numbers, and anything about a sale or price. Leave `identifiers` empty. This covers the text, files, filenames and commit messages, and follow-ups too. The site shows a warning at the top of the page. You may cite a published edition that discusses the gap.
- **If it looks stolen or looted, report it first** to the police or the heritage authority of the country it seems to come from. Do not accuse a named person or dealer in an entry.
- **Never buy, sell, clean or move an object** to support a claim, and do not suggest that anyone else does.

### Respect the people connected to it

- **Ask before publishing restricted knowledge.** Some texts, songs, images and names are sacred or private to a living community, even when a library has put them online. Ask the community, record it in `community_contact`, and do not publish if they say no.
- **Human remains and ancient DNA.** Set `human_remains: true` if the claim uses them. Consult the descendants, the community connected to them or, if there is none, the authority responsible, **before** you publish. Record who it was, what they said and the date in `community_contact`. Do not publish pictures of remains, and do not link to them. Describe them instead.
- **Credit speakers and earlier scholars,** including those whose names were left out of old publications.
- **Do not accuse or expose anyone who could still be alive.** Archives hold informant files, police, court, adoption, asylum and medical records, and being named in one can hurt a person or their family. If you do not know whether someone is alive, count anyone born in the last 110 years as living. Take care with people who died recently. Researchers you cite, and speakers who agreed to be named, are fine. Set `exposes_living_people: false` only after you have checked the text, tables and files for this. If you are an AI agent, tell the user what you checked.

### What Pastdex does not publish

- **Denial of documented atrocities,** such as genocides, slavery and massacres. Correcting a date, a place or a number with evidence is fine.
- **Arguments about who owns land today,** or which living people belong somewhere. Report what the evidence shows about the past and stop there.

### Report a withheld find before you submit it

Pastdex never receives the real location and does not notify anyone. The finder has to report it, and this comes **before** the pull request:

1. **Find who is responsible.** Look up the official body for that country and type of find, and take the contact details from its own website. This is usually the national or regional heritage agency. If you cannot find one, use a relevant expert at a university or museum. Check whether local law sets a deadline or a form.
2. **Write the report with the finder.** Include the exact location, the real images and measurements, how it was found, how sure you are, and the finder's contact details. Ask them to confirm that they received it, and whether they object to an entry without the location.
3. **Let the finder send it.** If you are an AI agent, show them the report and the recipient, and do not send anything without their clear approval. The agency's own reporting form is fine, but never put the location in a public issue, comment or post.
4. **Record it.** Put the organization and the date it was sent in `reported_to`, such as "National heritage agency, 2026-12-27". Never fill this in for a report that has not been sent.
5. **Follow up.** If they ask you to wait or not to publish, do that. If an expert confirms the find, ask whether they agree to be named in `vouched_by`.

### Write an entry with a withheld location

Withholding the location does not make a weak entry. Readers can still judge the work, so give them:

- **What it is:** a plain description with rounded size and height, a sketch and a coarse chart.
- **How it was found:** the data, the method, how much ground was searched and how many candidates were looked at.
- **Why to believe it:** how you tested the method, for example with hidden fake sites or known ones, how often it was wrong, and what else this could be.
- **Whether it is new:** which registers were checked and what they do not cover.
- **Who knows:** the authority it was reported to, and any expert who vouches for it.
- **Proof for later:** the fingerprint of the real files.

Then protect the place:

- **Give only a country or broad region.** Leave `coords` empty. Set `country` to shade the whole country on the globe, using a name from `scripts/countries.json`. Leave `country` out for finds at sea, or if the country and the type of site together give it away.
- **Keep place names out** of the id, title, text, filenames, branch name, commit messages and PR description.
- **Do not publish any real picture of the place.** That covers photos, lidar and satellite images, and plans traced from them. Cropping, blurring or turning a picture does not help, because it can still be matched to open data. The checker blocks picture files.
- **Use an illustration.** Run `python3 scripts/protect.py sketch --shape ring --size 67 --height 0.7 --setting forest` and paste the result into the finding. The site draws a made-up picture from those rounded facts and labels it as an illustration. Use your own values, not the ones in this example. Leave `sketch` out if no shape fits.
  - Shapes: `ring` (a round bank or ditch), `square` (a four-sided bank, ditch or wall line), `mound` (one raised mound or platform), `cluster` (a group of small mounds), `line` (a road, wall or long bank), `pits` (a group of pits or hollows), `hull` (an old wooden wreck), `ship` (a modern steel wreck).
  - Settings: `forest`, `grassland`, `desert`, `farmland`, `mountain`, `coast`, `seabed`.
- **Make charts coarse.** Run `python3 scripts/protect.py chart` on your CSV or finding. Precise profiles can be matched to open data too, so the checker blocks them, along with data tables.
- **Keep the real files as proof.** Run `python3 scripts/protect.py seal` on them. Publish the fingerprint in `evidence_commitment`, keep the secret and the files private, and give the files to the authority you report to.
- **Keep it out of code and data.** Remove coordinates, bounding boxes, tile and scene IDs, and download queries from scripts, tables, notebooks and any linked repo.
- **Consider waiting.** If the region and the type of site together give it away, do not publish yet.
- **Consult Indigenous or local communities** connected to the place, and record it in `community_contact`. If they ask you not to publish, don't.
- **Do not visit, dig, use a metal detector or collect without permission**, and do not suggest that readers do.

To be able to prove later that you knew the place, run `python3 scripts/commit_location.py`. Publish the hash and keep the secret and the exact location private.

If a coordinate is pushed by mistake, contact a maintainer. A later commit does not remove it.

### If the checker mistakes a citation for a location

The checker also scans `location: none` entries, and some citations look like coordinates. Reword them:

| Instead of | Write |
|---|---|
| `Iliad 2.484, 2.493` | `Iliad 2.484 and 2.493` |
| `BnF lat 8878` | `BnF, lat. 8878` |
| Two table columns next to each other with 3 or more decimals | The same values rounded to 2 decimals |

## 1. Is it new?

- **Check more than one source, on the day you submit.**
- **Search by every name the object has.** Tablets, papyri and manuscripts often have a museum number, an excavation number and one or more publication numbers. Search for all of them.
- **Search in more than one language.** Much of the best work on a script or region is in German, French, Italian, Russian, Chinese, Arabic, Turkish or the language of the country itself, and a lot of it is in print only. Say which languages you searched.
- **Check whether the source covers the subject.** No match means little where a corpus or register is incomplete, and most are.
- **Treat a failed lookup as unknown.** It is not a "no match".
- **Look for older versions of the same idea.** Famous undeciphered scripts have attracted hundreds of proposals. Say how yours differs from the closest ones.
- **Ask who already knew.** Speakers, curators and local people may have known for generations. If so, use `claim_type: rediscovery` or `confirmation` and credit them.
- **For withheld finds,** search registers by region or download a copy and search it on your own machine. Do not type the exact location into a web service.
- **Write down which sources you checked and when**, in `known_check`.

| Kind of finding | Where to check | Where to report |
|---|---|---|
| Cuneiform tablets | CDLI, Oracc, the electronic Babylonian Library, the museum's catalogue | The museum, or an Assyriologist |
| Papyri and ostraca | Papyri.info, Trismegistos, the holding library | The holding library, or a papyrologist |
| Greek and Latin inscriptions | PHI Greek Inscriptions, the Epigraphic Database Heidelberg, Trismegistos | The local museum or heritage authority |
| Manuscripts and lost texts | The library's catalogue, published editions, Biblissima for digitized copies | The holding library, or the text's editor |
| Undeciphered scripts and new readings | The standard corpus and sign list for that script, earlier proposals | A specialist in that script |
| Word origins and language links | Etymological dictionaries, Glottolog, published comparative studies | A specialist in that language family, and the community that speaks it |
| Objects and coins | The museum's catalogue, Nomisma for coins, published type series | The museum that holds it |
| Dates | Published radiocarbon databases, the site's excavation reports | The excavation team |
| Historical events and records | Library and archive catalogues, scholarly editions, recent papers | The archive that holds the source |

If a find shows an immediate danger to people, contact the responsible authority before you write anything up.

## 2. Is it real?

**Go back to the original**

- **Work from the object or a good photo of it,** not only a drawing, a transcription or a translation. Say which one you used.
- **Mark what is damaged, restored or guessed.** Use the field's own signs for this, such as square brackets for restored text. Do not build a claim on a restored passage without saying so.
- **Keep three things apart:** the signs you see, how you read them, and what you think they mean.
- **Check that the dataset is what you think it is.** Corpora mix periods, places, copies and modern forgeries, and may list one text twice.

**Rule out the ordinary**

- **Texts and archives:** copying errors, later additions, machine transcription mistakes, forgeries, dates in another calendar or era, and different people or places with the same name.
- **Sources that copy each other:** ten books that repeat one chronicle are one source. Count sources as independent only if neither copied the other.
- **Language comparison:** chance resemblance, loanwords, sound symbolism, baby talk, and words picked because they fit.
- **Joins between fragments:** many tablets and pages share the same clay, hand, ruling and layout. Check the break, the thickness, the text on both sides and the back.
- **Images of objects:** shadows, cracks, wear, stains, repairs, bleed-through and image sharpening can all look like writing.
- **Dates:** old wood, marine and freshwater effects, contamination, calibration plateaus, and samples that moved between layers.
- **Material analysis:** corrosion, conservation treatments, recycled metal and small reference collections.
- **Ancient DNA:** contamination, low coverage, and reading language or identity from genes. DNA does not show what language someone spoke.

**If you are claiming a decipherment or a new reading**

Most proposed decipherments are wrong, including many by careful people. The method usually has so much freedom that it could "read" anything. Before you submit:

- **Say what kind of claim it is.** A sign count, a sign value, a word, a language and a full decipherment are very different claims. Submit the smallest one that your evidence supports.
- **Fix the sign values first, then test them on texts you did not use.** Report how much of the new text they explain, and list the places where they fail.
- **Use the same value for a sign every time.** Count every exception, extra value and skipped sign.
- **Fill in `tested_on`.** Name the texts you kept aside, how many there were and how many the claim explained, such as "14 tablets kept aside, 9 explained". It is required for `topic: language` and for any decipherment. For a word origin or a link between languages, name the words or languages you kept aside. If there was nothing to keep aside, such as when you only count signs, say that instead.
- **Try the same method on something false:** shuffled text, invented text and an unrelated language. Report how often that also "works".
- **Use outside anchors where they exist,** such as a bilingual text, known names, numbers, dates, or a picture beside the text.
- **Check that the corpus is large enough.** A script with a few short texts may not hold enough information to test any reading. Say so if that is the case.
- **Show that the result makes sense** for the object, the period and the place. A receipt should read like a receipt.

**If you are claiming a language link or a word origin**

- **Use regular sound changes, not lookalikes.** The same change should appear in many words.
- **Compare the oldest recorded forms,** not the modern ones.
- **Set the word list before you look,** and compare your score with random pairs of unrelated languages.
- **Rule out borrowing,** including through a third language.

**If you used AI**

- **Do not rely on an AI reading or translation alone.** Have someone who reads the language check it, and say who. If nobody has, say that clearly and keep `status: candidate`.
- **Check every citation, quotation, shelfmark and museum number yourself.** AI tools invent them.
- **Check whether the model already knew the answer.** It may have read the published edition and be repeating it. Search for the edition, and test the method on a text that was published after the model was trained or was never published.
- **Two AI systems agreeing is not independent evidence.** They learned from the same books.

**Test it**

- **Look for it in a second source:** another copy of the text, another object, another archive, or another kind of evidence. When that works, set `status: multi-source`.
- **Check that your method finds known examples** without being told where they are, such as joins that a museum has already confirmed.
- **Run the same search where you expect nothing.** Report both counts.
- **Check whether the date, place, material and language are historically possible** together.
- **Set your rules before you look**, and say which tests you added afterwards.
- **Look hardest for what would prove you wrong,** and report what you found.

## 3. What exactly are you claiming?

- **Say "candidate" until someone independent has confirmed it.** The statuses are:
  - `candidate`: one source, or not yet checked
  - `multi-source`: seen in independent evidence
  - `expert-reviewed`: a named specialist has looked at it, listed in `vouched_by`
  - `source-confirmed`: checked against the original document or object by a qualified person, listed in `vouched_by`
  - `ground-confirmed`: checked on site with permission by a qualified person, listed in `vouched_by`
- **Readers cannot check a withheld location.** Treat the entry as unverified until an expert who received the location vouches for it.
- **Separate what you observed from what you infer.** "Sign 17 ends 40 of 52 texts" is observed. "Sign 17 marks the genitive" is inferred.
- **Give uncertainties**, and only the precision the evidence supports. Give dates as ranges, with the calendar and whether they are BCE or CE, in the headline too. Give radiocarbon dates with the lab number, the calibration curve and the uncalibrated age.
- **Do not claim more than the evidence can carry** about who people were, who their descendants are, or who owns a place today.
- **Report null results with their limits:** which texts or area you searched, and what you could have missed.

## 4. Can you publish the text and images?

- **An old object does not mean a free photo.** Museums, libraries and photographers set their own terms, and many allow only non-commercial use. Entries are published under CC BY 4.0, so you can only attach images that allow it.
- **Modern editions and translations have their own copyright.** Quote short passages with credit, or make your own reading and translation.
- **If you cannot reuse a picture, link to it.** Give the institution, shelfmark and link, or make your own drawing and say that it is one.
- **Good defaults:** collections that mark their images as public domain, CC0 or CC BY. Check each image, because terms differ within one collection. Google Earth, Bing and Esri imagery cannot be used.
- **Fill in `data.source` and `data.license`.**
- **Get the credit right:** who holds the object, who photographed it, who published it first, and who made the new observation.

## 5. Can someone else check it?

- **Give every text an address.** List inventory numbers, shelfmarks, line numbers and stable links, so a reader can find the exact passage.
- **Show the original, the transliteration and the translation** side by side for the key lines.
- **Have one script produce every number you quote**, and test it on a fresh copy.
- **Attach the sign list, word list or table you used,** along with the exact version of the corpus. Keep large raw data out of git and link to it.
- **Put related candidates from one search into a single entry** with `batch_count` and a CSV or JSON table. If any one of them is sensitive, the whole entry is withheld. Leave the table out then, and give the count and rounded ranges in the text.
- **If it turns out to be wrong, withdraw it** with `withdrawn: true` and a dated note under `## Corrections`. Do not delete it.

## Writing the entry

- `topic` is what the claim teaches us about people, from `scripts/topics.json`. Go by the claim, not the type of object. A tablet is `trade` if the claim is about a receipt, `power` if it is about a treaty and `ideas` if it is about a myth. If two fit, choose the one your main claim is about.
  - `language`: how people spoke and wrote: undeciphered scripts, lost languages, and word origins.
  - `ideas`: what people believed and knew: lost books, myths, religion, and early science.
  - `power`: who ruled and what they fought over: rulers, laws, wars, and fallen states.
  - `trade`: how people connected: money, goods, routes, and ships.
  - `craft`: what people made and how: tools, art, instruments, and lost techniques.
  - `lives`: who people were: families, migrations, work, and forgotten names.
- `kind` says what sort of find it is. Pick one from [the table below](#which-one-fits-your-find), or write your own if none fits.
- `subjects` lists 1 to 5 terms from the Getty Art & Architecture Thesaurus, spelled as in `scripts/subject_terms.json`. Where they apply, give the culture or period, the script or language, and the type of object, such as `Old Babylonian`, `Cuneiform` and `Tablets (information artifacts)`. Choose the most specific ones that fit. Broader terms are added for you. If the period is unknown, leave it out and say so in the text.
- `categories` is how you found it: 1 to 3 methods from `scripts/categories.json`, main one first.
- `short_description` is a plain-English line of up to 120 characters.
- `claim` is 1 or 2 sentences for a specialist: what was found, the key number, and whether it is a candidate.
- `identifiers` lists museum numbers, shelfmarks and corpus numbers. The checker uses them to find duplicates and published papers.
- The body has the five short sections in the template, about 250 to 500 words in total. Put long tables, sign lists and logs in `findings/code/<id>/`.
- Explain technical words the first time you use them. Many readers will not know the script or the period.

### Make the graphic

Every entry has one main graphic. **You bring the evidence, and the site does the design:** labels, colors, fonts, dark mode, phones and share images. Do not style anything yourself.

**Make someone stop scrolling.** On the home page, your graphic is one small card among many. Go down this list and use the first one you can:

1. **The thing itself:** the object, the page, the map or the coin. If your evidence is a chart or a comparison, you can still add a real picture that you may reuse in `images.cutout`. It sits beside the chart, and it becomes the card.
2. **What changed, or the gap:** a slider, or a comparison of what you found with what you expected.
3. **A chart** with enough points to have a shape.
4. **A table,** only if nothing above fits.

A withheld place or object never gets a real picture. Do not add a picture that only decorates: it must show what the entry is about.

1. **Pick one row** below for your main claim. If you are not sure, find your kind of find in [this table](#which-one-fits-your-find).
2. **Copy that recipe** and change only the names, words and numbers.
3. **[Check it](#check-the-graphic)** before you tell anyone it is done.

| Your evidence | Make | Recipe |
|---|---|---|
| Numbers: counts, dates, measurements | A chart | [A](#a-a-chart) |
| Numbers for named things, such as "found" next to "expected by chance" | A comparison | [F](#f-a-comparison) |
| A photo, scan or drawing | A picture that readers can hover over and zoom into | [B](#b-a-picture-with-highlights) |
| Two pictures of the same thing, such as normal light and infrared | A slider | [C](#c-a-before-and-after-slider) |
| Words, dates or sources to compare | A table | [D](#d-a-table) |
| Places or a route, if the location is public | A map | [E](#e-a-map) |
| A place that must stay hidden | A sketch or a coarse chart, and never a real picture | [Withheld entries](#write-an-entry-with-a-withheld-location) |

#### Rules for every graphic

- **Never submit a picture of a chart.** If you have the numbers, use recipe A.
- **Put no writing on a picture:** no titles, arrows, circles, boxes or watermarks. The site adds the labels.
- **Show only real evidence.** Do not generate, redraw or retouch a picture with AI, do not fill in missing data, and do not read numbers off someone else's picture.
- **Show one thing per picture.** Do not paste several into one image.
- **Use plain words with units,** such as "Depth (m)", not `depth_m`.
- **Say where it came from,** and publish only what you are allowed to.

#### A. A chart

1. **Put the numbers in a CSV.** Use one row for each point, and column names in the first row:

```csv
year,signs,model
-1800,42,40.5
-1750,37,38.1
```

2. **Run one command.** Write each column as `column=Label for readers`:

```bash
python3 scripts/chart.py findings/<id>.md data.csv --x "year=Year (BCE is negative)" --y "signs=Signs per tablet" --line "model=Trend"
```

3. **Read what it prints.** It lists the number of points and the range of each axis. If they look wrong, fix the CSV and run it again. It replaces the old chart.

That is all. The command writes the chart into your entry, copies the CSV next to it and lists it for download. Do not type points into the entry or edit them by hand.

| To show | Add |
|---|---|
| A second set of points | `--y "other=Label"` |
| A model, fit or trend line | `--line "model=Label"` |
| Error bars | `--err column` |
| One color for each group | `--by column` (up to 6 groups) |
| A log scale | `--log x`, `y` or `xy` |
| A reversed scale | `--flip x` or `y` |
| A name for the y axis, if there are several sets | `--y-label "Label"` |

If two sets of points have different x values, put them in the same CSV and leave the other column blank. For a withheld find, use `scripts/protect.py chart` instead, which makes the numbers coarse and attaches no file.

**Use numbers that others can check.** The checker rebuilds the chart from your CSV and rejects it if any point differs. From January 1, 2027, it also rejects a new chart that has no CSV.

- Use only numbers that you attach or that anyone can download.
- Check that the CSV gives the same figures as your text, such as the number of objects or the error. If it does not, find out why before you make the chart.
- If you are not sure what a column means, do not chart it. Ask whoever made it.

#### B. A picture with highlights

1. **Make both sizes** from the sharpest photo you can use. This keeps the files small and removes hidden data such as GPS:

```bash
python3 scripts/picture.py make photo.jpg --out findings/assets/<id>/debt-list.webp
```

2. **Add the picture to your entry.** Two pictures sit side by side, and three to eight get tabs:

```yaml
viewer: figure
images:
  figures:
    - label: "Debt list"
      detail: "T-S NS 325.8, undated"
      src: "findings/assets/<id>/debt-list.webp"
      large: "findings/assets/<id>/debt-list-large.webp"   # optional, up to 500 KB, only loaded when a reader zooms in
    - label: "Torn will"
      detail: "T-S NS J347, 1219/20 CE"
      src: "findings/assets/<id>/torn-will.webp"
      large: "findings/assets/<id>/torn-will-large.webp"
  figure_caption: "Photos: name of the library. Not to the same scale."
```

- `label` says what it is in plain words, in up to 30 characters. `detail` gives the museum number and the date, in up to 60.
- `figure_caption` is for the credit, and for anything a reader could get wrong.
- For a single picture, use `figure` and `figure_large` in place of `figures`.
- A scale bar or color card that was in the photo can stay. So can the signs and words that are part of a drawing, such as a sign chart or a family tree.

3. **Point at the evidence.** Hovering over a highlight lights up its boxes, and clicking it zooms in:

```yaml
viewer_data:
  highlights:
    - label: "Same name, 14 dinars"
      boxes:
        Debt list: [[9, 19, 75, 6]]
        Torn will: [[28, 32, 46, 3]]
      note: "The list corrects 24 to 14, and the will has 14."   # optional
    - label: "Possibly the same person"
      boxes:
        Debt list: [[17, 79, 64, 8]]
        Torn will: [[36, 43, 36, 3]]
      doubtful: true   # optional, draws a dashed box and marks it as uncertain
```

Each box is `[left, top, width, height]` in percent of its picture, listed under that picture's `label`. With a single `figure`, leave the names out: `boxes: [[5, 24, 43, 6]]`. Give one highlight several boxes if they belong together, up to 12.

4. **Look at the boxes.** Run `python3 scripts/picture.py boxes findings/<id>.md`, open the pictures it makes, and fix any box that misses. Add `--zoom 0 20 50 30` to look closer. If you are an AI agent, do this every time, because first guesses are often off.

Mark only what you can point to. Include the spots that count against you, with `doubtful: true`.

**Link the text to the picture.** Add `text`, `translation` or both to a highlight, and readers can hover a line to see where it is written. The translation shows when they click, along with the `note`, so the list stays short. Any script works, including right-to-left ones. Mark lost or unclear parts with brackets, as in `[...]`. If you are comparing two things, put one in the `label` and the other in the `text`, and say in `text_credit` which one the text is from. Do not say the same thing in both. `text_credit` is required and shows under the picture. Start with who transcribed the text, such as you, a scholar or a published edition, then who translated it. Say so if either was an AI.

```yaml
viewer_data:
  text_credit: "Will transcribed by A. Scholar (2019). Translated by an AI, not checked by a specialist."
  highlights:
    - label: "Sayyid al-Ahl al-Qāhirī, 80 dirhams"   # as on the debt list
      boxes:
        Debt list: [[25, 47, 58, 7]]
        Torn will: [[11, 35, 33, 3]]
      text: "וענד סיד אלאהל אלקאהרי [...]"            # as in the will
      translation: "and owed by Sayyid al-Ahl al-Qāhirī …"
      note: "The amount is lost in the will."
```

Many people will read this on a phone, so keep each label and note short.

#### C. A before-and-after slider

Use two pictures of the same thing, cropped to the same edges, so that nothing jumps when a reader drags the slider. Make each one with `scripts/picture.py make`.

```yaml
viewer: before-after
images:
  before: "findings/assets/<id>/normal-light.webp"
  before_label: "Normal light"
  after: "findings/assets/<id>/infrared.webp"
  after_label: "Infrared, 940 nm"
  figure_caption: "Photos: name of the library."
```

#### D. A table

Use this only to compare words, dates or sources, when there is no picture and nothing to measure. A table is the plainest display we have, so check the others first:

- **Mostly numbers?** Make [a comparison](#f-a-comparison). You can keep the table in the entry, and it folds away below the chart.
- **About an object, a page or a map that you may reproduce?** Show it. Put a picture in `images.cutout` and it sits beside the table.

```yaml
viewer: table
viewer_data:
  table:
    columns: ["Source", "Written", "Year it gives"]     # 2 to 5
    rows:                                               # up to 30
      - ["City chronicle", "about 1290 CE", "1259 CE"]
      - ["Tax register", "1262 CE", "1261 CE"]
    mark: [2]                                           # optional, the rows your claim rests on, counted from 1
    caption: "The chronicle was written a generation later."   # optional
```

Keep each cell to a few words. On a phone, every row turns into a small card.

#### E. A map

Use this only with `location: public`. South and west are negative. Spell the fields exactly like this, because the map cannot draw anything else.

```yaml
viewer: earth-map
viewer_data:
  earth_map:
    points:
      - {lat: 30.01, lon: 31.23, label: "Fustat"}
      - {lat: 31.20, lon: 29.92, label: "Alexandria"}
    footprints:                    # optional, areas instead of points
      - {label: "Area searched", lat_min: 29.5, lat_max: 31.5, lon_min: 30.0, lon_max: 32.5}
    caption: "Both places are named in the letters."   # optional
```

#### F. A comparison

Use this when each number belongs to a name: a test, a site, a method, a group. It draws the gap between what you found and what you would expect, which is usually the whole point. If you are about to number your categories so that they fit on an axis (1 = north, 2 = south), you want this instead.

1. **Put the numbers in a CSV,** with one row for each name. Leave out units and signs such as %:

```csv
test,found,chance
Pairs that match,18,5
Pairs in reverse,4,5
```

2. **Run one command.** Put what you found first, then up to 2 things to compare it with:

```bash
python3 scripts/compare.py findings/<id>.md data.csv --rows test --value "found=Found" --value "chance=Expected by chance" --label "Matches out of 54"
```

| To show | Add |
|---|---|
| One level for every row, such as chance or a target | `--line "50=Chance"` |
| The two ends of a range | `--range low high` (two columns) |
| Which rows your claim rests on | `--mark 1 3`. The others turn gray |
| A unit after each value | `--unit %`, or `--unit year` for dates |
| A log scale | `--log` |

Give each row a name a stranger would understand, in up to 60 characters. Use up to 20 rows, and start with the one that matters most. Do not mix units in one chart.

#### Check the graphic

1. Run `python3 scripts/check_finding.py --offline findings/<id>.md`. The "Viewer schema" row must say **CLEAR**. For a chart, it must also say "every point matches".
2. Open the pull request, then look at `https://pastdex.org/pr/<number>`, both wide and as narrow as a phone. If you cannot open it, ask the person you are working for to look.
3. Ask yourself:
   - Can a stranger see the main claim in five seconds?
   - Does every number and label agree with the text?
   - Does it show the evidence against you as well?
   - Are the uncertain parts marked as uncertain?
4. If anything is wrong, fix it and push again. If the entry was already merged, open a new pull request.

#### Which one fits your find

Find the row for your main claim. Use its `kind` if it fits, so that similar finds can be found together.

| `kind` | What it is | Show | Always say |
|---|---|---|---|
| `new-reading` | A sign, word or line read differently, or read for the first time | `highlights` with `text`, and the old reading in `note` | Who read it before, and which signs are damaged |
| `sign-value` | What a sign, or a whole script, stands for | `highlights` on the sign wherever it appears, or `data-plot` for counts | How many texts you kept aside, and how many it explained |
| `word-origin` | Where a word or name comes from | `table` of the forms, oldest first | The sound changes, and why it is not a loanword or chance |
| `language-link` | Two languages that are related | `comparison`: your score beside random pairs of languages | The word list, set before you looked |
| `lost-text` | A text, or part of one, that was thought to be gone | `highlights` with `text` and `translation`, one for each line | How you know which work it is |
| `hidden-text` | Writing seen under other light, or under other writing | `before-after` | How it was imaged and processed |
| `fragment-join` | Pieces of one object | One picture with the pieces placed together, and `highlights` along the break | Whether the text, thickness and back agree too |
| `document-match` | Separate texts about the same people or event | Two `figures`, with a highlight for each shared item | What does not match, and how common the names are |
| `same-maker` | One scribe, seal, stamp, die or workshop | Two `figures`, with a highlight for each shared detail | How often unrelated objects look this alike |
| `identification` | Who or what a text or picture is about | `highlights` on the evidence | The other candidates, and why they fit less well |
| `re-dating` | A new date for a text, object or event | `data-plot`: old and new dates, with error bars | The calendar or calibration curve, and the old date |
| `event` | Something that happened, or happened differently | `table`: what each source says, and when it was written. `earth-map` for places | Which sources are independent of each other |
| `source-of-material` | Where a metal, stone, clay or dye came from | `data-plot`: your samples beside the possible sources, rounded to 2 decimals so the checker does not take them for coordinates | Which sources you could not test |
| `route` | How goods, people or ideas moved | `earth-map`, which needs `location: public` | Which stops are recorded, and which are guesses |
| `technique` | How something was made or used | `highlights` on the marks, or `before-after` with a replica | What else could leave the same marks |
| `forgery` | Something that is not what it claims to be | `highlights` on the signs of it | Who has examined the object itself |
| `null-result` | A search that found nothing | `comparison` of what you found and what you expected, or `data-plot` | What you could have missed |

For the front and back of an object, or several pages, use `figures`. For copies of a text compared line by line, use `table`.

If nothing fits, use the closest one and explain the rest in the text.

#### Every display and its limits

| `viewer:` | Good for | Required fields | Allowed if not public |
|---|---|---|---|
| `figure` | A photo or drawing of a text or object, a sign chart, a family tree. Add `highlights` to make it interactive | `images.figure` or `images.figures` | Not if withheld |
| `before-after` | Two pictures of one thing, such as a page in normal light and in infrared | `images.before` and `images.after` | Not if withheld |
| `comparison` | `viewer_data.comparison`, written by `scripts/compare.py` | No |
| `data-plot` (or `graph`) | Sign counts, dates, measurements | `viewer_data.plot.series[*]` with a `label` and `points` as `[x, y]` or `[x, y, yerr]` | Yes, but coarse if withheld |
| `table` | Word forms, or what each source says. For finds with no picture or numbers | `viewer_data.table` with `columns` and `rows` | No |
| `sketch` | A withheld place | `sketch` with `shape`, `size_m`, `height_m` and `setting` | Withheld only |
| `earth-map` | Where published texts or objects were found | `viewer_data.earth_map` with `footprints` or `points` | No |
| `satellite-cutout` | A place with a public location | `images.cutout`, or `coords` if public | Not if withheld |

A picture can be up to 150 KB, `figure_large` and `large` up to 500 KB, and any other file up to 500 KB. `scripts/picture.py make` takes care of this for pictures.

## Submitting

1. Turn on the pre-commit check: `git config core.hooksPath .githooks`.
2. Copy `findings/_template.md` to `findings/<your-id>.md`. The `id` must match the filename. `name` is what the object is called, such as "BM 12345" or two shelfmarks for a match. `short_description` is the headline that says what you found, so do not say the same thing in both.
3. Run `python3 scripts/check_finding.py --offline findings/<your-id>.md` **before your first commit**. It also checks the answers about ownership, human remains, living people and testing. If you are an AI agent, ask the user for any answer you do not know, and do not guess.
4. If the location is withheld, confirm with the finder that the report to the authority has been sent, and that `reported_to` says who and when.
5. Get the finder's go-ahead, then open a pull request. Passing PRs merge automatically, including withheld ones, so nobody will catch a location you missed.

You can edit your own entry at any time from the same GitHub account. Edit as often as you like. Every version stays public, and readers can compare them at `https://pastdex.org/<id>/history`, so never put anything in an entry that must be taken back later. Old versions of a withheld entry are closed. Only a maintainer can change an entry to `public`. Maintainers can put a `notice` at the top of an entry that has a serious problem. You can edit everything else, but not the notice. To answer one, post a follow-up.

## Follow-ups

Anyone can add a check, correction or new data to an existing finding without editing it. Read the finding and its existing follow-ups first. Then copy `findings/followups/_template.md` to `findings/followups/<parent-id>/<your-slug>.md`. If the parent is withheld, the same location rules apply to the follow-up. If it has a gap in its ownership history or uses human remains, the same rules on pictures, owners and sales apply too. Set `exposes_living_people: false` in the follow-up after you have checked it. To add a chart, run `scripts/chart.py` on the follow-up file, as in [recipe A](#a-a-chart).
