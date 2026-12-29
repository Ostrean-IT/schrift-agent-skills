# A field that links to another document

**Asks like:** поле з посиланням на договір, как в акте выбрать договор контрагента, щоб договір підставлявся сам, чому в полі "Немає відповідних документів", атрибут типу Документ
**In short:** A field of the type "Документ" holds one document, chosen from a filtered list, for example the contract an act belongs to.
**Not this:** linking documents by hand -> `../documents/links-between-documents.md`; other fields -> `own-fields.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Атрибути": system directory "Документ".
- In a document: the field on the card, search by number and subject.
- API: `CreateProperty`.

## Who can
Set up: those who may change own fields -> `own-fields.md`. Choose: whoever may edit the field.

## Before you start
The field exists only for documents, document types and templates, and holds one document.

## Already filled in
none

## Steps
1. Create the field and limit the choice: document types, "Той самий контрагент", "Атрибут документа для вибору" compared with "Задане значення" or "Атрибут цього документа".
2. Create the document, then choose in its card: the field is not shown in the creation form.

## What it does not do
- **Does not work when:** the field the filter compares with is empty: nothing is offered.
- The list offers only documents you have access to.
- Choosing a document opens no access to it: without access a colleague sees only its number.
- Rules can check only "Пусте" and "Не пусте"; the action "Змінити документ" does not set it, and document lists are not filtered by its value.
- It cannot be a table column, a field of a counterparty or data of a list value.
- The filter has no "or" between its lines: "Типи документа", every "Атрибут документа для вибору" line and "Той самий контрагент" must all hold; several values inside one line mean any of them.

## What happens by itself and to others
- If you may edit the field and exactly one document in the whole company fits, one you have access to, the card writes it in by itself. When others you cannot see also fit, or you have no access to the only one, nothing is written in.
- When the counterparty or a compared field changes and the document no longer fits, the field is cleared.
- A mandatory field with no fitting document still blocks registration.

## Limits
"Той самий контрагент" does not compare your own organization.

## Undo
Clear the field or choose another document.

## Related
- `required-and-restricted-fields.md`
- `../documents/links-between-documents.md`
