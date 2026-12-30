# Tables and functions for automation

**Asks like:** таблиця лімітів підписання, как выбрать подписанта по сумме, функція в правилі, довідкова таблиця відповідальних, поміняли в таблиці керівника, а в старих документах попередній
**In short:** "Таблиці" hold company lookup data; "Функції" read it. A rule cannot read a table directly, only through a function.
**Not this:** a drop-down list for a field -> `own-lists.md`; a table inside a document -> `../documents/table-part.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Таблиці" and "Функції".
- API: `CreateCustomTable`, `CreateCustomTableRow`, `UpdateCustomTableRowActive`.

## Who can
The owner, an administrator and the "Управління довідниками" role; a custom role needs the right "Правила автоматизації" to see both sections and to change functions, and also the right "Функції" - which, despite its name, governs the tables - to change tables and rows.

## Before you start
Create the columns (attributes) the table needs.

## Already filled in
A new table and a new row are switched off.

## Steps
1. Create the table with its columns, add rows, switch the table and rows on.
2. Create a function: conditions joined by AND / OR, with or without a table. It returns "Так / Ні" or the value of a column of the matching rows.
3. Use the function in a rule condition, in "who signs" and other recipients, in the value filter or the fill formula of a field, or in choosing a journal. If it can find several people there, the rule's tick "Лише один результат" keeps one.

## What it does not do
- **Does not work when:** the document was processed before the table changed: it keeps the old result until rules run on it again (it changes, or you recalculate -> `../automation/recalculate-rules.md`).
- A row that is switched off is not used; the switch of the table itself does not change what functions return.
- Switching off the table or the function does not stop rules that already use it: switch off the rows or change the rule.
- A table that is in use is not deleted, nor a function named in rules or other settings.
- Rows are not loaded by the Excel import of directories.

## What happens by itself and to others
- Changing a row changes the result of later rule runs for everyone in the company.
- When several rows match, the function returns all their values: "Дорівнює (=)" is true if any of them matches, "Не дорівнює" only if none does.
- A column is an attribute and can serve several tables. "Використовується для всіх записів" on it adds it to every table, mandatory unless "Обов'язковий" is taken off.

**Cannot be undone:** a row is deleted at once, with no confirmation and no check whether it is used.

## Limits
The number of rows is not limited.

## Undo
Switch a row off and on. A deleted row is added anew.

## Related
- `../automation/create-rule.md`
- `changes-reach-users.md`
