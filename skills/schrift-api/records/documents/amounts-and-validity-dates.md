# Track amounts and validity dates

**Asks like:** де вказати суму договору, термін дії договору, сумма и срок действия, чому поле "Сума" неактивне, як знайти договори, що закінчуються
**In short:** "Сума" and "Дата початку" / "Дата закінчення" exist only if the document type has them. "Дата закінчення" is the end of the contract, not a deadline of a task or signature.
**Not this:** a task deadline -> `../tasks/move-deadline.md`.

## Where
- Switch them on in the document type: the checkboxes "Сума" and "Період" (`../directories/document-types.md`).
- Fill them in "Деталі" of the document.
- API: `UpdateDocumentSenderData` (a draft); for a registered one search the OpenAPI file.

## Who can
- Draft: those who manage the document.
- Registered: a position of its work group with "Особливі права в документах", or a super administrator, without opening editing; not a document exchanged with a partner company.

## Before you start
The type needs the switch; without it there is no field to fill (a value already there is only shown).

## Already filled in
none

## Steps
1. Switch the field on in the type.
2. Enter the sum and the dates on the card.
3. In the document list use the columns and the "Сума" and date filters (by range). The total of the amounts found stands under the list ("Усього") when it is not zero.

## What it does not do
- Nothing renews a contract by itself.
- Rules run when a document changes, is recalculated or newly assigned, not because a date arrives: for a reminder set a task with a due date before the end.

## What happens by itself and to others
If a table part fills the amount, "Сума" is calculated and cannot be typed: change the rows (`table-part.md`).

## Limits
A saved filter with a date range on these fields keeps the dates you chose; it does not move with time.

## Undo
Type the previous value.

## Related
- `find-documents.md`
- `../tasks/reminders.md`
