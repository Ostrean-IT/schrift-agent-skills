# Set or change the head of a department

**Asks like:** призначити керівника відділу, хто начальник підрозділу, змінити керівника, прибрати керівника відділу, назначить руководителя отдела, що дає керівник підрозділу
**In short:** Names the position that leads the department. It gives no access to the department's documents by itself, and erasing the field leaves the department without a head at once, without a question.
**Not this:** the right to administer the department -> `appoint-department-administrator.md`; a separate boss of one position -> `set-functional-manager.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the department -> tab "Відомості" -> "Керівник підрозділу".
API: `UpdateDepartment` (`DepartmentHeadPositionId`; to leave the department without a head send `DepartmentHeadPositionIdChanged` = true and no head). File import can set it too.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - for own and child departments.

## Before you start
The department and the position are active. The position can be from any department of the company. The head is a position, not a person: whoever works on it is the head.

## Already filled in
The current head, if any.

## Steps
1. Open the department, tab "Відомості".
2. In "Керівник підрозділу" choose a position. If it does not exist, create it from the same field with "Нова посада".

It is saved at once.

## What it does not do
- **Another way:** it opens no documents or tasks of the department to the head, present or future. Let the position read the journals (`../registration/journal-readers.md`) or open the objects (`open-position-objects-to-another-position.md`).
- Does not give the rights "Організаційна структура та Співробітники" or "Ролі", and does not give the right to assign tasks to the people of the department; by default everybody may give tasks to everybody, otherwise the communication rules of positions decide.
- Does not add any role to the position.

## What happens by itself and to others
- Automation rules that send to the head of a department use this position from now on. If a department has no head, they take the head of the nearest department above.
- The manager of an ordinary position is the head of its own department; the manager of the head is the head of the directly higher department only. If that one has no head, no manager is found.
- In "Score" the head sees the results of the department and all departments below, if they have access to "Score".
- While a position is a head it cannot be archived or deleted: "Посада є керівником таких підрозділів: ...".
- The new head gets no notice.

## Limits
One head per department; one position can lead several departments.

## Undo
Choose the previous position. To leave the department without a head, erase the text of the field and click outside it: that is saved too.

## Related
- needs first: `create-position.md`
- needs first: `assign-person-to-position.md` - nobody acts on a vacant head position
- instead, when only one position has another boss: `set-functional-manager.md`
