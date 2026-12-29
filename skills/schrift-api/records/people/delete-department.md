# Archive, restore or delete a department

**Asks like:** видалити відділ, закрити підрозділ, ліквідувати відділ, кнопка видалити неактивна, не можу архівувати підрозділ, вернуть отдел из архива
**In short:** "Архівувати" hides an emptied department and can be reverted; "Видалити" erases it with everything below it, for good, and works only if nothing in it was ever used.
**Not this:** closing a position -> `delete-position.md`; the whole reorganisation with people and documents -> `abolish-or-merge-positions.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the department -> "Архівувати", "Активувати" or "Видалити". Archived departments are visible with "Архів" switched on.
API: `UpdateDepartment` (`IsActive`), `DeleteDepartment`.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - only own and child departments.

## Before you start
- To archive: no active positions, no active journals, no active child departments. Otherwise the button is disabled: "Щоб деактивувати підрозділ, у нього не повинно бути активних посад і журналів", or the server answers "Підрозділ {назва} не можна деактивувати".
- To activate: the organisation and all departments above are active: "Щоб активувати підрозділ, повинні бути активні вищестоящі підрозділи та організація, де він знаходиться".
- **Does not work when:** anything in the whole branch was ever used: "Видалити" is disabled with "Видалити неможливо, поки є: ..." and the list of what holds it (assignments of people, even ended ones, access to documents and tasks, head roles, automation rules, templates, attribute values and so on). A department named in the company settings is refused with "Запис не можна видалити або замінити: він використовується в налаштуваннях".

## Already filled in
none

## Steps
1. Archive or delete its positions and journals first. A position whose person and work continue in another department is moved there instead, with its documents and tasks -> `rename-or-move-position.md`.
2. Open the department -> "Архівувати" -> confirm "Архівувати відділ?" (the question can be switched off for next time, after that the button acts at once).
3. To return: switch on "Архів", open it -> "Активувати" (no confirmation).
4. To erase: "Видалити" -> confirm "Видалити підрозділ?".

## What it does not do
- Archiving does not archive the positions for you and does not touch documents.
- The delete question names only this department, although everything below is deleted too.
- Activating a department does not activate its positions; each is activated separately.

## What happens by itself and to others
- Archived: no positions can be added to it.
- **Cannot be undone:** deleting removes its child departments, positions, journals and administrators with it.
- Archiving one of your own organisations (possible only with no active departments) switches off its exchange with other companies; after restoring, switch the exchange on again. External access of contractors to documents stays open: `add-organization.md`, `Undo`.

## Limits
A department where people have worked usually cannot be deleted, only archived: any past assignment holds it.

## Undo
Archiving - by "Активувати". Deletion - impossible: "Дію не можна скасувати."

## Related
- needs first: `delete-position.md` - positions hold the department
- needs first: `hand-over-position-work.md` - when the positions still have documents and tasks
