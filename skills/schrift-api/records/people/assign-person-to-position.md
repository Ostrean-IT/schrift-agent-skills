# Put a person on a position

**Asks like:** призначити на посаду, поставити людину на вакантну посаду, назначить сотрудника на должность, на посаді вже є призначення, скільки людей на одній посаді, сколько человек может быть на должности, друга посада для працівника, прийом нової людини на місце старої, обліковий запис співробітника видаляється
**In short:** An assignment gives the person the documents of the position, predecessor's included, with the roles and level set in it. Check them: the window ticks all roles of the position, signing ones too, and the level "Конфіденційний", without secret documents.
**Not this:** a colleague fills in for an absent holder -> `substitute-during-absence.md`; only the dates change -> `assignment-dates.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> tab "Призначення" -> button "Призначення" ("Створити призначення" for a person with none).
- "Організаційна структура" -> the position -> tab "Призначення" -> "Призначення"; or "Створити" -> "Призначення" (this button is not shown to a department administrator).
- API: `CreateAssignment`. Many at once: `import-employees.md`.

## Who can
- Right "Організаційна структура та Співробітники" with change level.
- A department administrator: only positions of their departments.
- A position with the owner role: only an owner with a staff assignment, or, if no staff owner has signed in for 7 days, anyone with the right; otherwise "Цю дію може виконати тільки співробітник, який має штатне призначення з роллю Власник".
- A position with the administrator role: an owner or an administrator.

## Before you start
- The position is active and not kept only for official documents: "Посаду … деактивовано".
- The employee is active: "Активуйте співробітника, щоб створити призначення". A blocked person is not offered.
- "Обліковий запис співробітника … видаляється": the person asked to delete their Schrift account. Only they can stop it: they sign in within 14 days of asking, which restores the account; then assign again.
- At one time a position has at most one "Штатне призначення" and one "Виконання обов'язків"; "Реферування" - any number. One person has one assignment of any type on the same position at a time.
- A new staff start must be later than the previous staff end - the same minute counts as overlap: "У зазначеному періоді на посаді є активне призначення" or "На посаду … штатно призначений …".

## Already filled in
| | From the employee's card | From the position |
|---|---|---|
| "Тип призначення" | "Штатне призначення"; another type if there is already a staff holder | "Штатне призначення"; "Реферування" if there is already a holder |
| "Рівень доступу" | "Конфіденційний" | "Конфіденційний" |
| "Початкова дата" / "Кінцева дата" | now / empty (no end) | now / empty |
| "Ролі" | all roles of the position | all roles of the position |

The roles and level are preset like this for an acting person and a referent too.

## Steps
1. Choose the position or the employee.
2. Check the type: it cannot be changed later.
3. **Opens access:** set "Рівень доступу" for this person: "Базовий" is the narrowest, "Конфіденційний" the middle one, "Секретний" the widest - with the preset middle one a successor does not see the predecessor's secret documents. Untick roles the person must not have, "Власник" and "Адміністратор" too if the position has them (at least one role stays).
4. Press "Створити".

## What it does not do
- Does not invite the person: without an account they still need `invite-employee.md`, and that is possible only once the assignment has started - with a start tomorrow invite tomorrow.
- Does not end their other assignments.
- Does not bring the documents of their former position.

## What happens by itself and to others
- **Opens access:** the person sees what the position has, earlier documents and the predecessor's personal chats included, within the level; with the company setting on, personal chats without a task waiting for the position close for a new staff holder -> `personal-chats-on-staff-change.md`.
- A future assignment starts by itself.
- **Another way:** whoever may assign people can put themselves on a position, as an acting person or a referent too, and then sees its documents. The working holder gets a letter about it and it stays in the change history; on a vacant position nobody is told.
- **Sends a message:** about a minute later the person gets a letter if they have an account; about an acting person or a referent the holder is told too.
- A new staff holder starts automation rules with the trigger "Нове штатне призначення на посаду"; acting and referent ones do not.
- Who may write to the position does not change: that belongs to the position.

## Limits
Free tariff: a limit of working users - "Перевищений ліміт кількості користувачів …".

## Undo
Delete it while it was never used; later only end it - `end-assignment.md`.

## Related
- needs first: `create-position.md`, `create-employee.md`
- have the newcomer get chosen documents by itself: `../automation/rule-for-new-person.md`
- whole transfer: `employee-moves-to-another-position.md`
- two jobs: `one-person-two-jobs.md`
