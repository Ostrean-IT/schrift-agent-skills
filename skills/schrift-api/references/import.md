# Loading dictionaries: Excel and ImportDictionaries

Open this file before you advise or make a load of dictionaries (organizations, departments, positions, employees, assignments, counterparties, contacts) from Excel or from another system, and when somebody asks about an import error or data that "did not arrive". Loading is a write: "Safety rules" and "Checks at the moment of a change" in `SKILL.md` apply.

## Which way to load

- **From the web app:** "Upload from file" on the counterparties screen and on the organization structure screen is the same operation as `ImportDictionaries`, as a table. It only adds new rows.
- **Through the API:** `ImportDictionaries` adds, changes and deletes in one package. Use it to change or remove many records at once - people who left, new names, ended assignments (`ModifyEmployees`, `ModifyAssignments`, `DeleteAssignments` and the like) - or change them one by one on the screen.
- **A key marked "Для ШІ"** is refused the whole `ImportDictionaries` (HTTP 422) until a company owner allows it ("A key marked for AI" in `SKILL.md`): give the person the Excel way, or create the records one by one with `CreateAgent`, `CreateContact` and the like.
- **The nomenclature** (goods and services) has its own import; its template is downloaded on the nomenclature screen. User dictionaries have no upload from file; search the API documentation for their values.

## The Excel file

- **Template:** `<company address>/assets/ImportDictionaries.xlsx`, opens without signing in. Give it to the person yourself.
- **Sheets by their English names, exactly:** `Organizations`, `Departments`, `Positions`, `Employees`, `Assignments`, `Agents` (counterparties), `Contacts` (contact persons), `Contact details`. Never translate or rename the sheets; the match ignores letter case. A sheet with another name is skipped, and the web app shows a warning listing the skipped sheets; if no sheet is recognized, the import stops with an error and nothing is loaded.
- **Field names:** the first filled row of a sheet holds them. They are the fields of `ImportDictionaries` in the API documentation (`AgentExternalKey`, `AgentName`, `AssignmentTypeId`, `AccessLevelId`...). Exception, `Contact details`: `ContactTypeName` and `ContactGroupId`.
- **The example row** under the field names in the template: delete it on every sheet, otherwise it is loaded as ordinary data. In a company whose tariff does not include extended administration the example on `Organizations` makes the whole file fail.
- **One wrong row cancels the whole file,** nothing is saved; the error names the sheet and the row.
- **A row whose external key already exists** changes nothing in the existing record.
- **A row without a key:** an employee, position, department, own organization, counterparty or contact person is not created. An assignment without its own key is created.
- **Departments:** the row names its organization (`OrganizationExternalKey`), and the parent department stands above it in the sheet or already exists; otherwise the file fails.
- **Assignments** point to their position by its external key. Positions created earlier by hand have none, so check this before the upload - otherwise the whole file fails.

## Counterparties and contacts from another system

An integrator who asks for "an example of two requests" to create a counterparty with a phone and e-mail usually wants clients from their system without duplicates on repeat, and the `AgentId` for the document party at once.

- **One `ImportDictionaries` does it:** `AddAgents` with `AgentExternalKey` and `AddContacts` with `ContactExternalKey` and the owner's same `AgentExternalKey`. Counterparties go before contacts, and the contact's owner is looked up first among those added in the same request. `AgentId` is in the `Results` row with `Entity` 1 and `Status` 1 (created) or 6 (already existed).
- **Without a key:** a counterparty is skipped with `Status` 4 and no error. A contact is compared with the same owner's contacts by type and value (phone by digits): a match gives `Status` 6 and no new record; a changed type or value creates a new contact while the old one stays. In a company that encrypts on the client there is no comparison - a keyless contact is created on every repeat.
- **A repeat with a key that already exists does not update the record:** `Status` 6, and the old name or phone stays. To change a value send `ModifyContacts` (`ModifyAgents`) addressed by the external key in the same package, or the single `UpdateContact` (`PATCH External/Dictionaries/Contacts`). Say this before the integrator relies on a resend to update data.
- **Single `CreateAgent` and `CreateContact` are strict:** no key - `422`, repeat - `409` with the existing `Id`.
- **In your own packages** pass an external key for every counterparty and contact. If some contacts have none, say before sending that a keyless contact with a changed type or value (or any keyless contact in a client-encrypted company) becomes a new record, and ask for confirmation. (checked 23.12.2026)

## An import error, or data that did not arrive

Vacation balances, positions or employees sent by an accounting system "did not reach everyone": first ask whether the system sends the records in packages.

- **A package is saved whole or not at all.** One refused record rolls back every record of the package, including the external data of employees whose own rows are correct. Say plainly that while the package fails nothing from it is saved, and that repeating it unchanged will not help. The client fixes every named refusal in the export and sends the package again.
- **Take the causes from the whole `422` answer:** the label and message belong to the first refusal, `fields` lists the next independent ones (path of the element and a hint).
- **Do not promise that the package will pass once the first error is fixed.** Consequences (positions of a department that was not created) appear only after their cause is fixed; after a database error no further refusals are collected; a refusal for the key position's rights, or because the tariff does not allow adding organizations, comes alone, before the records are checked.
- **The order of the lists does not matter:** Schrift first adds, then changes, then deletes. A change may use a record added in the same package; an added record cannot rely on a change from it.
- **A `200` answer may still leave items unapplied** (NotFound, Skipped, AlreadyExists, Ambiguous): check the per-item results.
- **Frequent causes:** a position without its department or functional manager, a position that already has a main employee for the same dates, a repeated assignment. An error about the company owner's rights is a separate matter - do not explain missing data with it. (checked 25.12.2026)
