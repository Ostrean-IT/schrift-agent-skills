# Move a department under another one

**Asks like:** перенести відділ в інший департамент, змінити підпорядкування відділу, підпорядкувати відділ іншому, зробити відділ першого рівня, переместить отдел в другую организацию
**In short:** Changes the parent or the organisation of a department; everything below goes with it. Its administrators do not change by the move: the old parent's administrators keep it and the new parent's do not get it.
**Not this:** moving one position -> `rename-or-move-position.md`; who leads the department -> `set-department-head.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the department -> tab "Відомості" -> "Розташування підрозділу у структурі" -> "Перенести підрозділ".
API: `UpdateDepartment`: send the organisation together with the new parent. A parent alone is ignored; the organisation alone puts the department on the first level.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department must administer both the moved department and the new parent, otherwise "Доступ заборонено: це поза підрозділами, які ви адмініструєте".

## Before you start
The department is active. It cannot go under itself or its own child: "Підрозділ "{назва}" не може бути переміщено в "{назва}"". It moves only between organisations of the same kind of structure (working or legal).

## Already filled in
The current place. The button "Перенести підрозділ" appears only after something is changed.

## Steps
1. Open the department, tab "Відомості".
2. Choose another "Організація" (shown when there are several), or "Вищий підрозділ", or tick "Підрозділ першого рівня (немає вищого підрозділу)".
3. "Перенести підрозділ". "Відміна" returns the previous values.

## What it does not do
- Does not add the administrators of the new parent and does not remove the old ones. To take the department from the old administrator, remove the row on the tab "Адміністратори" of the moved department itself, after the move; the rest of the old branch stays with them -> `appoint-department-administrator.md`. The new parent's administrators are added on the same tab of the moved department.
- **Another way:** the old manager and the positions of the old branch still see its documents: rights on journals and accesses already given stay -> `close-position-access.md`.
- Does not change positions, people, roles, or the head of the department.

## What happens by itself and to others
- All child departments and positions move together; codes and levels below are recalculated.
- If the department has no head, automation rules that look for one take the head of the nearest department above, so after the move that can be another person.
- The manager of this department's head becomes the head of the new parent -> `set-department-head.md`.

## Limits
One department (with its branch) at a time; there is no bulk move in the screen.

## Undo
Move it back the same way. Administrators stay as they are.

## Related
- usually next: `appoint-department-administrator.md` - set who administers it now
- usually next: `set-department-head.md`
