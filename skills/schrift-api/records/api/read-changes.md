# Read statuses and changes

**Asks like:** показати статус підписання у нашій системі, забрати підписані документи, синхронизировать статусы, хто відкривав документ, задачи из нашей системы, інтеграція не працювала два тижні - що пропустили, адреса запиту списку файлів
**In short:** A program asks which documents and tasks changed, then reads them. The change feed keeps only 14 days, so a program that asks once a month misses changes.
**Not this:** instant notice -> `webhooks.md`; creating -> `create-objects.md`.

## Where
- API: `ListDocumentChanges` (change feed), `ListDocumentIdsByEvents`, `ListDocuments`, `GetDocument` and its plans, events and files (`ListDocumentFiles`, then `DownloadFile`, or `DownloadStampedDocumentFile` for a PDF with signature stamps), `DownloadDocumentsArchive`, `ListAuditJournal`, `SetDocumentExternalKey`.

## Who can
The key sees only what its position sees. The audit journal also needs a tariff with extended administration and the right to see "Історія змін у розділі Адміністрування".

## Before you start
Save the Schrift ids of your documents. External keys on documents, employees, positions and counterparties match records to your system; keys 0-99 are reserved, use 100 and higher or a negative number, a separate one for each integration; a document's key of a Schrift integration cannot be replaced.

## Already filled in
none

## Steps
1. Poll `ListDocumentChanges` with the last `NewMaxChangeId` every few minutes.
2. If `HasMassChanges` is set, a single action changed very many objects: reload the list.
3. Read each changed document, its plans and files. What the status numbers mean: `../../references/api-work.md`.

## What it does not do
- The feed does not say who did what: read the events list.
- `DownloadDocumentsArchive` gives current versions of the main files and signature files, not attachments or earlier versions; if an earlier version was signed, its signature comes without that file. Tasks are not selected.
- A preview of a file carries no signature stamps, and in an encrypted company files come encrypted.
- **Another way:** `DownloadStampedDocumentFile` gives the PDF of one main file with stamps, not in an encrypted company -> `../files/stamps-on-pdf.md`.
- `ListDocumentIdsByEvents` leaves out spam and deleted documents.
- `ListDocuments` gives no total: continue until `IsLastPage`; some filters leave archived documents out.

## What happens by itself and to others
none

## Limits
- Change feed: 14 days.
- **Another way:** for an older or any other period, `ListDocumentIdsByEvents` with the first and last date gives the documents that had events then.
- Audit journal: newest first, by pages, at most 24 months as the company history setting says; openings appear only while that setting is on. `JournalStartDate` in the answer is the day it began: nothing earlier is added.
- Company limits apply (`limits.md`).

## Undo
none

## Related
- usually next: `webhooks.md`
- `create-objects.md`
