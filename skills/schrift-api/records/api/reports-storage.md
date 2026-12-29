# Keep accounting reports in Schrift

**Asks like:** зберігати звіти з бухгалтерії у Шрифт, залишки на складі щомісяця в Шрифт, отчеты из учетной системы складывать документами, шукати по тексту звітів
**In short:** An accounting system can put period reports, such as stock balances, production or period totals, into Schrift as electronic documents, where they are stored and searchable.
**Not this:** reports Schrift builds itself -> `../analytics/reports.md`; sending documents for signing -> `create-objects.md`.

## Where
- API: `CreateDocument` with `UploadFile` and `AddDocumentFiles` (see `create-objects.md`), or the integration module of the accounting system.

## Who can
The key's position needs the right to create documents by the chosen template.

## Before you start
Make a template for reports and decide who should receive them; without recipients only the creator sees a report, unless a company rule or the journal opens it.

## Already filled in
none

## Steps
1. Make a key on a position with access to the template (`get-key.md`).
2. Let the program upload the report file and create the document with fields such as the period.
3. Find reports by search or filters.

## What it does not do
- Schrift does not fetch the report itself: the accounting system sends it.
- The template does not add fields or recipients by itself.

## What happens by itself and to others
Company rules run after creation as for any document.

## Limits
Company limits apply (`limits.md`); a repeated request without `Idempotency-Key` makes a second document.

## Undo
Delete or archive the document by the usual rules.

## Related
- `create-objects.md`
- `../documents/search-everywhere.md`
