# Show the real stage of a document (own statuses)

**Asks like:** позначити "Оплачений", статус "На доопрацюванні", свой статус документа, почему статус пропал после регистрации
**In short:** Your own statuses are badges on top of the system state. On a document the badge is cleared when the system state changes, registration included.
**Not this:** system states of signing -> `../signing/row-states-and-errors.md`.

## Where
- Setting up: "Адміністрування" -> group "Автоматизація" -> "Кастомні статуси": object type, system state, name, order, active.
- On a document: the card shows the status next to the number; it has no control to choose it by hand. It is set by an automation rule or through the API.
- API: `UpdateDocumentCustomStateType`; the list of statuses and writes are in the OpenAPI file. A status that is not defined for the document's current system state (or 0) clears the status without a refusal.

## Who can
- Setting up the statuses and own fields: the owner, an administrator, the role "Управління довідниками" or the right "Атрибути та користувацькі довідники". The rule that sets a status needs another right, "Правила автоматизації".
- Changing on a document (API): on behalf of the owner or whoever may assign tasks to the owner.

## Before you start
Create the status for the system state the document is in: only such a status can be set on it.

## Already filled in
A new document has no own status. A task entering a system state gets the first active status by order by itself, so create a neutral one first (for example "В роботі"). This does not happen to documents.

## Steps
1. Create the status in the directory.
2. Set it on the document by a rule or through the API.

## What it does not do
Does not move the document through signing or registration.

## What happens by itself and to others
- The list shows it and can be filtered by it.
- A rule can set it (`../automation/rule-changes-document.md`).

## Limits
A status used somewhere cannot be deleted; switch it off instead, documents that have it keep it.

## Undo
Set another status or clear it the same way: by a rule or through the API.

## Related
- `find-documents.md`
- system statuses -> `document-statuses.md`
