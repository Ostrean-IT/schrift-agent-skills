# Make a document or a task from a letter

**Asks like:** зробити з листа документ, зареєструвати вхідний лист, из письма сделать задачу, зберегти лист як файл, доказать что письмо было
**In short:** From a letter you create a document by a template: the subject, text and main files of the letter go into it, and the document stays linked to the letter. The downloaded *.eml file is rebuilt by the browser, not the original from the mail server.
**Not this:** registering an incoming document -> `../registration/register-document.md`; a task -> `../tasks/give-task.md`.

## Where
- Open the letter (or use its row in the list) -> the "⋯" menu: "Створити документ за email", "Зберегти як файл *.eml"; on the open letter also "Показати деталі листа".
- API: `CreateDocument` with files (see `../api/create-objects.md`).

## Who can
The same rights as creating a document from a template.

## Before you start
Have a suitable document template: it sets the card fields, the journal and the signers.

## Already filled in
The new document gets the letter's title as subject, the letter text as body, and the template files plus the main files of the letter.

## Steps
1. Open the letter and the "⋯" menu.
2. Choose "Створити документ за email" and a template.
3. Check the card and save.
4. For a task, choose in the letter's menu "Створити пов'язаний об'єкт" -> "Задача" (see `../tasks/give-task.md`). The letter is linked to the task as a related object: its text and files are not copied into the task, and performers get access to the letter only if you open it to them in the access step.

## What it does not do
- Does not replace the letter: it stays where it was.
- "Зберегти як файл *.eml" does not give the original bytes of the mail; "Показати деталі листа" is not offered for drafts.

## What happens by itself and to others
The new document is linked to the letter, and whoever opens the document sees the link.

## Limits
The attachments of the letter come into the document without a limit of their own on number or size. Pictures placed inside the text of the letter are not carried over as files.

## Undo
The created document is removed like any document (see `../documents/delete-document.md`); the letter is not affected.

## Related
- `receive-letters.md`
- `../documents/create-document.md`
