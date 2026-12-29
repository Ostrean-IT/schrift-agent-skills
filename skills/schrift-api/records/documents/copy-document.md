# Copy a document

**Asks like:** зробити копію документа, створити такий самий договір, сделать новый акт на основе старого, немає "Створити копію", перенеслись чи ні підписи в копію
**In short:** Makes a new document with the same content; the old one stays as it is. The usual mistake is to go on editing the old one, because it stays on the screen.
**Not this:** a new version of a file -> `../files/file-versions.md`; a related but different object -> `create-linked-object.md`.

## Where
- Open the document -> its actions menu -> "Створити копію".
- API: look for the operation in the OpenAPI file.

## Who can
Those who can open the document and have a role that allows actions (a read-only role does not). The item is hidden when the source's template is not available to your positions, or the source has no template and the company forbids such documents (this applies to administrators too).

## Before you start
none

## Already filled in
The creation form opens filled from the source: subject, description, direction, files, signing and mailing rows, field values and table rows. Not carried: a table received from a partner company, the access of the source's participants, the amount and validity dates, field values you may not set (the template's value is used instead), mailing rows that automation rules added, and due dates of the mailing rows (a signing row keeps its due date while it is in the future). A template that hides signing or mailing puts its own rows there instead. "Автонаправлення" is switched off in the filled form; if rows wait for a signature and it was on, a question "Увімкнути автонаправлення?" offers to turn it on. You may choose another "Шаблон документа" there, for example to make an act from a request: table rows are carried even if the new template has no such table, the field values follow the rule above; check the type and direction before creating.

## Steps
1. Press "Створити копію" and check the filled form.
2. Press "Створити". If the source has signatures that can be carried, a question "Копіювати підписи?" appears: the default answer is "Ні"; closing the window also means no.
3. Answer "Пов'язати з вихідним документом?": yes opens the link form, "Ні" leaves two separate documents. After linking, a step may offer to open the copy to those who see the source.
   - **Opens access:** for the ones you tick; they start unticked.
4. Open the new document from the notification before changing anything.

## What it does not do
- Does not copy the number, the registration, the history or the owner: you own the copy.
- The template is taken from the source, without the window for choosing one; a source without a template gives a copy without it, where the company allows that -> `create-without-template.md`.
- Ready signatures are offered only when the card of the source was not signed (only its files were); with a signed card or an open table they are not offered.

## What happens by itself and to others
If not all signatures could be carried, "Не всі підписи скопійовано" offers to try again.

## Limits
Signatures are offered only when they have something to attach to: the copied files must finish loading.

## Undo
Delete the new document: `delete-document.md`.

## Related
- usually next: `links-between-documents.md`
- repeated copying of one kind -> `../automation/create-template.md`
