# Public archive retrieval

- **Follow the container.** Search the issuing society's or press's backfile by journal, volume,
  year and printed pages. For chapters, look for the proceedings or collected volume by title,
  editors or ISBN. Expand historical listings (for example, **Load more**). Use the official
  download even when it points to a separate file host. Several chapters can sit inside a single
  publisher PDF of the whole volume. Check the chapter's first and last printed pages and its
  neighbours' boundaries before extracting it, and keep frontispieces, plates, unnumbered pages and
  appendices that belong to the chapter.
- **Recover a known older file address.** Find a former public PDF URL in citations, archived
  tables of contents, society bibliographies or links on a specialist site. Query the
  [Wayback Availability API](https://archive.org/help/wayback_api.php) for that exact address. If
  there is a public capture, open the replay and check the bytes. When the normal replay wraps a PDF
  in a viewer, the archive's original-file replay can return the file itself. Defunct society sites
  and hobbyist taxonomic sites are often recoverable this way. Check every printed page of short
  articles, since a nominally full-text copy can omit interior pages. If a capture is truncated,
  compare earlier timestamps through the Availability API or the Wayback CDX index. Capture size is
  a clue: a large thesis captured at exactly 1 MiB was cut off, and an earlier capture held the
  complete file. Verify the printed page sequence against the table of contents or citation.
- **Compare repository records.** Search
  [OpenAIRE research products](https://graph.openaire.eu/docs/apis/graph-api/research-products/) by
  DOI, or by exact title and year for older material. Inspect the record's instances and open the
  institution's item page. When a direct URL stalls, the item page's own download button in the
  browser may work. Check which version you recovered and whether the record points to an article,
  an excerpt or a dataset.
- **Check digitized serial holdings.** For historical natural-history material, search the
  [Biodiversity Heritage Library catalog and bulk data](https://about.biodiversitylibrary.org/tools-and-services/developer-and-data-tools/)
  by journal and issue as well as by article; the article may be unindexed inside a scanned volume.
  Internet Archive or a publisher's public page viewer can supply a volume or ordered pages when no
  article PDF exists. Use an official IIIF manifest when available and verify page order and printed
  boundaries. Record the source, and say so in Zotero when a PDF was assembled from public page
  images.
- **Check alternate titles for theses.** Search the degree year and author in the university's
  catalog, departmental lists and commencement programs, which may word the title differently.
  Confirm the degree, adviser and year before treating a result as the same thesis.
- **Regional digital libraries** (national libraries, university repositories, regional natural
  history archives) often hold old journal runs that the big indexes miss. Search them when the
  journal was published in that country or region.
