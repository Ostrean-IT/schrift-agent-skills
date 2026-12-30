# Switch roles on or off for one employee

**Asks like:** забрати право підпису у співробітника, дати права тільки одному з двох на посаді, зробити лише перегляд, роль на посаді є а в людини немає, у замісника не всі права, отключить роль сотруднику
**In short:** Chooses which roles of the position act for this person. Only roles the position already has are offered; unticking all of them saves nothing and gives no message.
**Not this:** the role is not on the position yet -> `give-role-to-position.md`; stopping the person's work -> `end-assignment.md`, `block-employee.md`.

## Where
"Адміністрування" -> "Довідники" -> "Співробітники" -> the employee -> tab "Ролі" -> "Редагувати".
API: `UpdateAssignment` (`AddRoles`, `DeleteRoles`, or `Roles` that replaces all), `ListEmployeeAssignmentRoles`. Send the end date of the assignment in the same call: if it is omitted, the assignment becomes open-ended.

## Who can
The right "Організаційна структура та Співробітники", "Зміна". In addition:
- basic roles, and "Зовнішні комунікації" while the company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам" is on, - also an administrator of the department;
- "Адміністратор" - "Власник" or "Адміністратор";
- the company's own roles and "Управління довідниками" - anyone with this right, except an administrator of a department;
- "Власник" and roles that allow changing "Загальні налаштування" or carry a superadmin right ("Super Admin", "Super Admin API", "API лише ActAs (читання очима посад)"), the company's own too - an employee with a staff assignment with the role "Власник" (others with this right only when all owners have been away for 7 days); "Власник" on another person's staff assignment is switched off, by another owner too, only under the 14-day rule of `owner-role.md`.

On a position that has "Власник", changing any role of anybody there also needs such an owner (or all owners away 7 days); on a position that has "Адміністратор" - "Власник" or "Адміністратор".

## Before you start
The employee is active and has a current assignment; otherwise "Ролі не показані, тому що у співробітника немає діючих призначень."

## Already filled in
Each current assignment is shown separately, with the roles its position has and the ones switched on now.

## Steps
1. Tab "Ролі" -> "Редагувати".
2. Tick or untick roles under the right position.
3. "Зберегти".

To take away signing: leave "Користувач, усі права крім підпису" and untick "Користувач, усі права". This takes away approving, visas and confirmation too: they are one right with signing. For reading only: leave "Користувач, лише перегляд".

## What it does not do
- Does not change roles of the position or of other people on it.
- Does not add a role the position does not have: "Додавання ролей проводиться через зміну властивостей посади в Організаційній структурі".
- **Another way:** the person can still sign or act through another position or a substitution: rights of each are separate. Check there too.
- "Адміністратор підрозділу" is switched off here for one person; deleting the position on the tab "Адміністратори" of the department takes it from everyone on that position.
- **Does not work when:** everything is unticked: the old roles stay, without a message.

## What happens by itself and to others
- **Opens access:** acts at once, without signing in again.
- A new assignment of the person or of somebody else on this position starts again with all roles of the position ticked.
- Rights add up: with both "Користувач, усі права" and "Користувач, усі права крім підпису" the person can sign.
- For an assistant ("Референт") on a position with no executor only reading acts, whatever is ticked.

## Limits
At least one basic role stays on an assignment: "Роль "{роль}" не може бути вимкнена, тому що дає дозвіл для "{співробітник}" виконувати основні дії".
A refusal `Exceptions.CurrentEmployerOwnerCanDoItOnly` when a program or a person takes "Власник" off somebody, or ends such an assignment, is the protection of an owner: what to do is in `owner-role.md`.

## Undo
Tick the role again.

## Related
- needs first: `give-role-to-position.md`
- instead, for a substitute: `substitute-during-absence.md`
