# Overlays

An overlay adds your own details to a public skill without changing it. Name the file after the
skill, for example `library-to-zotero.md`. Each public skill reads its overlay first, if one exists.

Write overlays as additions, for example:

> In addition to the public skill: my library's LibKey ID is in my private guidance; save
> downloaded PDFs to my Downloads folder and delete them after importing.

Overlays are read when a skill opens, so they take effect in the next chat without running sync.
