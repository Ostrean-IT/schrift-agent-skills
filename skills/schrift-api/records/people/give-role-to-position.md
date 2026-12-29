# Give a role to a position or take it away

**Asks like:** дати права адміністратора, зробити співробітника адміністратором, додати роль посаді, забрати роль, дав роль а нічого не змінилось, выдать права должности
**In short:** A role is first added to the position and then switched on for the people working there. Added to the position only, it gives a person nothing.
**Not this:** the position already has the role, only one person needs it -> `change-roles-of-one-employee.md`; rights inside the role -> `create-role.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> tab "Ролі" -> "Редагувати".
Several positions at once: "Довідники" -> "Ролі" -> the role -> tab "Посади" -> "Редагувати".
API: `UpdatePosition` (`PositionRoles`), `UpdateRolePositions`, `ListPositionRoles`; for people - `UpdateAssignment` (`AddRoles`). A key "for AI" is refused until the company allows it irreversible actions.

## Who can
On the position: the right "Організаційна структура та Співробітники", "Зміна"; on the role: the right "Ролі", "Зміна". In addition:
- "Власник", "Адміністратор" - given to a position and taken off it only by an employee with a staff assignment with the role "Власник": "Цю дію може виконати тільки співробітник, який має штатне призначення з роллю Власник".
- Other roles, the company's own too - "Власник" or "Адміністратор".
- A role with a superadmin right or the change of "Загальні налаштування" is switched on or off for people only by a staff owner (or when all owners are away 7 days).
- "Зовнішні комунікації" - anyone with the right "Організаційна структура та Співробітники" (change), while the company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам" is on; otherwise as other roles.
- An administrator of a department without "Власник" or "Адміністратор" can give or take only "Зовнішні комунікації", and only while that setting is on. Any other role, "Управління довідниками" and "Адміністратор підрозділу" too, is refused: "Тільки співробітник, який має штатне призначення із роллю Власник або Адміністратор, може виконати цю дію".

## Before you start
The position is active and belongs to the working structure: positions of the legal structure have no roles. An archived role cannot be chosen.

## Already filled in
- The four basic roles are ticked and locked: they are on every position.
- In the window "Надання ролей співробітникам" everyone assigned now or in future is ticked.

## Steps
1. Tab "Ролі" -> "Редагувати" -> tick or untick -> "Зберегти".
2. For "Власник" confirm "Зберегти зміни?" if it is asked; do not count on being warned.
3. In the window "Надання ролей співробітникам" leave ticked those who get the role -> "Готово". It opens only if somebody is assigned. From the role's tab "Посади" it opens only for a position with two or more people: a single person gets the role at once, without asking.
4. For "Адміністратор підрозділу" also add the position on the tab "Адміністратори" of the department -> `appoint-department-administrator.md`.

## What it does not do
- **Does not work when:** the role is on the position but the person is unticked in the window: they do not get it.
- **Another way:** being "Адміністратор" does not by itself open other people's documents, but there are two ways to them: assign oneself to another position, or, with no assignment, open its objects to one's own position ("Змінити доступ до об'єктів" -> `open-position-objects-to-another-position.md`; "Власник" and "Адміністратор" have this right by default). Both work on another administrator's position too. A position with "Власник" is filled only by a staff owner (when all owners have been away for 7 days - also by others who may assign people), and its objects are opened only by a staff owner.
- Taking the role away does not take away what the person did with it: documents opened to their position and assignments to other positions stay -> `close-position-access.md`, `end-assignment.md`.
- Through the API, adding a role to the position does not switch it on for people already working there; that is a separate call.

## What happens by itself and to others
- **Opens access:** the new rights act at once, without signing in again, on the positions the person has ticked in the positions menu ("Застосувати").
- **Opens access:** a person assigned to the position later is offered all its roles already ticked, this one too; an assignment created through the API without a list of roles gets all of them.
- Taking a role off the position switches it off for everyone working there, substitutes too.
- Nobody gets a notice about the change.

## Limits
- The basic roles cannot be taken off a position; what a person has of them is set in the assignment.
- "Власник" is taken off only if another active position with this role and an active staff employee remains -> `owner-role.md`.

## Undo
Tick the role again; people are chosen again in the window (from the role's "Посади" tab a single holder gets it at once, without it).

## Related
- needs first: `assign-person-to-position.md` - there must be someone to switch it on for
- usually next: `appoint-department-administrator.md`
- instead, when someone's section is missing: `missing-section-or-button.md`
