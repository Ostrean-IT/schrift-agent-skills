# Move a working company from tags to fields with lists

**Asks like:** перейти з тегів на довідники, теги заплутались, хочемо атрибути замість тегів, перенести теги в поля, как заменить теги справочником
**In short:** inventory first, map each tag to a field and value, build lists, templates and rules, move values, check, handle the rest by hand, switch rules from tags, delete tags last.
**Not this:** tidying the tag list itself -> `../directories/tidy-tags.md`.

## When it fits
Documents are classified by tags, people pick them inconsistently, and the company wants fields with fixed values that rules can read.

## What is there already
- Tags on documents and the rules and functions that name them: such a tag is neither deleted nor merged -> `../directories/tidy-tags.md`.
- Own lists and fields -> `../directories/own-lists.md`, `../directories/own-fields.md`.

## Ways companies took
Seen in one company: tags kept working while lists were built; values were moved in bulk, and about one value in ten was left for a person to sort.

## Ask first
- The map "tag -> field -> value" as a table the client confirms.
- Which tags mean nothing anymore and are dropped instead of moved.
- Which rules read tags today: each one is switched to the field later.

## Order
1. Inventory: tags, how often each is used, rules and functions that name them.
2. Map tags to fields and values; client confirms.
3. Create lists, fields, templates and rules on fields, switched off or on a test template.
4. Move values to the fields of existing documents.
5. Compare counts per tag and per value; list what did not move.
6. Sort the rest by hand with the people who know the documents.
7. Switch rules from tags to fields.
8. Delete or merge tags last.

## Went wrong
- When codes of values are changed during the move, they are redone.

## How to see it works
No rule names a tag any more; new documents get fields filled; the hand-sorted list is empty.

## Records
- `../directories/tidy-tags.md`
- `../directories/own-lists.md`
- `../automation/rule-conditions.md`
- `../automation/recalculate-rules.md`
