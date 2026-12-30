# Rename a department or change its code

**Asks like:** перейменувати відділ, змінити назву підрозділу, змінити код підрозділу, виправити помилку в назві відділу, переименовать отдел
**In short:** The name or code is edited right in the card and saved without a button. Changing the code changes the codes of all departments below it.
**Not this:** putting it under another parent -> `move-department.md`; renaming a position -> `rename-or-move-position.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the department: the name is in the header of the card, "Код" is in the tab "Відомості".
API: `UpdateDepartment`.
Moving departments and positions, archiving and deleting them are separate actions, see Related.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - only their own and child departments: otherwise "Доступ заборонено: це поза підрозділами, які ви адмініструєте". With reading only, the fields are not editable.

## Before you start
The department is active. In an archived one the fields are locked; activate it first.

## Already filled in
The current name and code.

## Steps
1. Open the department.
2. Click the name, or the field "Код", and type the new value.
3. Click outside the field: it is saved.

## What it does not do
- An empty value is not saved: the old one returns.
- It does not ask for confirmation.

## What happens by itself and to others
- The new code is carried into the codes of all child departments.
- The change is written to the tab "Історія змін" of the department.
- Captions of who sent or did something keep the department name of that moment; new actions show the new name. Files already saved are not changed by a rename: correct the name in them by hand where it matters.

## Limits
Names and codes may repeat: Schrift does not compare them with other departments.

## Undo
Type the old value again; the codes below are recalculated again.

## Related
- instead, when the parent changes: `move-department.md`
- instead, for a reorganisation with people and documents: `abolish-or-merge-positions.md`
