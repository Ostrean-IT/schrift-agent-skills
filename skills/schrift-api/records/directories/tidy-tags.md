# Put the tag list in order

**Asks like:** прибрати дублі тегів, как объединить два тега, перейменувати тег, видалити зайвий тег, вивантажити список тегів
**In short:** In the tag directory you rename, archive, delete, merge or split tags and export them to XLSX.
**Not this:** putting tags on a document -> `../documents/tags.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Теги".
- API: `ListTags`, `UpdateTag`, `UpdateTagActive`, `MergeTag`, `DeleteTag`.

## Who can
The owner, an administrator, the "Управління довідниками" role, or a custom role with the right "Теги".

## Before you start
none. The table shows how many objects have each tag and which automation rules name it.

## Already filled in
none

## Steps
1. Rename, or switch a tag off to move it to "Архів".
2. "Об'єднати або розділити": choose one or several target tags.
3. Many at once: "Вибрати", tick the tags, then switch off, delete or "Об'єднати або розділити"; one of the ticked tags may be the target. Deletion skips tags used as a value of an attribute and processes the rest; "Об'єднати або розділити" is blocked until such tags are unticked.
4. A tag marked "AI-категорія" has the field "Опис для AI", a hint for AI tag suggestions; it is shown only when AI tagging is on.

## What it does not do
- A tag used as the value of an attribute, or named in rules, functions, attribute conditions, conditions or recipients of templates, recipient groups or specification types, is neither deleted nor merged away.

## What happens by itself and to others
**Cannot be undone:** merging moves the tag to the target tags in all documents, tasks, files and templates of the company and deletes the source tag.

**Cannot be undone:** deleting a tag removes it from all documents, tasks, files and templates of the company.

## Limits
none

## Undo
Archiving is reversible. A merge or a deletion has no undo: the objects that had the old tag are not remembered.

## Related
- `../documents/tags.md`
- `changes-reach-users.md`
