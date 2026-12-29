# Create a role and set its rights

**Asks like:** створити свою роль, налаштувати права ролі, роль тільки для кадрів, дати доступ лише до шаблонів, не можу змінити права системної ролі, создать роль для бухгалтера
**In short:** A new role is empty: it gives nothing until rights are ticked in it, the role is added to positions and switched on for people.
**Not this:** giving an existing role -> `give-role-to-position.md`; what the ready roles can do -> `who-manages-structure-and-roles.md`.

## Where
"Адміністрування" -> "Довідники" -> "Ролі" -> button "Роль" -> window "Створити нову роль". Rights: the role -> tab "Відомості" -> "Налаштування прав" -> "Редагувати". Who has the role now: its tab "Співробітники" (people for whom it is switched on in a current assignment); "Посади" shows only the positions that carry it.
API: `CreateRole`, `UpdateRole`, `UpdateRolePermissions`, `UpdateRolePositions`, `ListRoleEmployees`. A key "for AI" is refused for changing rights and positions of a role until the company allows it irreversible actions.

## Who can
The right "Ролі", column "Зміна": by default "Власник" and "Адміністратор". An administrator of a department only looks. Putting the role on positions needs, besides this right, the role "Власник" or "Адміністратор".
Only an employee with a staff assignment with the role "Власник" may tick or untick in a role: "Super Admin", "Super Admin API", "API лише ActAs (читання очима посад)" and the change of "Загальні налаштування". Exception: all owners absent for 7 days -> `owner-role.md`.

## Before you start
The name is not used by another role, archived ones too: "Роль з такою назвою вже існує".

## Already filled in
The new role is active and has no rights: "Для ролі не налаштовані права виконання дій".

## Steps
1. "Роль" -> "Назва", "Опис" -> "Створити".
2. In "Налаштування прав" -> "Редагувати".
3. Tick "Читання" and "Зміна" for the sections -> "Зберегти".
4. Tab "Посади" -> "Редагувати" -> tick positions -> "Зберегти". Ticking a department or organisation ticks everything inside.
5. If several people work on a position, a window asks who gets the role; a single person on a position gets it at once, without asking.

## What it does not do
- Does not give rights to anyone by itself.
- Does not limit people: rights of all their roles add up, so a narrow role added next to "Адміністратор" takes nothing away.
- **Another way:** it does not by itself open documents of other people; rights are to sections and actions. But a role with "Зміна" for "Організаційна структура та Співробітники" lets the person put themselves on another position and see its documents (one with "Власник" is filled only by a staff owner, or by others when all owners have been away for 7 days; one with "Адміністратор" - by an owner or an administrator). And a role with "Зміна" for "Управління доступом до об'єктів" opens the objects of any position of the company to one's own, with no assignment and no department limit (of one with "Власник" - only a staff owner). Say it before giving such a role.
- There is no copying of an existing role in the screen.

## What happens by itself and to others
- **Opens access:** changed rights act at once for everyone who has the role switched on.
- "Читання" shows a section or a directory, "Зміна" shows its buttons.
- On the tab "Посади", if the one who edits has no right "Організаційна структура та Співробітники" with change level, the role is put on positions but is not switched on for people, and no message about it appears.

## Limits
- "Опис" - up to 100 characters on creation, up to 80 in the card.
- In a system role only the name and description are editable, not rights: it has no edit button for them, only the hint "Для системних ролей зміна налаштування не дозволена".

## Undo
Untick rights, or archive the role -> `delete-role.md`.

## Related
- usually next: `give-role-to-position.md`
- usually next: `change-roles-of-one-employee.md` - to switch it on for a person
