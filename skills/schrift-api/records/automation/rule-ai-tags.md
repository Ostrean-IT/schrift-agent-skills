# Tags put by AI automatically

**Asks like:** хочу щоб теги ставились самі, чому ШІ не ставить теги, откуда на задаче взялись теги, вимкнути автотеги
**In short:** This is a company setting, not a rule action: AI picks tags for new objects from the company's AI category tags. It reads the subject and description, not the files.
**Not this:** tags by your own condition -> `rule-changes-document.md` ("Змінити теги"); tags by hand -> `../documents/tags.md`.

## Where
- Company settings: "Пропозиції тегів від ШІ та створення нових тегів" with the checkbox "Додавати теги автоматично до нових об’єктів та вручну до вже існуючих".
- Directory "Теги": mark the tags AI may use with "AI-категорія" and describe them in "Опис для AI".
- API: `UpdateDocumentTags` changes the tags of one document; for the setting look for the operation in the OpenAPI file.

## Who can
The setting: the right "Загальні налаштування" at change level, by default only the owner, not administrators. The directory: the right "Теги" (by default the owner, an administrator, the role "Управління довідниками").

## Before you start
- The column "AI-категорія" and the field "Опис для AI" appear in the directory only after the setting is on. Until some tag is marked, nothing is added.
- AI tags are not offered on the free plan or in a company with encryption.

## Already filled in
The automatic tagging setting is off.

## Steps
1. Switch the setting on.
2. In the directory "Теги" mark category tags and write when each applies.
3. Create an object with a meaningful subject and check the tags.

## What it does not do
- It does not invent new tags and does not remove existing ones.
- It skips mail marked as spam.
- For an existing object press the AI icon in the field "Теги" of its card; the icon needs the setting on, a filled subject and at least one active tag with "AI-категорія".
- Switching it on does not tag old objects in bulk. In the background the selection is queued for every new document, email or other card, however it was created, for tasks sent for execution and for new folders.
- Turning it off does not remove tags already added.

## What happens by itself and to others
- **Sends data outside Schrift:** tags send data to Azure OpenAI under their own setting; switching off the company-data setting of the AI assistant does not stop it.
- Tags appear without a person adding them and everyone who sees the object sees them; rules and filters that rely on tags then react to them. A tag itself opens the object to nobody, but a rule that reacts to it can.

## Limits
A tag deactivated or no longer in the AI category may still be suggested for up to about an hour, but is not added.

## Undo
Remove a tag from the card; untick the setting to stop further automatic tagging.

## Related
- `../documents/tags.md`
- `../directories/tidy-tags.md`
- `rule-conditions.md`
