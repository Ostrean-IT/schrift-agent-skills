# Create a folder and put documents into it

**Asks like:** створити папку, як скласти документи в папку, де мої папки, папка по клиенту, скопировать папку
**In short:** A folder is a separate object with its own participants; documents are only linked to it, and access to the folder does not open them.
**Not this:** quick grouping that does not need its own participants -> `tags.md`; a documents list with conditions -> `saved-filters.md`.

## Where
- The creation window -> folder; section "Файли" -> switch "Файли" / "Папки" ("Мої папки", "Контрольні").
- A document goes in by a link: the tab "Зв'язки" or the linking block while creating.
- API: `ListFolders`, `CreateFolder`, `UpdateFolder`, `AddDocumentLink`.

## Who can
Whoever may create documents; the folder has its own access.

## Before you start
Decide whether a tag is enough: a folder is for a case that needs its own participants and discussion.

## Already filled in
A copy proposes the name, description and tags of the original.

## Steps
1. Create a folder and give it a name.
2. Link documents to it.
3. Add participants if the case needs them.

## What it does not do
- A linked document is not moved: it stays in "Документи".
- A copy of a folder is empty: only name, description and tags are taken, no linked documents, tasks or participants, and the window does not warn.
- Access to a folder does not open the linked documents.

## What happens by itself and to others
The folder has its own messages and events for its participants. For an overview without folders there are the feed "Розібрати" in "Комунікації", saved filters and analytics (`../analytics/dashboards-and-charts.md`).

## Limits
One document can be linked to several folders; one tag does the same with less work.

## Undo
Remove the link to take a document out; a folder is deleted and restored like other objects.

## Related
- instead: `tags.md`
- after: `links-between-documents.md`
- after: `open-access.md`
