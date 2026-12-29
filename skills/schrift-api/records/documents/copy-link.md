# Send a colleague a link to a document or a task

**Asks like:** як скинути посилання на документ, колега відкриває задачу замість документа, ссылка на договор, чому колега не бачить за посиланням
**In short:** Use the copy-link icon next to the number, not the browser address bar. A link gives no access.
**Not this:** giving access -> `open-access.md`; a link for people outside the company -> `guest-link.md`.

## Where
- In the right panel's path line, hover over the number (`#…` for a document, `Т…` for a task): the icon "Копіювати посилання".
- API: look for the operation in the OpenAPI file.

## Who can
Anyone who has the object open.

## Before you start
The colleague must already have access, otherwise the link opens the page "Відмовлено в доступі" for them.

## Already filled in
none

## Steps
1. Open the document or task.
2. Hover over its number and press "Копіювати посилання".
3. Send the link.

## What it does not do
- Does not open access to the object.
- The address bar is not the same: copied from the "Задачі" section it can open a task instead of the document.

## What happens by itself and to others
none

## Limits
none

## Undo
none

## Related
- `open-access.md`
