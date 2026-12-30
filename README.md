<img src="assets/pastdex.svg" alt="Pastdex logo" width="80" height="80">

# pastdex

An open, PR-first ledger for findings about the human past, such as readings of ancient scripts, joins between broken tablets, lost texts, word origins and corrected historical records. It uses the same format as its sister projects, [Earthdex](https://github.com/dexes-org/earthdex) for the Earth and its archaeological sites, and [Skydex](https://github.com/dexes-org/skydex) for the sky, and it was split from Earthdex in December 2026.

Each finding is one Markdown file at `findings/<id>.md`, with optional images, code and follow-ups beside it.

## Locations

Every finding sets `location:` to one of three values.

- **`none`**: the find is not about a place, or its object is already in a known collection. Examples are a decipherment, a word origin, a join between two museum tablets and a corrected date.
- **`withheld`**: the entry gives only a country or broad region. The finder keeps the exact location and gives it to the heritage authority or a relevant expert. Pastdex never receives or stores it.
- **`public`**: exact coordinates are part of the entry. Use it only if an official or scholarly source already publishes the exact spot.

`withheld` is required for unrecorded objects, inscriptions still in the field, and anything that would lead someone to an unrecorded site, burial, wreck or hoard. Use it whenever you are unsure.

## Rules for objects and people

Every entry answers these, and the checker blocks it if an answer is missing. The rules are in [scripts/past_rules.py](scripts/past_rules.py).

| Field | Says | Rule |
|---|---|---|
| `provenance:` | Where the object came from: `documented`, `gap` or `no-object` | With a `gap`, the entry cannot have pictures, inventory numbers, the owner's name or sale details, and the site shows a warning |
| `human_remains:` | Whether the claim uses human remains or ancient DNA | If so, no pictures, and `community_contact` must name who was consulted |
| `exposes_living_people:` | Whether it accuses or gives private facts about anyone who could still be alive | Must be `false`, in follow-ups too |
| `tested_on:` | The texts kept aside to test a claim about a script | Required for `topic: language` and any decipherment |

The checker cannot recognise an owner's name or tell whether a person is alive. Keeping those out is up to you.

Objects that are for sale, or that look looted, do not belong here. Neither do entries that deny documented atrocities, or that use a find to argue who owns land today. [report-past-discovery.md](report-past-discovery.md) explains each rule.

**Everything in a pull request is public straight away, including its earlier commits.** Remove coordinates before you commit, not after. If you push one by mistake, tell a maintainer, because deleting it in a later commit leaves it in the history.

The checker looks for coordinates, grid references, map links, scene IDs and image metadata. Nobody reviews a finding before it is merged, and the checker cannot recognise a place name. Keeping those out is up to you.

Withheld findings cannot carry pictures, data tables or precise charts, because these can be matched to open data even when cropped or blurred. [scripts/protect.py](scripts/protect.py) makes the safe versions: an illustration drawn by the site, a coarse chart, and a fingerprint of the files you keep private.

## Topics, subjects and methods

| Field | Says | Values |
|---|---|---|
| `topic:` | What the claim is about | One of the six in [scripts/topics.json](scripts/topics.json) |
| `subjects:` | Standard subject terms, such as the culture or period, the script and the type of object | 1 to 5 names from the [Getty Art & Architecture Thesaurus](https://www.getty.edu/research/tools/vocabularies/aat/) (AAT), listed in [scripts/subject_terms.json](scripts/subject_terms.json) |
| `categories:` | How it was found | 1 to 3 methods from [scripts/categories.json](scripts/categories.json), main one first |
| `kind:` | Exactly what it is | Your own words |

The topics are:

| Topic | Covers |
|---|---|
| `language` | How people spoke and wrote: undeciphered scripts, lost languages, and word origins. |
| `ideas` | What people believed and knew: lost books, myths, religion, and early science. |
| `power` | Who ruled and what they fought over: rulers, laws, wars, and fallen states. |
| `trade` | How people connected: money, goods, routes, and ships. |
| `craft` | What people made and how: tools, art, instruments, and lost techniques. |
| `lives` | Who people were: families, migrations, work, and forgotten names. |

Choose the topic by what the claim teaches us about people, not by the type of object or the evidence used:

- A tablet is `trade` if the claim is about a receipt, `power` if it is about a treaty, and `ideas` if it is about a myth. It is `language` only if the claim is about the writing or the language itself.
- If two topics fit, choose the one your main claim is about.
- Archaeological sites, buildings, burials, rock art and wrecks belong on [Earthdex](https://earthdex.org), along with landforms, fossils and wildlife.

The Getty thesaurus is the usual subject list for museum and heritage collections. Where they apply, give the culture or period, the script or language, and the type of object, such as `Old Babylonian`, `Cuneiform` and `Tablets (information artifacts)`. A few things have no term. Use the closest one and put the exact type in `kind:`.

## Adding a finding

1. Read [report-past-discovery.md](report-past-discovery.md).
2. Turn on the pre-commit check, once per clone:
   ```bash
   python3 -m pip install pyyaml certifi
   git config core.hooksPath .githooks
   ```
3. Copy [findings/_template.md](findings/_template.md) to `findings/<your-id>.md` and fill it in.
4. Run the checker, then open a pull request:
   ```bash
   python3 scripts/check_finding.py --offline findings/<your-id>.md   # file, location and duplicate checks
   python3 scripts/check_finding.py findings/<your-id>.md             # also looks for known places and published papers
   ```

For public locations, the second command sends the coordinates to Wikidata, Wikipedia and OpenStreetMap. For public finds and finds that are not about a place, it sends the first two `identifiers` to OpenAlex to look for published papers. Nothing about a withheld finding is sent anywhere.

## Maintainer setup

- Repository variable `PASTDEX_SITE_URL` and secret `PASTDEX_REVALIDATE_SECRET` turn on preview links and site refreshes. Both are optional.
- The auto-merge workflow merges passing PRs, including from first-time contributors and for withheld locations. The checker blocks coordinates in withheld findings.
- GitHub holds workflows from people who are new to GitHub. The `check-unchecked-prs` workflow checks those PRs from `main`, so they need no approval. Accounts under 7 days old can auto-merge 3 new findings a day.
- Run the tests with `python3 -m unittest discover tests` (Python 3.11 or later).

## License

- **Findings, follow-ups, data tables and figures:** [CC BY 4.0](LICENSE-CONTENT)
- **Scripts, analysis code and tooling:** [MIT License](LICENSE-CODE)
- **`scripts/subject_terms.json`:** contains information from the [Art & Architecture Thesaurus (AAT)](https://www.getty.edu/research/tools/vocabularies/aat/), which is made available under the [ODC Attribution License](https://opendatacommons.org/licenses/by/1-0/). We kept selected branches, with English names and broader terms only. [scripts/build_subject_terms.py](scripts/build_subject_terms.py) rebuilds it.

By submitting a pull request, you agree to license your content under CC BY 4.0 and your code under the MIT License, and you keep the copyright to your work.
