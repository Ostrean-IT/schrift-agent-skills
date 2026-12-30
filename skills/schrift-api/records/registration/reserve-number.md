# Reserve a registration number

**Asks like:** мені потрібен номер до підписання, зарезервировать номер договора, вписати номер у текст документа, чому номер забрав інший документ
**In short:** A reserve keeps a number of a journal on the document until it is registered. The number only shown in the registration window is not held.
**Not this:** give the final number and date -> `register-document.md`.

## Where
- Document menu "Зарезервувати номер"; also from the line "Зарезервований номер" in the block when the mode is "Автоматично" and a number is already reserved.
- API: `ReserveDocumentNumber`.

## Who can
The position that holds the registration task; without a task, the owner. While the task is with another position, the owner cannot reserve. The position needs the registration right in the journal -> `journals.md`.

## Before you start
The document is not registered, not rejected and not in group signing.

## Already filled in
The next number of the chosen journal.

## Steps
1. Open "Зарезервувати номер".
2. Choose the journal, the number and "Запланована дата" (up to nine days ahead; any date when the company setting for any date and number is on).
3. Confirm, then copy the number into the text.

## What it does not do
- Does not register the document and does not start the mailing.
- Does not change a number typed into the file as plain text. A content field "Номер документа" takes the reserved number, before registration too: open the file and press "Зберегти поля" -> `../automation/template-content-fields.md`.

## What happens by itself and to others
- Registration, by hand or automatic, uses the reserved number.
- A reserve also re-runs the automation rules of the document.
- **Cannot be undone:** the reservation entry in the history cannot be deleted; deleting the document frees the number for the next one.

## Limits
A journal that forbids manual numbers accepts only the offered next number or one the document already holds. An archived journal gives no number.

## Undo
Reserve another number; the old one becomes free.

## Related
- `number-format.md`
- `register-document.md`
