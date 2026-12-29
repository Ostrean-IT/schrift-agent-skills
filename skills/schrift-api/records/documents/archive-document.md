# Archive a registered document

**Asks like:** як архівувати договір, де архів документів, перенести в архив старые документы, зберігати документи роками
**In short:** The web app has no button for it: a registered document simply stays in the list; a document archived through the API disappears from "Документи" under every filter.
**Not this:** download everything for your own storage -> `download-with-signatures.md`; remove a mistake -> `delete-document.md`; stop an unregistered one -> `reject-document.md`.

## Where
- No menu item and no bulk way in the web app.
- API: `ArchiveDocument` and `ReturnDocumentFromArchive`; `ListDocuments` by the status "Архів" reads archived documents back.

## Who can
A position that has access to the document and may act on documents ("Об'єкти - Дії").

## Before you start
Only a registered document can be archived. Before archiving by API, tell the person it will leave the list "Документи".

## Already filled in
none

## Steps
1. To keep documents at hand in the web app, do nothing: they stay registered and are found by filters and search (`find-documents.md`).
2. To group them, use tags or a folder (`tags.md`, `folders.md`).
3. Archiving by API: call `ArchiveDocument` for each registered document.

## What it does not do
- It is not the trash: nothing is erased.
- It does not make a copy for you: export is `export-list.md`, files are `download-with-signatures.md`.

## What happens by itself and to others
- An archived document has the status "Архів" and is not shown in the list "Документи" for anybody, whatever filter is set.
- It cannot be rejected while archived.
- Its messages can still be found with "Шукати всюди" in "Комунікації".

## Limits
none

## Undo
`ReturnDocumentFromArchive` gives the status "Зареєстровано" back.

## Related
- instead: `download-with-signatures.md` - keep your own copy
- instead: `find-documents.md` - old registered documents stay searchable
