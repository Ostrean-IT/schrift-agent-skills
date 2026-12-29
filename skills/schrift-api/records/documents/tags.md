# Put tags on documents, tasks and files and keep them tidy

**Asks like:** як поставити тег, згрупувати документи по проєкту, не можу створити тег, убрать дубли тегов, объединить теги
**In short:** Tags group objects without folders and give no access; deleting a tag also removes it from document templates.
**Not this:** a separate object with its own participants -> `folders.md`; a private bookmark -> `favourites-and-watching.md`; cleaning the whole directory -> `../directories/tidy-tags.md`.

## Where
- Field "Теги" on the card: choose or type and press Enter.
- Directory: "Адміністрування" -> "Довідники" -> "Теги" (rename, "Об'єднати або розділити", delete, deactivate to "Архів", "AI-категорія" with "Опис для AI" while AI tagging is on, XLSX export).
- API: `UpdateDocumentTags`, `UpdateTaskTags`, `UpdateFileTags`, `ListDocumentTags`, `CreateTag`, `UpdateTag`, `UpdateTagActive`, `MergeTag`, `DeleteTag`.

## Who can
A position with access to the object that may act on documents ("Об'єкти - Дії") may tag it. When the setting "Створювати нові теги можуть лише користувачі з доступом до довідника тегів" is on (off by default), others choose only existing tags. The directory needs the right "Теги" (by default the roles "Власник", "Адміністратор" and "Управління довідниками"), and so does `CreateTag` by a key, whatever this setting says.

## Before you start
A tag name must be unique, inactive ones included.

## Already filled in
A template puts its tags on new documents.

## Steps
1. Type the tag name in "Теги" and press Enter.
2. Find by tags: group "Теги" in the filters, "І" for all of them, "АБО" for any, "≠" to exclude.
3. For existing documents by a condition, use a rule that changes tags, then "Перерахувати правила".
4. To fix duplicates, use "Об'єднати або розділити" in the directory.

## What it does not do
A tag by itself opens the object to nobody.
**Another way:** an automation rule with a condition on the tag can open access to objects that get it; those tagged before the rule need "Перерахувати правила" (`../automation/rule-access.md`).

## What happens by itself and to others
- Everyone who sees the object sees its tags.
- An inactive tag stays on objects but is not offered.
- **Cannot be undone:** merging moves the tag to the target tags in documents, tasks and files and deletes the source; deleting removes it from all objects. Templates get the target tags at a merge; after a deletion new documents come without the tag.
- With AI tagging on, tags from "AI-категорія" are chosen from title and description, not from file contents.

## Limits
- A tag used as an attribute value, or named in settings, cannot be deleted or merged away.
- AI tags are not offered on the free plan or in a company with encryption.

## Undo
Remove a tag from the card. Merge and deletion cannot be undone.

## Related
- instead: `folders.md`
- after: `../directories/tidy-tags.md`
