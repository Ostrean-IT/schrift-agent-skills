# Sync directories and tags

**Asks like:** синхронізувати контрагентів і співробітників, дані зникли з картки після обміну, поставить теги из нашей системы, показати залишок відпустки з кадрової програми
**In short:** A program adds and changes directory records, tags and links. An empty value clears some fields and is ignored in others, while a missing one keeps the value.
**Not this:** structure and employees from HR -> `../people/sync-structure-and-employees-by-api.md`; own lists -> `../directories/own-lists.md`.

## Where
- API: `ImportDictionaries`, `CreateTag`, `UpdateDocumentTags`, `UpdateEmployee`, `UpdateAgent`, `UpdatePosition`, `AddDocumentFiles` and links; an employee's external data is the field `ExternalMetaData` of `UpdateEmployee`, or of the employees to change in `ImportDictionaries`.

## Who can
The key's position needs the rights for each directory; creating a tag also follows the company setting for who may create tags.

## Before you start
A regular exchange or a specification for a programmer: which system owns each field, who sees a failure - `../../references/change-setup.md`, "Data and other systems".

Give each record your own external key: without one, the import skips adding counterparties, contact persons, employees, own organisations, departments and positions, while assignments, contact details and own lists with their values are created. Before writing, list the fields that will be cleared and the number of records.

## Already filled in
none

## Steps
1. Send only the fields that change.
2. Send null or omit a field your source does not have.
3. Send an empty string only to clear a field on purpose.

## What it does not do
- `ListAgents` does not return individuals: an exchange built only on it misses them.
- `UpdateDocumentTags` replaces the whole set of tags; an empty list removes all.
- "Дані з зовнішньої системи" is read-only and shown only in the employee's own profile; each send replaces the whole block. There is one block per employee: to show several kinds of data (a leave balance and a payroll number), put them all into one HTML text and send it whole each time. An empty value keeps the old text, so to clear it send a short text such as "no data". Paragraphs, lists and tables in HTML are shown formatted. `GetEmployee` and `ListEmployees` return the current text.

## What happens by itself and to others
- **Cannot be undone:** `ImportDictionaries` also takes lists of records to delete, which removes them for good. A key "Для ШІ" is refused the whole import until the owner allows irreversible actions.
- **Another way:** such a key can still add and change counterparties, employees and other records one at a time, without that permission; deleting, merging, assignments and changes of a position stay refused (`own-ai-assistant.md`).
- An empty string clears fields such as first and last name, full name, international name and description; names of employees, positions and contact persons are kept, a counterparty's name is overwritten.
- Another counterparty's id or key in a contact person's record moves that person there. To change the main contact, send `IsMain` true for the new one: false changes nothing.
- Country codes come back as ISO two-letter codes (GB, UA). Old ones such as UK are accepted but converted: compare by the new ones, or every exchange sees a difference.
- If two active counterparties in one country get the same code, the whole import is refused and nothing is written.
- If data vanished: open the record's history; several fields in one entry point to an import or integration. History shows changes made with a key; treat older entries named after an employee with care.

## Limits
Company limits apply (`limits.md`). A tag name is unique.

## Undo
Previous values are in the change history; write them back. The external data of an employee is the exception: its former text is not kept, so read and save it before sending a new one.

## Related
- `create-objects.md`
- `../directories/tidy-tags.md`
