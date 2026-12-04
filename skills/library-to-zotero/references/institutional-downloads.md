# Institutional PDF retrieval

These routes go through the user's own library subscription. Each library sets them up
differently; the user's overlay for this skill may record their library's specific links and
quirks.

## Choose the route

1. **Search by identity.** Match the Zotero record, then search by DOI or exact title. For older
   articles, search by journal, volume and page range if the title search misses. Check any
   legacy archive identifier against the PDF itself: citation links sometimes point to a
   different article.
2. **Prefer a public copy when one exists.** Otherwise use the signed-in browser profile the user
   named. A catalog or link-resolver result describes one route only. If it shows no full-text
   link, try the library's discovery search, a targeted publisher or archive search, and the
   library's holdings for that journal.
3. **LibKey.** Many libraries subscribe to LibKey, which turns a DOI into an authenticated link:
   `https://libkey.io/libraries/<your library's ID>/<DOI>`. The library's ID is the number in the
   address when the user opens any LibKey link from their library's site; ask the user for it, or
   read it from their overlay. Start with **Article Link** to reach the publisher's article page
   through the library. Use **Download PDF** only if it leads straight to a file. If LibKey shows a
   sign-in error, the publisher's canonical DOI page may work once the user has signed in again.
4. **The library's discovery search** (EBSCO Discovery, Primo, Summon and similar) indexes items
   that the catalog and link resolver can miss. Search by DOI or exact title and open the exact
   article's detail record. Use its full-text download, not "metadata only". The database's own
   PDF can succeed where a publisher's viewer refuses to export.
5. **The publisher's article page.** Open the ordinary article page and use its own PDF link with
   the browser extension's download action. A resolver's "PDF" link often lands in a viewer or a
   sign-in loop instead. If the viewer will not save, look for the reader's own download button
   or fall back to the discovery database's full-text download.
6. **JSTOR.** If a DOI or web search misses, search the title inside JSTOR. Verify the article, use
   its standard Download button, then inspect the PDF tab that opens. If the browser tool can save
   a PDF already loaded in a tab, use that. When a viewer shows the PDF but will not export it,
   move to a different legitimate source.
7. **Timeouts.** A download can finish after the browser tool stops waiting, especially large
   publisher PDFs and discovery-database jobs that show a "preparing your file" message. Check the
   browser's reported path, the Downloads folder or the last Save As folder before retrying, then
   verify the file's contents.
8. **Clean up as you go.** Close each finished article, redirect, search and PDF tab that the agent
   opened. Keep a short list of citations still unresolved and why.

When no publisher copy can be had, a complete author manuscript may do. Label its version in Zotero
and cite its own page numbers.

## Dissertations and theses

Search ProQuest Dissertations & Theses Global directly through the user's institution when it
subscribes. A miss in the library's discovery search or the university's repository does not mean
ProQuest lacks it. Search by author and a distinctive phrase from the title, then compare degree,
institution and year with the PDF's title page. Keep separate degrees (for example, an MS and a
later PhD by the same author) on separate Zotero records. Save the stable ProQuest document URL
(`https://www.proquest.com/docview/<number>`) as the source.

## Author-posted copies

Authors often post their own copies on ResearchGate, Academia.edu, personal pages or lab sites.
Search by DOI or exact title. If the publication's own page has no file, check a coauthor's page
for the same work. Use the user's existing browser session only when they have authorized access
through their personal account.

On ResearchGate, an uploaded file shows under **Full-text available** or **Public Full-text**, with
a **Download** or **Download full-text PDF** link. Related records can show identical buttons, so
confirm the link belongs to the same publication before saving. **Request full-text** sends a
message to the authors; it needs its own request from the user before the agent uses it.

Check the first and last printed pages, and figures and appendices where they matter. Label an
accepted manuscript as such in Zotero. An author's upload is sometimes the complete journal scan,
even when other records for the same work are request-only.

## Browser notes

- A browser extension that gives the agent direct tab control (open, read, download, close) is
  more reliable than desktop clicking for single sign-on redirects and PDF viewers.
- A browser setting to "always download PDFs" does not stop every inline viewer. Treat a PDF shown
  on screen and a verified file on disk as different outcomes. Do not change the computer's
  default PDF application just to troubleshoot this.
- Built-in agent browsers often hit bot checks and download failures on publisher sites. The
  user's ordinary signed-in browser, through its supported extension, is the first choice for
  authenticated sources.
- Confirm current access from the library or publisher page. Respect browser permissions,
  publisher interstitials and sign-in handoffs. Never put credentials, cookies or session-bearing
  URLs in notes, code or progress messages.
