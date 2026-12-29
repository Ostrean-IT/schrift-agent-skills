# Appoint or remove an administrator of a department

**Asks like:** дати керівнику керувати своїм відділом, адміністратор підрозділу, щоб сам додавав людей у свій відділ, роль надана але нічого не може, прибрати адміністратора відділу, назначить администратора филиала
**In short:** Lets a position manage people, positions and journals of one department and everything below. The role alone does nothing: the position must be added on the tab "Адміністратори" of the department.
**Not this:** the head of the department, who gets no management rights -> `set-department-head.md`; an administrator of the whole company -> `give-role-to-position.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the department -> tab "Адміністратори" -> "Новий адміністратор".
API: `CreateDepartmentAdmin`, `DeleteDepartmentAdmin`, `ListDepartmentAdmins`.

## Who can
The right "Адміністратор підрозділу" (by default "Власник" and "Адміністратор"). It is a separate right with the same name as the role: the role "Адміністратор підрозділу" does not include it, so an administrator of a department does not appoint others.

## Before you start
- A tariff not lower than "Pro". On the free one the tab "Адміністратори" is still there, but instead of the list it shows "Вирішуйте адміністративні питання швидше за тарифом Шрифт Pro".
- The department is active and belongs to the working structure; in an inactive department or in the legal structure the tab is absent.

## Already filled in
If several people work on the position, the window "Призначити адміністратора" lists them all, ticked.

## Steps
1. Open the department, tab "Адміністратори".
2. "Новий адміністратор" (when there are administrators already, the button is "Адміністратор"), choose the position.
3. If the window with people appears, leave ticked those who get the role -> "Призначити".

To remove: delete the row on the tab of the topmost department this position administers in the present branch -> confirm "Видалити адміністратора?".

After a department was moved out of a branch: the administrators of the old branch stay in it as its own. Remove each on the tab "Адміністратори" of the moved department itself; they keep the old branch. Removing them from the old branch does **not** take the moved department away from them. If the position also administers the new parent, it is removed only there.

## What it does not do
- Giving only the role "Адміністратор підрозділу" in the card of the position changes nothing until the position is added here: "Крім надання ролі, посаду потрібно включити в адміністратори певного підрозділу".
- Being on this tab without the role also gives nothing; the row shows "Роль не надано".
- People assigned to the position later: whether they receive the role - see `assign-person-to-position.md`.
- Removing the administrator leaves the role on the position and its people; it has no effect unless the position still administers another department. Take it off separately if it is not needed.
- **Another way:** it does not by itself open the documents of the department, but this person can assign anyone, themselves too, to a position in their area, with any access level, and then sees the documents of that position. Say it before the rights are given. A position with "Власник" is filled only by a staff owner (when all owners have been away for 7 days - also by others who may assign people), one with "Адміністратор" - by an owner or an administrator.
- Does not let the person change organisations or company settings.
- Communication rules of positions can be changed only when both positions are inside the area.

## What happens by itself and to others
- The role is added to the position; if exactly one person works there, they get it at once: "Додано адміністратора підрозділу. Роль було надано автоматично".
- **Opens access:** the right covers all child departments, and new child departments later.
- A person without "Власник" or "Адміністратор" who becomes an administrator of a department can no longer change the structure outside their departments, even with another role that allows it.
- An employee can be changed, blocked or invited by them only when all current and future assignments of that employee are inside their departments, or there are none.
- They can change the structure, people, invitations and journals inside their area, but not roles such as "Власник", "Адміністратор" or the company's own roles: "Доступ заборонено: адміністратор підрозділу не може змінювати цю роль".
- A department moved here from another branch keeps its previous administrators.

## Limits
Removal goes by the present structure: not possible in a department while the position administers one above it: "Забрати адміністрування можна, вилучивши адміністратора у підрозділі верхнього рівня, до якого він був доданий". It removes the whole branch as it is now, including child departments where they had been added separately.
To pass to the free tariff all such administrators are removed first: "Для переходу на безкоштовний тариф зніміть повноваження адміністраторів підрозділів."

## Undo
Add the administrator again. Separate records in child departments do not return.

## Related
- needs first: `assign-person-to-position.md`
- instead, for a temporary replacement: `appoint-substitute-as-administrator.md`
