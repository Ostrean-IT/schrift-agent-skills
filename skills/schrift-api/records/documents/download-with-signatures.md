# Download documents together with their signature files

**Asks like:** скачати документ з підписами, архів зі штампами і QR, архів для суду, скачать все подписанные договоры, віддати аудитору
**In short:** There are three archives with different contents. Signature stamps are only in the ones assembled from the card or by ticking documents, not in the archive by filter or by `DownloadDocumentsArchive`.
**Not this:** a list in Excel -> `export-list.md`; everything of a period for the company account -> `../company/download-company-archive.md`; the status "Архів" -> `archive-document.md`.

## Where
- One document: tab "Деталі" -> "..." on the tile "Картка документа" -> "Архів документа (без додаткових файлів)" or "Тільки картка"; also under "Завантаження" in the viewer.
- Many: "Документи" -> menu "⋯" -> "Завантажити архів документів" (the current selection) or "Вибрати для архіву".
- API: `DownloadDocumentsArchive`, `CountArchiveDocuments`; a PDF with stamps, one file per call - `DownloadStampedDocumentFile` -> `../files/stamps-on-pdf.md`.

## Who can
Anyone with access to the document; an outside person with a link too for a single one. A company with encryption is not offered the full archive of one document.

## Before you start
For the selection set the main filter "Усі" first.

## Already filled in
The window proposes a number of documents; the recommendation is no more than 100.

## Steps
1. One document: open it and choose "Архів документа (без додаткових файлів)".
2. Chosen documents: "Вибрати для архіву", tick them or "Вибрати все" (takes the rows already loaded), then "Завантажити архів документів"; up to 100.
3. By filter: "Завантажити архів документів", set "Кількість документів" (more than 100 is typed by hand).

## What it does not do
- "Архів документа (без додаткових файлів)" has the original main files, their PDF copies with stamps, the signature files and the card, not the "Додаткові" files: take them on the tab "Файли" with "Вибрати файли".
- The archive by filter and the one got by `DownloadDocumentsArchive` have the main files as stored and their signatures, without stamps, QR code, card and "Додаткові" files. If a file was replaced after signing, the signature is there without the version it was made for.
- **Another way:** for many documents with visible stamps use "Вибрати для архіву", up to 100 at a time.
- In "Вибрати для архіву" a document signed with КЕП or a seal comes as its full archive, one with only simple signatures as a stamped PDF of each signed file, an unsigned one as all its original files, one without files as its card. In a signed one, files that no signature covers are left out without a message.

## What happens by itself and to others
Both archives of many documents list what could not be collected (deleted, infected, encrypted files) in a text file inside.

## Limits
- "Вибрати для архіву": 100 documents. By API one call gives one page of the selection, 25 documents by default.
- No stamped copy is made when the file has no PDF view, the signature is inside the PDF itself, or the company or the file hides the stamps.
- The QR code is on the files to sign of a registered document, not on additional ones; with the default "При одному підписі" it is left out when there are two or more signatures: `../files/stamps-on-pdf.md`.

## Undo
Nothing changes in the documents: none.

## Related
- instead: `../company/download-company-archive.md` - all documents of a period
