# Local Zotero API and import helper

Tested on Zotero Desktop 10.0.2 in September 2026. The helper uploads a PDF in the background
through Zotero's local API. It does not need the Zotero window in front, and it does not use a
cloud API key.

## Local authorization

Base URL: `http://127.0.0.1:23119`. Personal library: `/api/users/0`.

Writes through the local API need an authorization that the user grants in Zotero's own dialog.
The helper reads it from a small JSON file with two fields, `server_id` and `key`. By default the
file is `~/.config/zotero-local-api/local-auth.json`; set the environment variable
`ZOTERO_LOCAL_AUTH_FILE` to use another location. On macOS and Linux the file must be readable
only by its owner (`chmod 600`); on Windows, keep it inside the user's profile. Treat the key as a
credential under the `handle-secrets` skill: never print it, paste it into chat or commit it.

The helper checks that the running Zotero reports the same server identity as the saved file,
refuses redirects, and sends the key only on writes to that exact loopback address. It never
prints the credentials.

If the file is missing, stop before any write and have the user set up local authorization by the
current Zotero version's documented flow. In the tested version, `POST /api/local/authorize` with
an `appName` opened Zotero's approval dialog; the user approved it and chose persistent access, and
the returned server identity and key went into the file above. The agent never approves that
dialog itself. An existing authorization does not authorize unrelated tasks.

A connection failure reading "Operation not permitted" can come from the agent's own sandbox
blocking loopback networking. Request permission for that specific Zotero operation through the
agent's normal approval mechanism. Do not conclude that Zotero's API is disabled, and do not
restart Zotero for it.

## Inputs

List collections with `collections`, which prints each key and its full parent/child path, and
pass the chosen key explicitly. For a group library, put `--library groups/NUMERIC_ID` before the
command. Group writes depend on the user's permissions in that group and were not tested live.

The metadata file is a Zotero journal-article object. Supply verified fields, for example:

```json
{
  "itemType": "journalArticle",
  "title": "Verified article title",
  "creators": [{"creatorType": "author", "firstName": "Given", "lastName": "Family"}],
  "date": "2022",
  "publicationTitle": "Journal name",
  "volume": "849",
  "issue": "8",
  "pages": "1855-1869",
  "DOI": "10.1007/s10750-022-04831-x",
  "url": "https://doi.org/10.1007/s10750-022-04831-x"
}
```

The example shows the shape, not a citation to import; replace every bibliographic field. Apply
`zotero-reference-standards` to the fields before writing the file. The helper ignores record
keys, versions, timestamps and collection memberships in the file and uses the collection given on
the command line. A reused record keeps its existing bibliographic metadata.

## What the plan reports

`import-pdf` without `--apply` reads the library and the PDF and prints the proposed action: page
count, SHA-256 checksum, and whether the DOI appears in the first two pages' extracted text. A
missing DOI does not prove a mismatch; scanned and older PDFs often need the title and authors
checked by eye. The helper's own final check covers stored bytes and collection membership; the
agent checks that the PDF is the right work before applying. Run imports one at a time: separate
helper processes do not coordinate.

Matching uses the normalized DOI, then the exact normalized title. Conflicting DOI and title
candidates, or several matches, stop the helper until a record is chosen with `--item-key`. An
existing attachment with the same bytes is reused; a differently encoded PDF of the same article is
not assumed identical. The helper never overwrites a populated attachment and never deletes or
moves the source file.

## Write sequence

1. Create or reuse the parent record; add the collection without removing other memberships.
2. Create a child `attachment` with `linkMode: imported_file` and `contentType: application/pdf`.
3. Authorize the file with `POST /items/KEY/file` and the form fields `md5`, `filename`,
   `filesize`, `mtime` (milliseconds) and `contentType`, using `If-None-Match: *` for the empty
   attachment.
4. POST the bytes to the returned local upload URL, then register the upload by posting
   `upload=uploadKey` to the file route, again with `If-None-Match: *`.
5. Read `/items/KEY/file/view/url`, compare the stored file's SHA-256 with the source, and confirm
   the parent's collection membership.

Encode spaces in form fields as `%20`, not `+`; Zotero keeps a literal `+` in the stored filename.
The tested endpoints are defined in Zotero's bundled `server_localAPI.js`, inside `omni.ja`.

On failure, keep the reported keys and inspect them before another write. After an interruption
the helper can reuse an empty attachment with the expected filename; an uncertain registration or
several empty matches needs inspection first. Never report a PDF as attached before its stored
bytes are verified. A verified local attachment does not show that Zotero has synced it to the
cloud.

## Maintenance

`python scripts/test_zotero_pdf.py`, run with a Python that has `pypdf`, checks the helper
offline with temporary files and a simulated Zotero. It never contacts the live library or reads
the saved authorization.
