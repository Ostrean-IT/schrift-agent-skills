# Own lists (custom directories)

**Asks like:** створити свій довідник, как сделать выпадающий список значений, список бюджетів для поля, залежні списки, прибрати значення зі списку, "Значення довідника з такою назвою вже існує"
**In short:** An own list holds values for a drop-down field. It appears nowhere until an attribute of type "Користувацький довідник" uses it.
**Not this:** the field itself -> `own-fields.md`; a table with several columns for rules -> `custom-tables-and-functions.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Користувацькі довідники".
- API: `CreateCustomDictionary`, `CreateCustomDictionaryValue`; bulk: `ImportDictionaries`.

## Who can
The owner, an administrator, the "Управління довідниками" role, or a custom role with "Атрибути та користувацькі довідники".

## Before you start
none

## Already filled in
"Значення за замовчуванням" of a value is applied only when the attribute is mandatory.

## Steps
1. Create the list and add its values.
2. Create an attribute of type "Користувацький довідник" that uses the list.
3. Cascading lists and data stored with a value (a region's manager, a project's budget) -> `value-attributes.md`.

## What it does not do
- A value in use, or named in rules or other settings, is not deleted: untick "Активний" instead.
- A list is not deleted while an attribute uses it or a value of it is named in settings. Its card shows the attributes under "Застосовується для атрибутів:".

## What happens by itself and to others
- A new or renamed value reaches colleagues' open pages -> `changes-reach-users.md`.
- A value switched off is no longer offered; records that have it keep it.
- Renaming a value changes what every record that already holds it shows, registered documents too.

## Limits
"Значення довідника з такою назвою вже існує" (through the API the text speaks of a code, "Значення довідника з кодом …", though it is the name that repeats): names in one list are unique, letter case does not matter, and switched-off values count. Tick "Активний" on the old value instead of adding it again.

The number of values is not limited.

## Undo
Tick "Активний" again. A deleted value is added anew.

## Related
- `own-fields.md`
- `value-attributes.md`
- `import-from-file.md`
