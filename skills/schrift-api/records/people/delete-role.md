# Archive or delete a role

**Asks like:** видалити роль, прибрати стару роль, архівувати роль, немає кнопки видалити роль, удалить лишнюю роль, повернути роль з архіву
**In short:** A role is archived only after it is taken off all positions, and that takes the rights from everyone who had it. It can be deleted only if no position ever had it.
**Not this:** taking the role from one position -> `give-role-to-position.md`; from one person -> `change-roles-of-one-employee.md`.

## Where
"Адміністрування" -> "Довідники" -> "Ролі" -> the role -> "Архівувати", "Активувати" or "Видалити".
API: `UpdateRoleActive`, `DeleteRole`. A key "for AI" is refused for deletion until the company allows it irreversible actions.

## Who can
The right "Ролі", column "Зміна": by default "Власник" and "Адміністратор". Taking the role off positions needs, besides this right, one of these two roles.

## Before you start
- System roles cannot be archived or deleted; they have no such buttons.
- **Does not work when:** any position, even an inactive one, has the role: the button to archive is absent, without explanation; through the API the answer is "Роль {назва} не можна архівувати, поки її використовують посади".
- The button to delete is absent if any position has or ever had the role.

## Already filled in
none

## Steps
1. Open the role, tab "Посади" -> "Редагувати" -> untick all -> "Зберегти".
2. "Архівувати" -> confirm "Архівувати роль?".
3. A role never used: "Видалити" -> confirm "Видалити роль?".

## What it does not do
Archiving does not take the role off positions for you.

## What happens by itself and to others
- Taking it off a position switches it off for everyone working there, at once.
- An archived role cannot be added to a position: "Цю роль не можна буде додати для посади."
- The name of an archived role stays taken.
- **Cannot be undone:** deletion removes the role with its rights.

## Limits
none

## Undo
Archived - switch on "Архів" in the list of roles, open the role -> "Активувати", without confirmation; positions and people are chosen again. Deleted - impossible; create a new one.

## Related
- needs first: `give-role-to-position.md` - take the role off positions
