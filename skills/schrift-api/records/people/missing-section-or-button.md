# A section or a button is missing, or a role does not work

**Asks like:** немає розділу Адміністрування, не бачу кнопку Створити, відмовлено в доступі, дали роль а прав немає, раніше міг а тепер ні, пропала кнопка, нет доступа к разделу, ролі вашої посади не дають потрібного дозволу
**In short:** Rights are taken from the roles switched on for the person on the position chosen now, not from the position itself. Most often the role is on the position but not switched on for the person, or another position is chosen.
**Not this:** one document or task is not visible - that is access to the object, not a role; the person cannot sign in -> `block-employee.md`.

## Where
To check: "Адміністрування" -> "Довідники" -> "Співробітники" -> the employee -> tab "Ролі"; what the role allows: "Довідники" -> "Ролі" -> the role -> "Відомості".
API: `ListEmployeeAssignmentRoles`, `ListPositionRoles`, `ListRolePermissions`.

## Who can
Checking needs reading of "Організаційна структура та Співробітники" and "Ролі". An ordinary employee cannot see it and asks an administrator.

## Before you start
none

## Already filled in
none

## Steps
1. Is the person working now on the position that has the role? With several positions rights come from the ones ticked in the positions menu and confirmed with "Застосувати".
2. Is the assignment current: started and not ended?
3. Tab "Ролі" of the employee: is the role ticked? If not -> `change-roles-of-one-employee.md`. If it is not in the list, the position does not have it -> `give-role-to-position.md`.
4. Does the role have the needed right, "Читання" and "Зміна" -> `create-role.md`.
5. The role is "Адміністратор підрозділу": is the position on the tab "Адміністратори" of the department -> `appoint-department-administrator.md`.
6. The person is "Референт" and nobody else works on the position: only reading acts -> `vacant-position.md`.
7. The section "Аналітика" with "Score" is open by default to everyone through the role "Користувач, Score"; if it is not there, even under "…", that role is not ticked for the person.
8. "Файли" needs no role: it is always on the menu line or under "…" -> `../account/own-profile-and-look.md`.
9. The button depends on the object itself (signed, registered, archived, no right to edit it): a role does not help there.
10. "Доступ заборонено: ролі вашої посади не дають потрібного дозволу": no role ticked for the person on the chosen position has the right for this action, and the text does not name the right. Choose another of your positions if it has the right, or tell the administrator exactly what you were doing. Loading directories from a file needs the change right for every kind in the file: "Організаційна структура та Співробітники" for structure and employees, "Контрагенти" for counterparties and contacts.
11. Almost everything is gone at once and for everybody, or the screen says "Доступ обмежено": the company has not paid for more than 30 days of the block -> `../company/renewal-and-debt.md`. Roles do not help.

## What it does not do
- Signing in again does not help: changes act at once.
- A role does not give access to a particular document.

## What happens by itself and to others
- Without "Читання" the menu item is absent; without "Зміна" the page opens, but the buttons are absent or fields are locked.
- An administrator of a department does not have "Створити" and "Завантажити з файлу" in the header of the structure; they act from the card of their department. Outside it: "Доступ заборонено: це поза підрозділами, які ви адмініструєте".
- A right given by a role ends together with the assignment.

## Limits
Some buttons are absent because of the tariff, not the role: for example "Адміністратори" of a department works from the tariff "Pro".

**Not on production yet:** sections closed for non-payment. Today a company with an overdue payment keeps its sections and can read, so look for the reason in the roles.

## Undo
none

## Related
- usually next: `give-role-to-position.md`, `change-roles-of-one-employee.md`
- instead, for who has which rights by default: `who-manages-structure-and-roles.md`
