# Load or sync counterparties

**Asks like:** завантажити контрагентів з Excel, залити базу клієнтів, как синхронизировать с 1С, повторна завантажка не оновила дані, чому з'явилися дублі
**In short:** The Excel loader of the web app adds new cards and never updates existing ones. Changes and deletions go through the API.
**Not this:** the Excel template itself, its sheets and errors -> `../directories/import-from-file.md`; one new card -> `add-counterparty.md`.

## Where
- "Контрагенти" -> "Завантажити з файлу".
- API: `ImportDictionaries` (a batch that can add, change and delete), or `CreateAgent`, `UpdateAgent`, `DeleteAgent` one by one.

## Who can
In the web app: change level both on "Контрагенти" and on "Організаційна структура та Співробітники"; with only one of them the button is hidden.

## Before you start
A whole list, or a load that broke off: the order of the work is in `../../references/change-setup.md`, "Data and other systems".

Cards typed by hand have no external key: loading the same companies again refuses the file on their codes, or adds second cards where there is no code. A company whose card is in the archive is not matched by its code: it gets a second card, and the archived one then cannot be activated.

## Already filled in
none

## Steps
1. Excel: see `../directories/import-from-file.md`; try two or three rows first.
2. In the API batch every new counterparty and contact person must carry its own external key: a row without one is skipped, not added. For regular sync give every counterparty, contact person and contact your own stable key and send changes through the change lists of the batch or `UpdateAgent`.
3. Read the result of each item: an existing key is skipped, not updated.

## What it does not do
- It invites nobody and gives no access.

## What happens by itself and to others
**Cannot be undone:** there is no undo of a load. Extra records are archived or deleted one by one.

## Limits
- All or nothing: one wrong row, such as a code another active record has or a bad e-mail, refuses the whole file.
- Validation fields need the right "Валідація контрагентів".

## Undo
none

## Related
- `duplicate-code.md`
- `check-counterparty.md`
