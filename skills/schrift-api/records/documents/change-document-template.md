# Change the template of an existing document

**Asks like:** замінити шаблон у документі, выбрал не тот шаблон, зникли файли після зміни шаблону, поменять шаблон договора
**In short:** A draft can get another template. By default the files of the old template go to the document's trash and its unfinished rows are deleted; the rows and the overwritten field values do not come back.
**Not this:** only the type -> `change-document-type.md`; setting up the template itself -> `../automation/create-template.md`.

## Where
- Open the document -> "Деталі" -> "Додатково" -> "Шаблон документа:".
- API: `UpdateDocumentSenderData` or `UpdateDocument` with the template.

## Who can
The owner or whoever may assign tasks to the owner. Only a draft that is not shared with a partner company.

## Before you start
- If anyone has already signed, changing the files to sign voids their signatures: `edit-signed-or-registered.md`.
- Save a copy of any file of the old template that you edited.
- Note the signing and mailing rows of the old template.
- Some templates clear data: "При застосуванні цього шаблону буде очищено відправника, вхідний номер і дату документа."

## Already filled in
In the window "Змінити шаблон документа?" the box "Замінювати значення, заповнені попереднім шаблоном" is ticked and "Замінювати значення, внесені вручну" is not.

## Steps
1. Choose the new template.
2. Decide on the first box: clearing it keeps the old template's files, rows and field values.
3. Confirm.

**Cannot be undone:** the deleted rows and the overwritten field values do not come back.

## What it does not do
- Files that you added by hand stay.
- Table rows of a table type that the new template lacks are hidden, not deleted: they return with a template that has that table.

## What happens by itself and to others
With the first box ticked: old template files that the new one does not have go to the trash, unfinished signing and mailing rows of the old template are deleted (tasks already sent for them are withdrawn; finished rows stay), tags of the old template are removed and values it filled are overwritten.
- Missing files of the new template are added. The confidentiality level can only become stricter.
- The document takes the direction of the new template, except one that came through Вчасно or ПТАХ: it keeps its own.
- **Opens access:** recipients named in the new template get access at once, and its parties are added.
- A change of direction clears the journal when that journal does not take the new direction and the new template sets none; leaving the incoming direction clears the sender, its number and date.

## Limits
none

## Undo
Files can be restored from the trash while they are kept there, as supporting files (`../files/delete-or-restore-file.md`). Choosing the old template again does not restore rows or overwritten values.

## Related
- `change-card.md`
- `../files/file-versions.md`
