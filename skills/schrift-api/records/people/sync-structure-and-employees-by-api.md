# Keep structure and employees in step with an HR system

**Asks like:** синхронізація з 1С кадри, як передавати співробітників з нашої системи, выгружать оргструктуру автоматически, оновити співробітників файлом, чому імпорт нічого не змінив, "На посаду … штатно призначений …"
**In short:** An integration can add, change and remove organizations, departments, positions, employees and assignments through the public API. A file loaded in the web app can add records but cannot correct existing records.
**Not this:** a one-time first load from a file -> `import-employees.md`; getting the key -> `../api/get-key.md`; counterparties and company lists -> `../api/directories-sync.md`.

## Where
- API package: `ImportDictionaries` (adds, changes and deletes in one call).
- API one by one: `ListOrganizations`, `ListDepartments`, `ListPositions`, `ListEmployees`, `ListAssignments`, the matching create and update operations (`CreateEmployee`, `UpdateEmployee`, `CreateAssignment`), `SendEmployeeInvitation`, `ChangeEmployeeLogin`.
- Web: loading a file ("Завантажити з файлу", "Завантажити шаблон файлу").

## Who can
A key with the right "Організаційна структура та Співробітники" at change level; `SendEmployeeInvitation` needs the right "Запрошення співробітника" at change level, and `ChangeEmployeeLogin` also needs a key of the owner or an administrator (the login of an owner - only of an owner). A key has the rights of its position. A key marked for an AI is refused irreversible operations until they are allowed for it: among them `ImportDictionaries` as a whole, invitations, login changes, new and changed assignments, position changes and deletions.

## Before you start
- Give every record a permanent key of your system. Records made by hand have no such key and are addressed by their Schrift id.
- Order: organization, department, position, employee, assignment.
- **One staff person per position at a time.** A new staff assignment that overlaps the present one is refused: "На посаду … штатно призначений …" - the most frequent refusal of such integrations. The same holds for "Виконання обов'язків". One `ImportDictionaries` call makes all additions first, then changes, then deletions, so ending the old assignment and adding the new one in the same call is always refused. Make two calls: first end the old one (`ModifyAssignments` or `UpdateAssignment` with an end date earlier than the new start; the same minute overlaps), then add the new one. Do not delete the old one instead: that is for good.

## Already filled in
none

## Steps
1. Read what already exists with the list operations.
2. Send `ImportDictionaries` with your keys, or create and update records one by one.
3. Read the answer: a record can be reported as skipped.
4. For each new employee with a current assignment call `SendEmployeeInvitation`.

## What it does not do
- `ImportDictionaries`: a change or deletion of an item that is not found is skipped; new organizations, departments, positions and employees without a key are not added; assignments without a key are added again, so repeating can double them.
- Creating an employee sends no invitation.
- An existing record is not updated by adding it again in `ImportDictionaries`: it is reported as already existing; send a change.
- A file loaded in the web app adds records and never changes existing ones: it reports how many rows were skipped ("Файл завантажено частково: додано …, пропущено … (ключ уже є: …, без ключа: …)") and a repeated file corrects nothing.

## What happens by itself and to others
- An error in `ImportDictionaries`, one refused assignment too, cancels the whole package: correct that item and send all of it again.
- **Cannot be undone:** a deletion, in the package or by a delete operation, removes the record for good.
- **Opens access:** a new assignment gives an employee who already signs in the rights and documents of the position.
- Creating one record with a key that already exists is refused with a conflict that names the existing record: update it instead. If several records share the key, correct the duplicates and address them by their Schrift id.
- `UpdateEmployee` changes only the fields you send; the active flag deactivates the employee, and is refused while they have a current assignment: end it first (`UpdateAssignment` with the end date).
- **Sends a message:** `SendEmployeeInvitation` sends a letter and the new user counts in the tariff user limit.
- A department is archived by `UpdateDepartment` with the active flag off; it is refused while it has active child departments, positions or registration journals.
- The owner role follows the same rules as on screen (`owner-role.md`): a key whose employee has no staff assignment with the role "Власник" is refused when it gives or takes that role, and in a package the whole package with it.
- `ListAssignments` finds assignments by your keys through the list parameter `AssignmentExternalKeys`; without it all assignments are returned, other filters still apply.

## Limits
`ChangeEmployeeLogin` works only for employees who sign in with the company's single sign-on and belong to one company ("Email для входу співробітника … не можна змінити: …"). Request limits of the API apply.

## Undo
There is no common undo: correct with the next update; deactivating is safer than deleting.

## Related
- needed first: `../api/get-key.md`
- usually next: `invite-employee.md`
- instead: `employee-leaves.md` - what a dismissal includes besides deactivation
