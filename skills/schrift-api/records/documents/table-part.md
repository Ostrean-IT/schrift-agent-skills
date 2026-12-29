# Table part of a document (goods, works, services)

**Asks like:** додати таблицю товарів у документ, нет спецификации в документе, рядки не редагуються після реєстрації, чи рахується сума з таблиці, "Рядки специфікації не збережено"
**In short:** Tables come from the document's template; to get one on an existing draft, change its template (`change-document-template.md`).
**Not this:** items directory -> `../directories/nomenclature.md`.

## Where
- The block "Специфікації" on the card; "Додати рядок", "Зберегти", "Скасувати".
- Table types: "Адміністрування" -> group "Автоматизація" -> "Типи специфікацій".
- "Завантажити .xlsx" saves the tables to Excel, a sheet for each, saved rows only.
- API: `ListDocumentSpecifications`, `UpdateDocumentSpecificationRows`, `ListSpecificationTypes`.

## Who can
Those with the right to change the content; a closed (internal) table and closed columns are edited by those who manage the document even when the content is locked, and break no signature.
An outside contact with a link sees only open tables and columns; a partner company receives only them, too. Both may change values in columns marked "Бачить і редагує" when editing is allowed to outside contacts, but not add, delete or move rows; a counterparty as a whole cannot edit.

## Before you start
No "Специфікації" block means the document was made without a template or its template had no table type then; the card does not explain this. The exception is a table received from a partner company.

## Already filled in
The template gives the document its empty tables. A copy of a document carries the rows.

## Steps
1. "Додати рядок" and fill it, or paste rows from Excel. The paste starts in the selected cell and overwrites the rows below it; only missing rows are added. To keep the present rows, press "Додати рядок" and paste into the first cell of the empty row. Calculated columns and those you cannot edit are skipped, directory values are matched by code or name. Cells that did not match are marked, and "Зберегти" answers "Виправте позначені комірки.".
2. Press "Зберегти". In a draft the changes are saved only this way; leaving the page warns you.

In a registered document open editing first (`edit-signed-or-registered.md`); an internal table ("Внутрішня (не передається зовнішнім учасникам)") and closed columns stay editable without it. In a draft a signature that locks the content may close the rows.

## What it does not do
- Later changes of the table type do not reach tables of existing documents.
- Signing does not open while a draft has unsaved rows.

## What happens by itself and to others
- With quantity and price in the table the sum and the sum with tax are calculated ("Обчислюється автоматично") and rounded to hundredths; an empty tax rate means without tax.
- Column totals can fill the document amount; then the amount is calculated and cannot be typed: change the rows.
- The first row of an open table turns on signing of the card, so (unless someone turns that off) changing its open values in a signed document breaks signatures: the window asks to confirm before saving.
- When a directory value used in a row was renamed, the row keeps the old name until it is refreshed: by itself in an unsigned draft, otherwise by "Оновити назви".

## Limits
A hand-typed value that does not match the calculated one is refused. A mandatory table or column left empty keeps the document from being registered.

"Не вдалося зберегти: сума в специфікації завелика.": a calculated sum or total is too big; look for extra digits in quantity and price. "Не вдалося зберегти: вибрана позиція неактивна в рядках: …" concerns only a position chosen now: choose another or have it restored in its directory. Rows that already held it are saved as before.

"Рядки специфікації не збережено: таблицю могла змінити інша людина або значення не підходить для колонки. …" usually means that someone else added or deleted rows of the table meanwhile. Nothing of yours was saved, but the table reloads by itself and your other edits stay: check them and press "Зберегти" again. With "Рядки змінив інший користувач: правки видалених рядків скасовано, …" your edits of rows that no longer exist are gone: enter them again if needed. If it repeats, copy your values elsewhere, reload the page and enter them anew.

## Undo
Change the rows back; see the history.

## Related
- `amounts-and-validity-dates.md`
- `../automation/create-template.md`
