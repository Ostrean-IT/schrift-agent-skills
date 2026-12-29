# Find documents with the list filters

**Asks like:** знайти договір по контрагенту, відфільтрувати документи за місяць, хто ще не підписав, найти документы клиента, показать все где ждём подписи
**In short:** Filters and the search line work inside the chosen main filter, and the default "Контрольні" shows only documents with your active task.
**Not this:** you do not know whether it is a document at all -> `search-everywhere.md`; the same selection every day -> `saved-filters.md`; it should be there and is not -> `document-vanished.md`; what a status means -> `document-statuses.md`.

## Where
- "Документи" -> the main filter -> the field next to it ("Фільтри не вибрано"); the panel "ФІЛЬТРИ" on the left has only part of the conditions.
- API: `ListDocuments`.
- With a microphone the search line can be dictated ("Почніть введення з голосу").

## Who can
Everyone, within what their position may see.

## Before you start
Set the main filter "Усі" unless you need only your own work.

## Already filled in
The list opens on "Контрольні". Conditions can arrive with a link or a saved filter.

## Steps
1. Choose the main filter: "Контрольні" (your active task), "Очікує на мій підпис", "Мої документи" (you are the owner), "Усі".
2. Add conditions in the field: type, journal, "Напрямок", "Статус", parties, tags, access, author, signatures, amount, dates, additional attributes. Author, signatures, amount, "Остання зміна" and attributes are not in the left panel.
3. In a group with several values "І" asks for all of them, "АБО" for any; "≠" hides the chosen value. Not every group has these.
4. To find who has not signed, set the signature state "sent" and the signer together: without the signer you also get documents waiting for your colleagues. "Підписант" also finds documents where this position only sent a row "Підпис" to somebody else: check in the document who has to sign.
5. Forgotten documents: "Остання зміна" -> "Без змін понад 3 місяці" (also 6 and 12).
6. Search line "Пошук в документах": from 2 characters; one word of 3 or more letters is found also inside words, several words from their beginnings. For several words "Шукати за будь-якою частиною слова" searches inside words until the browser tab is closed.

## What it does not do
- The search line here does not read the text inside files (`search-everywhere.md`).
- A notice that there are no exact matches means the rows are only similar: check the spelling.

## What happens by itself and to others
The conditions stay in the page address: the back button returns to them, and a colleague opening the address sees only rows they have access to. A relative period ("today", this week, month or year) stands in the address as fixed dates: a copied link opened later still shows the dates of the day it was copied. Only "Без змін понад 3 місяці" (6, 12) stays relative.

## Limits
Deleted documents show only with the status "Видалено".

## Undo
The cross on a chip or "Скинути фільтри". While a saved filter is open, a condition changed or removed in its window is written into it ("Скинути фільтри" there closes it first): `saved-filters.md`.

## Related
- usually next: `saved-filters.md`
- usually next: `export-list.md`
