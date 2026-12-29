# Create a department

**Asks like:** створити відділ, додати підрозділ, новий відділ всередині іншого, создать подразделение, як завантажити всю структуру з файлу, не можу створити відділ першого рівня, "Підрозділ … деактивований"
**In short:** Adds a department to an organisation. The registration journals are not created unless the box is ticked by hand, and without journals its positions get no right to register documents.
**Not this:** adding a workplace -> `create-position.md`; putting an existing department elsewhere -> `move-department.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> "Створити" -> "Підрозділ". For a child department: open the parent's card -> "Підрозділ". The menu "Створити" also offers "Організацію" (another legal entity in the account; on the free tariff it is inactive with the note "✨ Доступно у" followed by the Pro mark), "Посада", "Співробітника" and "Призначення".
API: `CreateDepartment` (needs an external key; an existing key gives an error; `CreateJournals` creates the journals).
A key "for AI" may create departments without any extra permission from the company.
Bulk: "Завантажити з файлу" -> "Завантажити шаблон файлу", then "Завантажити свій файл"; API `ImportDictionaries`.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна" (by default "Власник", "Адміністратор", "Адміністратор підрозділу").
An administrator of a department (without "Власник" or "Адміністратор") creates only inside departments they administer, never on the first level: "Доступ заборонено: це поза підрозділами, які ви адмініструєте". The header button "Створити" is absent for them.

## Before you start
The organisation and the parent department are active.

## Already filled in
- "Код" is proposed from the number of departments already there and cannot be edited in this window. It is not recalculated when another parent is chosen, so it can repeat an existing code; correct it later in the card.
- "Підрозділ першого рівня (немає вищого підрозділу)" is ticked, unless the window was opened from a department.
- "Створити журнали реєстрації: вхідних, вихідних, внутрішніх документів та цінностей" is not ticked.

## Steps
1. "Створити" -> "Підрозділ".
2. Fill "Назва"; choose "Організація" if there are several.
3. For a child department untick the first-level box and choose "Вищий підрозділ".
4. If the department will register documents itself, tick the journals box (there is none in a legal structure).
5. "Створити".

## What it does not do
- Does not create positions and does not set a head.
- The window closes at once, before the server answers; a refusal comes as a separate message, so check that the department appeared in the tree.

- Box not ticked: journals are created, or positions get rights to existing ones, later -> `../registration/journals.md`.

## What happens by itself and to others
- **Opens access:** administrators of the parent department become administrators of the new one.
- With the journals box ticked, four journals appear and every position created later in this department gets the right to register in them (not to view them).

## Limits
In a file import an error in one row stops the whole load; sheets with unknown names are skipped with a warning.

A deactivated department is refused with "Підрозділ … деактивований" (adding a position, journal or administrator to it) or "Підрозділ … деактивовано" (it is a recipient in a message, route, template or rule). Press "Активувати" in its card, or choose another department there.

## Undo
A department without positions and journals can be archived or deleted -> `delete-department.md`.

## Related
- usually next: `create-position.md` - a department without positions has nobody in it
- usually next: `set-department-head.md`
- usually next: `appoint-department-administrator.md`
