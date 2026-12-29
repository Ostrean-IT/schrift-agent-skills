# Load counterparties and structure from Excel

**Asks like:** завантажити контрагентів з Excel, как импортировать сотрудников списком, залити оргструктуру з файлу, чи оновить повторне завантаження дані, чому з'явилися дублі
**In short:** One Excel template adds counterparties, contacts, employees, organizations, departments, positions and assignments. It only adds.
**Not this:** details for staff and structure -> `../people/import-employees.md`; counterparties -> `../partners/import-counterparties.md`; goods and services -> `nomenclature.md`.

## Where
- "Контрагенти" or "Організаційна структура", button "Завантажити з файлу".
- API: `ImportDictionaries` (can also change and delete records).

## Who can
In the structure: the right "Організаційна структура та Співробітники" with change level, but not a department administrator. In the counterparties: that right and "Контрагенти", both with change level. Counterparty and contact sheets need "Контрагенти", the other sheets "Організаційна структура та Співробітники".

## Before you start
A whole list, or a load that broke off: the order of the work is in `../../references/change-setup.md`, "Data and other systems".

Compare with what is already entered: records typed by hand have no external key and will appear twice.

## Already filled in
The template has eight sheets with headers only.

## Steps
1. "Завантажити шаблон файлу", fill the sheets; do not rename sheets or columns.
2. A copy downloaded earlier may still hold example rows: delete them, they load like any other.
3. Give every record your own external key; other sheets refer to it.
4. "Завантажити свій файл". Try two or three rows first.

## What it does not do
- A record whose key already exists is skipped, not updated.
- A counterparty, contact person, employee, organization, department or position without a key is skipped; an assignment or a contact detail without a key is still added.
- A contact detail that the same person or counterparty already has, of the same type and value, is not added again.
- An assignment without a key that repeats an existing one for an overlapping period is not added twice: it refuses the whole file.
- It sends no invitations -> `../people/invite-employee.md`.

## What happens by itself and to others
**Cannot be undone:** there is no undo of a load; in the web app extra records are archived or deleted one by one. Others see the new records.

**Opens access:** the template has no column for roles, so every assignment loaded from it gets all roles available to the position, signing ones too.

## Limits
All or nothing: one wrong row, for example a counterparty code that another active record has, refuses the whole file and names the sheet and row. A department needs its organization, and its parent above it or already present. Adding own organizations depends on the tariff; if it does not allow this, the whole file is refused.

## Undo
none

## Related
- `changes-reach-users.md`
- `../partners/duplicate-code.md`
