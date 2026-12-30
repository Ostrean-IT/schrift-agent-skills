# Rename a position or move it to another department

**Asks like:** перейменувати посаду, перенести посаду в інший відділ, змінити назву посади англійською, посада перейшла в інший підрозділ, переименовать должность, після перенесення бачить старі журнали
**In short:** The person, roles, documents and tasks stay with the position. Moving does not change its journal rights and communication rules: the old department's stay, the new department's are not given.
**Not this:** a person goes to another position -> `employee-moves-to-another-position.md`; moving a whole department -> `move-department.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position. Name - in the header of the card (or in the list on the tab "Посади" of the department); "Додати міжнародну назву" and "Розташування посади у структурі" - in the tab "Відомості".
API: `UpdatePosition` (`DepartmentId` moves it). A key "for AI" is refused until the company allows it irreversible actions.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". To move, an administrator of a department must administer both the old and the new department: otherwise "Доступ заборонено: це поза підрозділами, які ви адмініструєте".

## Before you start
The position is active. The organisation can be changed only within the same kind of structure (working or legal).

## Already filled in
The current values. "Перенести посаду" appears only after another "Підрозділ" or "Організація" is chosen.

## Steps
Rename: click the name, type, click outside the field.
Move:
1. Tab "Відомості" -> choose "Організація" and "Підрозділ".
2. "Перенести посаду". "Відміна" returns the old values.
3. Tab "Журнали" -> "Редагувати": tick "Реєстрація" for the journals of the new department and untick it for the old ones -> save. Do not tick "Читання" without need: it opens all documents of that journal to the position.
4. Tab "Комунікації": set whom it can write to.

## What it does not do
- Does not add or remove journals, communication rules, roles, or administration of departments.
- **Another way:** the position still sees the old department's documents, by access already given and by its old journals -> `close-position-access.md`.
- Does not free it from being "Керівник підрозділу" of the old department.

## What happens by itself and to others
- Everyone who works on the position moves with it.
- Its manager, taken from the head of its department, becomes the head of the new department.
- An administrator of the new department can manage it; one of only the old department no longer can.
- Contact cards seen by counterparties are recalculated.
- Where the international name is filled in, a colleague sees it instead of the main one by country and interface language: with the Ukrainian or Russian interface - for every country except Ukraine, with any other language - for every country except Great Britain and the USA. No country set: the main name.

## Limits
- An emptied name is not saved: the former one stays.
- Names may repeat: another position may have the same name.
- Each change is written to "Історія змін" of the position.

## Undo
Rename or move back; journals and rules changed by hand are returned by hand.

## Related
- instead, when only the person changes place: `employee-moves-to-another-position.md`
- usually next: `set-department-head.md` - if it led the old department
