# Set up a table for documents (specification type)

**Asks like:** створити тип специфікації, как настроить таблицу товаров для договоров, додати колонку в специфікацію, щоб ціна підставлялась з номенклатури, сума документа з таблиці, приховати колонку від контрагента, "Не вдалося зберегти тип: перевірте джерело значення або приймач підсумку цих колонок"
**In short:** A specification type describes the columns of a table. The table appears in documents only through a template that includes the type.
**Not this:** filling in rows of a document -> `../documents/table-part.md`; lookup data for rules -> `custom-tables-and-functions.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Типи специфікацій"; then the template card, block "Типи специфікацій".
- API: `ListSpecificationTypes`; to create or change one look for the operation in the OpenAPI file.

## Who can
The owner, an administrator, the "Управління довідниками" role, or a custom role with the right "Шаблони та типи документів".

## Before you start
Every type needs one attribute column marked "Позиція": what a row is about (a nomenclature item, an own list, a counterparty, an employee, text). An attribute for a column is a separate kind, used for specification types.

## Already filled in
A new type has the columns "№", "Назва", "Одиниця", "Кількість", "Ціна", "Сума". System columns are closed to outsiders ("Не передавати"); an attribute column follows the setting of its attribute.

## Steps
1. Create the type, add system columns and attributes, mark exactly one attribute as "Позиція".
2. Per column set "Обов'язковий", "Підсумок" (a sum or the number of filled cells), "Знаків після коми" (0 to 6) and a default value.
3. "Перенесення значень": which columns the chosen position fills. For nomenclature "Заповнити з номенклатури" adds name, code, unit, price and tax rate.
4. "Перенесення підсумків": put a total into a numeric field or into "Сума документа".
5. In the template add the type; tick "Обов'язковий" if the table must have rows.

## What it does not do
- Values from the position come only when it is chosen or changed in a row: a later price change in the directory does not reach filled rows.
- The amount or field that receives a total is not typed by hand while the table has rows.
- A total or column open to outsiders cannot be calculated from a closed column.
- **Does not work when:** the type is switched off: it cannot be added to a template. Templates and documents that already have it keep it.
- Changing columns does not change tables of existing documents.

## What happens by itself and to others
- **Opens access:** a column with "Лише бачить" or "Бачить і редагує" is seen by partner companies and guests of the document. The choice is locked for a system column once a document uses the type, for an attribute once it has a value.
- "Внутрішня (не передається зовнішнім учасникам)" hides the whole table from outsiders.
- A mandatory column that is empty in any row, or a mandatory table without rows, blocks registration.
- Changing the template of a document hides tables the new template does not have; the rows are kept and return with the old template.

## Limits
A type is deleted only when no template includes it and no document has its table.

"Не вдалося зберегти тип: перевірте джерело значення або приймач підсумку цих колонок: …" names the columns but not the reason. Check in them:
- "Перенесення значень": the source belongs to the kind of record chosen as "Позиція" and gives one value; the receiving column is not "№", a calculated one or the position itself, is filled from one source only, and is not a whole number when the source is money.
- "Перенесення підсумків": the column is numeric, the receiving field holds one value and fits the total (a sum with hundredths does not fit a whole number), and each field receives one total only. "Сума документа" takes only the sum of a money column.

"Налаштування типу специфікації некоректні" (mostly through the API) names nothing. Check: exactly one position column, and it is an attribute; no column twice; a title for each; attributes made for specification types; no total for an attribute with several values; default tax rate from 0 to 100.

## Undo
A removed column keeps its values and shows them again when it is returned.

## Related
- `nomenclature.md`
- `own-fields.md`
- `../documents/table-part.md`
