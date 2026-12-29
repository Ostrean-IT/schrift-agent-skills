# Change the type of a document

**Asks like:** змінити тип документа, выбрал не тот вид документа, чому тип неактивний, документ без типу не реєструється
**In short:** The type decides which fields, amount and dates the document has and which rules see it. It can be changed only while the document is a draft.
**Not this:** another template -> `change-document-template.md`; setting up types -> `../directories/document-types.md`.

## Where
- The type next to the number in the document header.
- API: `UpdateDocumentType`.

## Who can
The owner or whoever may assign tasks to the owner, until registration or rejection.

## Before you start
none

## Already filled in
The type from the template.

## Steps
1. Choose the type in the header.

It is plain text, not a list, when the document is registered or rejected, you lack the right, or its template allows one type only. In the last case even the owner cannot change it: choose another template (`change-document-template.md`). A template with several types lets you choose among them only.

## What it does not do
Does not change the template or the files.

## What happens by itself and to others
Fields that the new type shows are filled from the template, and rules that depend on the type run again, so signing rows may change.

## Limits
Only an active type can be chosen.

## Undo
Choose the old type back while the document is a draft. Values of fields that depend on a value written by the change are cleared and do not come back by themselves (the history shows the old ones); check the fields and rows the rules changed.

## Related
- `change-card.md`
- `../automation/rule-changes-document.md`
