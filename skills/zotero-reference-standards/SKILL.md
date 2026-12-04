---
name: zotero-reference-standards
description: >-
  Use whenever adding, importing, editing, merging or cleaning Zotero items in any library, by any
  route (desktop app, web API, connector or MCP tool), even as a side task: titles, authors, journal
  names, item types, duplicates, attachment names. Sets the capitalization, naming, duplicate and
  record-matching rules every record should meet. For finding and downloading PDFs, use
  library-to-zotero, then apply these rules.
license: CC0-1.0
---

# Zotero reference standards

If `~/.agents/private/overlays/zotero-reference-standards.md` exists, read it first; it holds the user's own additions to this skill.

These rules apply to every Zotero record the agent creates or changes, whatever the route: the
desktop app, the web API, the local API, the browser connector or an MCP tool. They apply to a
record touched in passing during other work, too. A user's or library's stated convention
overrides a default here; the overlay is where those conventions live.

Before any write, confirm which library (personal or which group) is the target. Prefer
publisher or primary bibliographic metadata, then the document itself. When a field cannot be
verified, record it as unresolved rather than guessing.

## Capitalization

**No all-caps records.** Old journals, PDF text extraction, report covers and publisher feeds
often supply titles, journal names or author names in capitals. Never import one as-is, and fix
any all-caps field met while working on an item. Write `Núñez-Ortega`, not `NÚÑEZ-ORTEGA`.

**Titles** follow one case convention per library:

- If the library already has a convention, or the user's overlay names one, follow it.
- Otherwise use sentence case: capitalize the first word, the first word after a colon where
  grammar calls for it, and proper nouns. Citation styles can turn sentence case into title case
  when a journal requires it, but cannot reliably turn title case back into sentence case.
- Convert all-caps or older title-case records by checking the work or authoritative metadata.
  Never lowercase blindly.

Whatever the convention, keep these exactly as established:

- proper names, including geographic names (Portage Lake, Columbia River) and surnames in named
  methods (Cormack–Jolly–Seber, Ricker);
- acronyms and case-sensitive notation (DNA, eDNA, PIT, YY-male, the R language);
- Roman numerals and personal initials.

Distinguish a proper place name from a generic phrase ("a broad river"): do not capitalize a word
only because it precedes River or Lake. Check recurring technical terms across the library for
inconsistent forms (PIT tags against pit tags). Confirm an unfamiliar acronym against the work
before changing it. Apply these checks even when a title already looks correctly cased.

**Scientific names.** Italicize genus and species in titles with Zotero's `<i>...</i>` markup.
Genus is capitalized; the species epithet is lowercase. Write abbreviated genera with a period and
space (`<i>O. mykiss</i>`). Verify an ambiguous abbreviation or taxon from the work; never replace
character patterns globally. Keep existing `<i>` markup.

**Journal, book, publisher and institution names** use normal proper-noun capitalization
(*Transactions of the American Fisheries Society*, not *TRANSACTIONS OF THE AMERICAN FISHERIES
SOCIETY*), keeping established acronyms.

## Cleaning publisher metadata

Crossref and publisher XML can carry small-caps `<scp>` tags, mixed-case HTML tags, Windows-1252
characters misdecoded as Unicode, non-breaking spaces and layout whitespace. Before writing a
title:

- turn small caps into ordinary text;
- keep only balanced markup that Zotero renders (`<i>`, `<b>`, `<sub>`, `<sup>`,
  `<span style="font-variant:small-caps;">`);
- repair encoding damage only where the intended character is certain;
- collapse layout whitespace, then check for split words and broken scientific names.

Repair a replacement character (`�`) only where the intended character is unambiguous from the
paper, such as a dash between two years; otherwise flag the title. Diagnose apparent garbled
characters from the stored Zotero value, not from a terminal's rendering, which may be wrong on
its own.

## Author names

- Check given-name and family-name splits against the byline. Watch multipart given names
  (J. Andrew), compound and particle surnames (van, de, Mac), and suffixes (Jr., III). In
  Zotero's two-field form a suffix goes after the given name with a comma (`John Q., Jr.`), not in
  the family name.
- Use proper name case, keeping diacritics, internal capitals (McDonald, DeVries) and initials.
  Review surname particles and short ambiguous initials one by one.
- Keep the author order and the full author list of the work itself.
- Use the organization as a single-field creator when an agency or committee is the author.
- Do not credit book editors as chapter authors, or chapter authors as book editors.

## Journal names and other fields

- Put the full journal name in **Publication**, spelled as the journal spells it, and any
  abbreviation in **Journal Abbr**.
- Complete authors, date, publication or report title, volume, issue, pages or article number,
  DOI, abstract and URL where the item type supports them.
- When the final issue's volume and pages are stored, use the issue's publication year, not an
  earlier online-first year or a repository deposit date. Keep a relevant online-first date in
  **Extra**.
- Never infer a date from a DOI suffix.
- Keep a contract number separate from a publication or report number.
- Verify a report's title and subtitle against the report itself when an archive's landing page
  words it differently.

## Item types

Choose the type from the work itself:

- **Journal Article** for a paper in a journal, including an online-first article.
- **Book Section** for a chapter, with its own title, authors and pages, and the parent book's
  title, editors, publisher and ISBN. Numbered chapters in a book-like research series are
  chapters when the publisher calls them chapters, even if an index lists the series as a journal.
- **Book** for a whole book or a whole compiled volume.
- **Report** for agency, technical and contract reports, with institution and report number.
- **Thesis** for theses and dissertations, with university and degree type. Separate degrees by
  the same author are separate records.
- **Preprint** for preprints.

**Check chapters against the source.** Before adding a chapter, check its first page and the
publisher's chapter listing for:

- the chapter's title, authors and pages;
- the parent book's title and editors;
- year, publisher and DOI.

A DOI resolver or Crossref can return the parent book's title or editors for a chapter DOI. Treat
that as a lead, not an overwrite, and never turn a chapter into a journal article.

**Check compiled reports the same way.** For a multi-author compiled report, decide whether the
source is the whole compilation or one component. Cite the whole report by its main byline or
recommended citation, and a component by its own authors and pages. A filename that names one
component author does not settle authorship of the whole.

## Identity and record matching

Before creating an item or attaching a file, look for an existing record by:

1. normalized DOI (lowercase, without `https://doi.org/` or query strings);
2. normalized title together with authors and year;
3. the attachment's checksum (SHA-256 or MD5), for files.

A filename, the title in a PDF's font metadata, or a Crossref search hit is a lead, not proof.
Confirm identity from the work's own pages: title, authors, year (the publication year, not a
study or monitoring year), journal or publisher, and printed page range. Check OCR text for
errors before trusting it.

A file ending in `.pdf` is not necessarily a paper. Screen for:

- forwarded email, article-request slips and private correspondence;
- slide decks, saved web-page assets, administrative forms and working notes.

Look past the first page before excluding a file: an article-request cover can precede a complete,
citable paper. Once a file is confirmed as non-literature, leave it out of the library and note
why.

## Duplicates and versions

- **Merge true duplicates only.** Two records are the same work when the DOI matches, or when
  title, authors, year and container all match on inspection. Compare spelling of species names
  and other content before merging near-identical chapter records; similar titles in one volume
  can be different chapters.
- **Merge in Zotero's own merge tool** (Duplicate Items) or an equivalent API sequence that keeps
  every collection membership, tag, note, related link and attachment from both records. Keep the
  record with the better-verified metadata as the master.
- **Keep distinct works apart.** A thesis and the journal article drawn from it, an MS and a PhD,
  a report and its later journal version, and separate volumes of a series are separate records.
  Link related works with Zotero's **Related** field.
- **Prefer the final version.** When the published version is already in the library, do not add
  an earlier draft, preprint or draft appendix of the same work as its own record. If a preprint
  or accepted manuscript is the only full text available, attach it to the published record and
  label it as that version.

## Attachments

- **Verify stored bytes.** After an upload, compare the stored file's checksum with the source
  file. Report a PDF as attached only after that check.
- **Name the attachment by version.** Use "Full Text PDF" for the version of record, "Accepted
  Manuscript" or "Preprint" for other versions, and "Supplement" for supplementary files. Do not
  leave download-tool names or URL fragments as attachment titles.
- **Let Zotero name the stored file** from the parent's metadata (Zotero's file-renaming setting)
  rather than inventing a separate scheme. If a filename is set by hand, avoid `+` and other
  characters that APIs may mangle.
- **Strip personal download wrappers.** Publisher cover pages can carry the downloader's email,
  institution or subscription details. Before attaching to a shared library, remove that page from
  a copy, verify the article pages are intact, and keep the original source unchanged. Record both
  checksums.
- **Copy, don't move, source files** unless the user asks for a move. Before deleting a source
  after a requested move, verify the stored attachment's bytes and that the source is unchanged.

## Shared group libraries

Before putting a report or its full text in a shared group, establish that it was published or
clearly written for an audience outside the user's organization. Good evidence includes:

- an official public page or repository copy;
- a publication number, an external sponsor or audience, or public proceedings.

A missing current web copy is not disqualifying by itself.

Mark each such report as one of three statuses:

- **Shareable:** public distribution is documented, or the finished text clearly addresses an
  outside audience.
- **Hold for review:** the audience or draft status is still uncertain after checking the cover,
  date, distribution statement, report number and any draft or confidentiality markings.
- **Private:** the report is explicitly internal or a working draft.

A filename containing "Draft" is a lead to check, not a verdict. Record a short reason for each
hold and move on rather than interrupting a large import for each one.

For an accepted manuscript or preprint, read its license or distribution notice before uploading
it to a group. A public published version does not clear a restrictively licensed local copy.

## Human decisions

Treat existing collection memberships, tags and notes that a person added as intentional. Do not
reclassify a whole library on a routine run; review new items, and do full reviews only when the
user asks or the standards change. Never rearrange a collection the user marks as belonging to a
particular person unless that person or the library owner asks.
