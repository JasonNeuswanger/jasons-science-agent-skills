---
name: library-to-zotero
description: >-
  Use when a scholarly article, thesis or report needs a PDF found, checked and attached in Zotero:
  retrieving full text through the user's library access or public archives, confirming a found or
  local PDF is the right work, and importing it with verified citation data. Also when a literature
  search turns up papers to file with PDFs. Apply zotero-reference-standards to every record it
  creates. Not for bibliographies outside Zotero.
license: CC0-1.0
---

# Library to Zotero

If `~/.agents/private/overlays/library-to-zotero.md` exists, read it first; it holds the user's own additions to this skill.

This skill finds the full text of a scholarly work, checks that the file is the work it claims to
be, and files it in Zotero with a verified citation. Apply `zotero-reference-standards` to every
record this skill creates or edits. For ordinary Zotero searches and exports, use whatever Zotero
tool or connector is already installed; this skill adds retrieval and attachment.

The destination library and collection come from the current request. Do not assume one.

## Workflow

1. **Identify the work and check Zotero first.** Resolve it by DOI or exact title. Search the
   target library before downloading anything or creating a record; the citation or PDF may
   already be there.
2. **Find a legitimate full text.** Try, roughly in this order:
   - an open-access copy from the publisher or a repository;
   - the user's institutional access: the library's LibKey link, its discovery search, the
     publisher's own article page while signed in, or ProQuest for theses
     ([institutional routes](references/institutional-downloads.md));
   - public archives, digitized serials and archived old links
     ([public archive retrieval](references/public-archives.md));
   - an author-posted copy
     ([author-posted copies](references/institutional-downloads.md#author-posted-copies)).
3. **Use the browser the user authorized.** For institutional access, use the user's signed-in
   browser, preferably through a browser extension that gives the agent direct tab control. Use
   the article page's own download button or the database's full-text download. Close each tab
   the agent opened once that citation is finished. Leave the user's own tabs alone. Work in small
   batches. If sign-in needs the user, pause that route and work on other citations.
4. **Check the file is the right work.** A `.pdf` extension or a successful download does not
   prove the file is a PDF, or the right one: publishers often return a sign-in page instead.
   Compare the first page's title, authors, year and DOI with the citation. Check the last printed
   page against the citation's page range, allowing for added cover or copyright pages. Confirm
   figures, plates and appendices are present when the work has them.
5. **Import the citation and attach the PDF.** Use the helper below, or the user's Zotero tool.
   When reusing an existing record, keep its metadata and collection memberships. Report the
   citation's status and the attachment's status separately.
6. **Leave the source file alone** unless the user asks for cleanup. If they do, delete a
   downloaded copy only after confirming the stored Zotero attachment has the same bytes, and
   never delete a copy that is unverified or carries the user's own annotations.

## Background import helper

`scripts/zotero_pdf.py` imports a PDF and its citation through the Zotero desktop app's local API
(`127.0.0.1:23119`), without driving the Zotero window. It needs Python with `pypdf`. Read
[local API setup and helper usage](references/zotero-import.md) before first use. Resolve the
script's path from this skill's folder, not the current project.

```sh
python scripts/zotero_pdf.py status
python scripts/zotero_pdf.py collections
python scripts/zotero_pdf.py import-pdf --pdf /absolute/article.pdf --metadata /absolute/article.json --collection COLLECTION_KEY
```

The import command prints a plan and writes nothing until `--apply` is added. Add `--apply` once
the user's request covers importing that article into that collection; it is not a further
approval step. Use `--item-key` to choose an existing record when the match is ambiguous.
`--library groups/ID` writes to a group library; the default is the personal library, `users/0`.
The helper handles journal articles only. File other item types through the Zotero app or the
user's Zotero tool, following `zotero-reference-standards`.

## Credentials and sign-in

Keep passwords, cookies, API keys and sign-in URLs that carry a session out of the skill, project
notes, code and progress messages. Use the `handle-secrets` skill for any credential this work
needs, including a library-specific link template the user considers private. Reuse the user's
signed-in browser session while it lasts. Public web requests from a script do not carry the
browser's sign-in.

## When something fails

- **Partial import.** Inspect the article and attachment keys the helper reported before
  retrying. It reuses matching records and identical PDFs and can finish an empty attachment left
  by an earlier attempt. It does not retry an uncertain write by itself.
- **Download timed out.** The file may still have arrived. Check the browser's reported path and
  the Downloads folder before retrying, and wait for any "preparing your file" message to clear.
- **Blocked browser action.** Identify which URL or operation was blocked; other download routes
  may still be permitted. Never disable a security check to get around it.
- **Large files.** If the local API upload fails on a very large PDF, attach the file in the Zotero
  app (**Add Attachment → Attach File**) to the existing record, then verify the stored bytes and
  move any empty attachment the failed upload left to Zotero's trash.
