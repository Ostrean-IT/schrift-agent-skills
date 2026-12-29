# A document vanished or is not in the list

**Asks like:** пропав документ, не можу знайти договір, куди подівся документ, документ исчез, не вижу то что создал
**In short:** Usually it is only hidden by the main filter, a condition, the status or the chosen position; deletion is one of several reasons.
**Not this:** what a status means -> `document-statuses.md`; find one you know exists -> `find-documents.md`; search everywhere -> `search-everywhere.md`; who sees it -> `who-has-access.md`.

## Where
Records in this order: `find-documents.md`, `search-everywhere.md`, `restore-or-delete-for-good.md`, `open-access.md`, `document-history.md`.

## Who can
Anyone, within what their position may see.

## Before you start
none

## Already filled in
The list opens with the main filter "Контрольні", which hides every document without your active task.

## Steps
1. Set the main filter "Усі". "Контрольні" also drops a document once you finish your task in it.
2. Press "Скинути фільтри", clear the dates, the star and the search text. A saved filter or a link from a colleague brings its own conditions.
3. Check the section: a letter, chat, task, folder or valuable is not in "Документи".
4. Check the status: a deleted one is under "Статус" -> "Видалено"; a rejected one stays in "Усі"; one archived through the API is in none of these (`archive-document.md`).
5. With several positions, choose in the main menu ("Виберіть посаду") the one the document was given to.
6. Ask a participant for a link. If it does not open, you have no access.
7. Created a moment ago and it is not in the list: use the notice "Перейти до документа". The option "Автоматично відкривати створене мною, якщо його немає в поточному списку" is in the employee profile, "Налаштування оформлення" -> "Інші налаштування".

## What it does not do
A status does not say who holds the document: look at the card and the tab "Події".

## What happens by itself and to others
- Access can end without any letter: somebody closed it, the access level was raised above yours, or the document was rejected or deleted and you saw it only through a registration journal.
- To see who did what: the tab "Події", "Фільтр за типами подій"; "Показувати деталі змін" shows changed fields and stages.
- Who deleted a document, also after it was erased, is in the company action journal: API `ListAuditJournal`, the right "Історія змін у розділі Адміністрування" (by default the roles "Власник" and "Адміністратор") and a paid plan. The name of the document shows only to a reader who had access to it.
- A deleted document stays about 30 days, then is erased (`restore-or-delete-for-good.md`).

## Limits
Search and lists show only what the position may see.

## Undo
none

## Related
- usually next: `open-access.md` - the owner adds you again
- usually next: `restore-or-delete-for-good.md`
