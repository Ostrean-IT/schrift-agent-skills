# Search everything you may see, also inside files

**Asks like:** знайти по слову все, де ми це обговорювали, пошук по тексту договору, найти по всей системе, искать внутри PDF, виконується індексування даних, "Пошук за текстом тимчасово недоступний"
**In short:** "Шукати всюди" looks across documents, tasks, chats and letters by their own words and messages, but it does not read file contents.
**Not this:** narrow a documents list by type or signer -> `find-documents.md`; keep a selection -> `saved-filters.md`.

## Where
- "Комунікації" -> the line "Шукати всюди".
- File contents: section "Файли", search with "Шукати за вмістом файлів".
- API: `ListDocuments`, `ListTasks`, `SearchEvents`, `SearchFiles`; `ListDocuments` can include file text (`IncludeFileContent`).

## Who can
Everyone, within what they have access to. Search inside files needs the Premium or Enterprise plan.

## Before you start
There is no separate search button in the main menu: use the line in "Комунікації".

## Already filled in
Typing clears the chosen dates and, except in "Видалено", switches the feed to all events and clears the object type.

## Steps
1. Type at least 2 characters into "Шукати всюди". One word of 3 or more letters also matches inside words; several words match from their beginnings unless "Шукати за будь-якою частиною слова" is on.
2. Narrow by the object type icons and filters.
3. For deleted objects choose "Видалено": the line becomes "Пошук видаленого".
4. For a phrase that is only inside a file, open "Файли", tick "Шукати за вмістом файлів" and search there.

## What it does not do
- Text on photos and scans is not found, also a scan inside a PDF: search by the subject, description or date, and put key words into the description of new ones.
- The lists "Документи" and "Комунікації" have no file-content checkbox; its absence there says nothing about the tariff.
- Objects you have no access to are never shown.

## What happens by itself and to others
A notice that there are no exact matches means only similar results are shown; similar results do not search file text.

## Limits
- "Пошук за текстом тимчасово недоступний. …" appears on any failure of the text search; it does not mean that nothing was found. Clear the search line and narrow the list by filters (counterparty, type, dates): lists without a search text keep working. Search by number is a text search too. Repeat later; if it lasts, write to support.
- On the Free and Pro plans the files' text is not searched.

## Undo
Clear the line to return to the feed.

## Related
- instead: `find-documents.md` - when you know it is a document
- after: `open-access.md` - a colleague cannot find what you see
