# Tauranga Golf Club — Heritage & Club Life

Member review website extending Dave Mowat’s *Pars from the Past* (2014), with six historical chapters covering **1903–2014**, plus the complete original book collection. The existing club website is untouched.

## Run locally

Python 3 is the only build requirement. No packages or JavaScript installation needed.

```sh
python3 scripts/build.py
python3 scripts/check.py
python3 -m http.server 8033 --bind 127.0.0.1
```

Open http://127.0.0.1:8033. Stop with Ctrl-C.

## Structure and editing

- `content/collection.json`: 41 story introductions, 53 milestones, 15 selected archive records, five club groups and chapter metadata.
- `content/book.json`: all 305 source pages organised into 25 chapters, front matter and appendices; 87 substantial embedded images are indexed by source page.
- `scripts/build.py`: generates static HTML pages from content and shared templates.
- `scripts/book_views.py`: original book chapters, page reader, complete image gallery and search interface.
- `scripts/import_book.py`: reproducible PDF text/image import; requires PyMuPDF only when reimporting the supplied source. The normal build needs only Python’s standard library.
- `assets/style.css`: responsive presentation, aligned with the club’s logo, white header and green accents.
- `assets/*.jpg`: web-sized images extracted from the supplied book, plus the existing club logo.
- `.github/ISSUE_TEMPLATE/member-feedback.yml`: a form for member corrections, contributions and website feedback.

Edit content, rebuild, then run the checks. Generated HTML is tracked so GitHub Pages can serve it directly. Internal paths are relative and work beneath the repository’s Pages path.

Stories have `era`, `groups`, `record_type`, `source_kind`, `review_status`, book page references and optional `external_sources`. Shared stories can appear in more than one club group without duplication. `review_status: draft` marks material open for historical review; this edition deliberately displays draft historical stories for member feedback.

The `records` array supports new dated club contributions separately from book adaptations. Fields: `title`, `date` (ISO `YYYY-MM-DD`), `groups` (group IDs), `summary`, `body`, `contributor`, `source`, `review_status`. Only `approved` records render; they sort newest first within each club group. All content is HTML escaped.

Chapter IDs: `beginnings` (1903–1923), `interwar` (1924–1945), `postwar` (1946–1959), `sixties` (1960–1979), `eighties` (1980–1999), `modern` (2000–2014). Add a chapter object with `id`, `title`, `years`, `status`, and `link` to generate a populated chapter page. Timeline entries are assigned by their event date, independently of introductions that span several eras.

## Historical sources and permissions

Book: *Pars from the Past*, edited by David G. S. Mowat, 2014. Printed page numbers match PDF page numbers. On 10 November 2026 the project owner explicitly requested complete source documents in the public archive. The original book and searchable 1968 programme are retained in `documents/`. On 21 December 2026 the project owner additionally authorised Deidre Hartley’s *The Tauranga Golf Course 1904–2001*, retained there as the complete supplied compressed scan; other source PDFs remain excluded. `content/documents.json` records their page counts, byte sizes and hashes.

Supporting sources:
- https://www.taurangagolf.co.nz/history?ComeFromCat=1338
- Luke Balvert, “A hole in 100”, SunLive, 15 November 2014: https://www.sunlive.co.nz/news/87217-a-hole-100.html

The project owner authorised all photographs and images for publication on 9 November 2026. Each extracted image retains a page reference, credit where available, date uncertainty and permission record. Images were resized/compressed without generating new historical detail. The club logo is unchanged, sourced from https://www.taurangagolf.co.nz/clubs/400-2/images/club-logo.jpg.

Historical material remains open to correction. Known conflicting details in the source book are explicitly identified in the relevant stories. Newspaper originals have not yet been independently checked. Nine-hole golf’s national initiative, local 1977 provision and 1998 launch are distinguished rather than conflated.

## Share and publish the review edition

The owner requested a GitHub-hosted edition for member feedback on 9 November 2026. This supersedes the earlier local-only prototype stage. Publication is a **review edition**, not a statement of final historical approval.

Target repository: https://github.com/bwucee/Tauranga-Golf-Club-Heritage

GitHub Pages should serve `main`, root folder, using the generated HTML and `.nojekyll`. To configure manually: Settings → Pages → Deploy from a branch → main → /(root). The standard URL is https://bwucee.github.io/Tauranga-Golf-Club-Heritage/; verify deployment before sharing it.

This repository and its Pages site are public. Sharing the link with a few members does not limit who can access it. `noindex` metadata and `robots.txt` discourage search indexing but do not restrict access.

Feedback links open the repository’s issue form. A GitHub account is needed to submit an issue; feedback is public. Members without an account can reply directly to whoever shared the site, using the page link and suggested change. No messages are submitted or stored by the static website itself.

For updates, rebuild and check, commit the approved changes and push to `main`; GitHub Pages republishes that branch. There is no separate framework build or automatic deployment to the operational club website.

## Repository authorship

Project updates use Bruce Partridge (`bwucee@gmail.com`) as the repository-local Git author. This keeps the project separate from other club identities configured on the same computer.

## Full-book edition

All 25 chapters are available as original, attributed review transcriptions, with separate short story introductions. Front matter, captions, source page numbering and appendices are retained. The complete PDF is also available through the archive, with direct links to relevant pages. Some extraction corrections and proofreading remain; this is explicit in the reader. Running headers and narrow bleed/layout fragments are removed. Three chapter-title fonts that did not extract correctly were transcribed after visual inspection.

The 19 original-layout appendix pages preserve table columns. Their searchable extraction is explicitly not a substitute for the original layout. The final chapter’s imagined future is labelled on every source page and excluded from the factual timeline. References to present-day rules, personnel or programmes within source text refer to 2014, not the present.

Search loads `assets/search-index.json` only when needed and runs in the browser. It covers 305 source pages and all 41 introductions, with links to permanent page URLs. No query goes to an external search service. Book images load lazily within chapter groups, keeping the home page light.

To reimport from the separately retained PDF, use an environment with PyMuPDF: `python scripts/import_book.py /absolute/path/to/source.pdf`, then run the standard build and checks. Keep the source PDF outside the checkout. Reimporting is unnecessary for normal editorial changes to the JSON.

Checks verify links, script/image paths, approved document hashes and PDF page references, all 305 page routes, the 25-chapter sequence, appendix facsimiles, speculation notices and search targets. Browser QA covers search, topic expansion, source reading, a reference page and mobile widths.

The incorrect motorcycle-club author on the early website commit was corrected on 9 November 2026. The original history is recoverable in a local Git backup ref; the public main branch uses Bruce Partridge’s identity.

## Subject catalogue and continuing records

The home page now leads to `subjects.html`: greenkeeping, resident professionals, life members, individual stories, club groups, course development, tournaments, clubhouses/administration, honours/rules and Tauranga life. Each story has a `topics` array and can appear under several subjects without duplicating its text.

`content/catalogue.json` contains subject definitions, people and 12 cross-indexed descriptions of the 1968 programme. People can link to book pages and separately contributed stories. A person’s event year and the date their information was contributed are distinct. More people and earlier/later source records can be added without inventing a book chapter or changing original book pages.

`content/heritage-additions.json` retains the previously assembled life-member profiles, supplied photographs and Jack Carter’s recollection. `scripts/catalogue_views.py` renders subject and person routes and extends search to these sources and later contributions. The complete searchable programme and original book are served from `documents/` following the owner’s 10 November 2026 request, as is the Hartley historical compilation authorised on 21 December 2026. Original DOCX files remain outside the public website. Original book readers remain unchanged; corrections to contributed transcriptions are noted with contributor and date.

The project owner authorised publication of the 10 November 2026 additions, including the extracted programme photographs, on that date.

## Maintaining the club registers

`content/club-records.json` supplies the Club Records page, the Life Members roll and the trophy register. Add entries for any period there, then rebuild and run the checks. The Life Members roll also feeds the relevant person pages and, for award years after 2014, the timeline. Search indexes register entries.

| Collection | What to record |
| --- | --- |
| `life_members` | `name`, award `year` as text, and optional `person_id` for an existing person page. Preserve the recorded wording for uncertain dates. |
| `roles` | `area` (`roles` for leadership, `greenkeeping` or `professional`), `role`, `name`, the displayed `term` and numeric `start_year` for ordering. Add successive terms as separate entries. |
| `championships` | Numeric `year`, `competition` (include the division where applicable), and `result`. |
| `developments` | `date` in ISO order (year, year-month or full date as supported), `event`, and `areas` such as `greenkeeping`, `clubhouse` and `course`. A single entry can appear in several areas. |
| `trophies` | Append a numeric `year` and `winner` to the trophy’s `winners`. Leave the winner blank only if the source explicitly leaves that year blank. |

Specify `source` using the document title and enough detail to identify the record, such as the minutes date, notice title or results sheet. Add `source_link` or `book_page` when available and `recorded_on` (ISO date) when known. Trophy rows inherit source details from their trophy, with fields overridable for a new source. Where the evidence conflicts, preserve the uncertainty in the entry or accompanying note. The original book and its appendices remain in the document archive as historical sources.

## Volunteers and Benefactors

The cross-subject catalogue includes eight volunteer/benefactor themes and 37 source-linked entries. Edit `volunteer_sections` in `content/catalogue.json` to add accounts. The accompanying introduction is `volunteers-and-benefactors` in `collection.json`. Practical work, governance, hospitality, refereeing, donations and paid services retain their distinct source context. The later health-and-safety perspective is separate from the book’s account. A broader research finding aid is retained outside the website in the parent `research/` folder.

## Direct source navigation

Complete original PDFs are available from the Archive. Book references open `documents/pars-from-the-past.pdf#page=N`; programme references open `documents/spalding-masters-1968-searchable.pdf#page=N`, where the PDF page is the printed programme page plus two. Covers are PDF pages 1–2 and 51–52. Hartley references open `documents/deidre-hartley-tauranga-golf-course-1904-2001.pdf#page=N`; cite the actual PDF page when extracting from the scan. Subject references open the PDF directly, with web text views retained beside book links. A bundled Mozilla PDF.js 5.4.624 legacy reader provides page browsing, zoom and search, including in browsers without native PDF display. Page links now use `pdf-viewer/web/viewer.html?file=../../documents/FILE.pdf#page=N`; raw PDFs remain available to download. Programme source records and photograph captions also link directly to the relevant PDF page.

The Mozilla PDF.js distribution is vendored in `pdf-viewer/`, with its Apache 2.0 licence retained. It comes from the official v5.4.624 release; source maps and the sample PDF were omitted, the default document and title were changed, and an archive navigation bar was added. No remote viewer service receives the documents.

The last era is labelled 2000–Future. Book milestones and later sourced life-membership records remain factual entries. `looking-ahead.html` contains separately labelled discussion prompts and links to Dave’s imagined future. Navigation near the top of every collection page exposes the primary starting points and contribution links formerly easy to miss in the footer.

## Photographs supplied 11 November 2026

Seven supplied and identified photographs are recorded in `content/heritage-additions.json`. Web copies preserve the full framing. `scripts/contributed_photos.py` places them on related person pages, the Carrus story, Jack Carter’s account and Phyll Sandlant’s contributed profile without changing original book readers. Added person records cover Keith Dawkins, Maurice White and Mike Sandlant. Captions follow the contributor’s identification; source filenames are retained in the source records. Photograph dates are unspecified except the identified 2013 Carrus event.

On 11 November 2026, personal website contribution credits were removed at the project owner’s request ahead of group review. Source references, addition dates and historical mentions in the club history remain.

## Linked names in the book

The web transcription links full names from the people index and verified aliases stored in `content/catalogue.json`. `scripts/person_links.py` escapes text before wrapping matched names; it preserves original wording and punctuation and never matches a first name or surname alone. Person pages gather all matching book pages, related named stories, topic links and supplied photographs. The PDF reader’s Names & connections link opens the equivalent web page; the original PDF stays unchanged. The source-text check compares all 305 pages, including text interrupted by inline links.
