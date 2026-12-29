# Give one position its own manager outside the department

**Asks like:** функціональний керівник, посада підпорядковується не начальнику відділу, подвійне підпорядкування, вказати іншого керівника для посади, матричная структура, функциональный руководитель
**In short:** "Функціональний керівник" names a second manager for one position; it is used where an automation rule asks for the functional manager, and gives the manager no access by itself. It does not replace the head of the department.
**Not this:** the head of the whole department -> `set-department-head.md`; moving the position to that manager's department -> `rename-or-move-position.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> tab "Відомості" -> "Функціональний керівник".
API: `CreatePosition`, `UpdatePosition` (`FunctionalHeadPositionId`).

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - for positions of own and child departments.

## Before you start
The position is active. The manager is a position of the working structure, not of the legal one.

## Already filled in
Empty for a new position.

## Steps
1. Open the position, tab "Відомості".
2. Choose a position in "Функціональний керівник". It is saved at once.

## What it does not do
- Gives the manager no access to the documents of the position.
- Does not change "Керівник підрозділу"; rules that ask for the head of the department still use that one.
- By itself changes nothing in work: it is shown in the person's card and acts only where an automation rule or a formula asks for the functional manager.

## What happens by itself and to others
While a position is somebody's functional manager it cannot be archived or deleted; choose another one in the dependent positions first.

## Limits
One functional manager per position.

## Undo
Clear the field, or choose another position.

## Related
- instead, for all positions of a department: `set-department-head.md`
