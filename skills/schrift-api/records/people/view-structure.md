# See the departments and positions of the company

**Asks like:** де подивитись оргструктуру, хто в якому відділі, скільки посад у підрозділі, не бачу розділ Організаційна структура, где найти архивный отдел, список должностей компании
**In short:** Opens the tree of organisations, departments and positions. The section is visible only with the right to read it; archived departments and positions are hidden until "Архів" is switched on.
**Not this:** who may change the structure -> `who-manages-structure-and-roles.md`; free positions only -> `vacant-position.md`.

## Where
"Адміністрування" -> group "Довідники" -> "Організаційна структура". The list of people is the item "Співробітники" in the same group.
API: `ListOrganizations`, `ListDepartments`, `GetDepartment`, `ListPositions`, `GetPosition`.

## Who can
The right "Організаційна структура та Співробітники", column "Читання". By default the roles "Власник", "Адміністратор" and "Адміністратор підрозділу" have it. Without it the menu item is absent and the page does not open. With reading only, cards open but fields cannot be changed and "Створити" and "Завантажити з файлу" are absent.
An administrator of one department who has neither "Власник" nor "Адміністратор" sees and changes only their own departments; those above them are shown only as the path, without positions, and other branches are absent. In the header they have no "Створити" and "Завантажити з файлу". Their list "Співробітники" is narrower too: people of their departments and of those above them, and people without assignments.

## Before you start
The person works on an active assignment whose roles include this right.

## Already filled in
"Архів" is off: only active departments and positions are shown.

## Steps
1. Open "Організаційна структура".
2. Expand the organisation and departments, or type at least 2 characters in the search.
3. Click a department or a position: its card opens with tabs, including "Історія змін".
A quick look at a person: hover over their avatar - the card shows the position, the department, the head of the department, the functional manager and contacts.
4. For archived ones switch on "Архів".

## What it does not do
- It does not show the structure as of a past date; but events in documents keep the position and the person as they were at that moment.
- Nothing found gives "Не знайдено результатів по вашому запиту", also when the item is archived and "Архів" is off.

## What happens by itself and to others
none

## Limits
- Search starts from 2 characters.
- The number in brackets after a department counts its active positions, not people.
- "Архів" cannot be switched on when nothing is archived, unless something is typed in the search.

## Undo
none

## Related
- usually next: `create-department.md`, `create-position.md`
- instead, when the section is missing: `missing-section-or-button.md`
