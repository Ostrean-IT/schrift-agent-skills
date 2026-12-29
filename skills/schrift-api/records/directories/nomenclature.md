# Nomenclature of goods and services

**Asks like:** довідник товарів, как загрузить номенклатуру, додати послугу з ціною, оновити ціни з файлу, прибрати стару позицію, "Позиція або група з таким кодом уже існує."
**In short:** A directory of groups and items with code, unit, tax rate and base price, used in the rows of document tables.
**Not this:** the table in a document -> `../documents/table-part.md`; import of counterparties and staff -> `import-from-file.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Номенклатура".
- API: `CreateNomenclatureGroup`, `CreateNomenclatureItem`, `UpdateNomenclatureItem`, `ImportNomenclature`.

## Who can
Those who may change own fields and lists: the owner, an administrator, "Управління довідниками" or a custom role with the right "Атрибути та користувацькі довідники".

## Before you start
none

## Already filled in
A new item is a good and is active.

## Steps
1. Create groups, then items: code and name are mandatory.
2. Many items: "Завантажити шаблон файлу", fill it, "Імпортувати".

## What it does not do
- An item referenced by a field is not deleted, nor is a group with items or subgroups; archive it.
- The server has no search by name: the screen searches what it has loaded.

## What happens by itself and to others
- Import matches by code: a new code creates a record, an existing one is updated. A second load therefore overwrites with the filled cells.
- An empty cell keeps the stored value, so a field cannot be cleared by import.
- Rows of documents already filled keep their price. Archived items stay shown in them.

## Limits
"Позиція або група з таким кодом уже існує.": a code is unique among items and, separately, among groups, archived ones included. If you do not see the record, turn on "Архів", find it and press "Відновити", or take another code.

Import: a bad cell, an unknown column, an empty code or a new record without a name stops the whole file. A row that conflicts (a code twice in the file, an unknown parent or group code) is skipped while the other rows load: read "Результат імпорту".

## Undo
Archive and restore. An import has no undo: load a corrected file or edit the items.

## Related
- `changes-reach-users.md`
- `../documents/table-part.md`
