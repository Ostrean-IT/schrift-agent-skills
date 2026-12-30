# Fill-in fields inside a template's DOCX file

**Asks like:** щоб у договорі самі підставлялись реквізити контрагента, поля для заповнення у шаблоні Word, как в шаблон вставить номер и дату документа, змінив тему а у файлі стара, порожнє поле показує свою назву в документі, як сховати назву незаповненого поля, email власника документа у файлі, дати змінювати тільки окремі місця у файлі
**In short:** A DOCX file of a template can hold fields: some take their value from the document, others are filled in by people in a side panel. Values change inside the file only when somebody saves it.
**Not this:** fields of the document card -> `template-registration-and-fields.md`, `../directories/own-fields.md`; editing a file's text -> `../files/edit-file-in-browser.md`.

## Where
- Setting up: template card, a DOCX file, "Редагувати". On the right the panel "Поля" with the button "Поле", on the left the list "ДОДАНІ ПОЛЯ".
- Filling in: open the DOCX file of a document made from the template; the panel with the fields and the button "Зберегти поля".
- API: look for the operation in the OpenAPI file.

## Who can
- Setting up: the owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".
- Filling in: whoever may change the file or add its version; also a signer, who without that right can change the fields only.

## Before you start
- The file is DOCX: other formats have no such fields.
- For counterparty fields switch on "Використовувати функцію "Сторони документа"" in the company settings; without it they are not offered.

## Already filled in
Ready fields: "Номер документа", "Назва документа", "Дата створення документа", "Опис документа", "Власник документа: email авторизації" (the sign-in e-mail of whoever holds the owner's position); with parties on also "Сторони – Контрагент", "Сторони - Організація" and the counterparty's own data, each starting with the word "Контрагент": code, full name, address, "Телефон", "Email", "Основна контактна особа" with position, phone and e-mail, and active counterparty attributes.

## Steps
1. Drag a field from the right panel to its place in the text. In a table drop it into the cell.
2. For your own field press "Поле", give a name and choose what is typed: text, number, date, checkbox, a choice of options, a value from a directory, or "Формула даних".
3. "Використовується для всіх полів" offers the new field in the files of all templates.
4. Remove a field in the left list, not by deleting it in the text.
5. By default a field without a value shows its own name in the document. To leave the place blank, press the pencil on the field in "ДОДАНІ ПОЛЯ" and tick "Не показувати назву, якщо значення немає". Checkboxes and choices of options have no such setting.
6. Save the file and try it on one document.

## What it does not do
- In the template itself the names of fields are always visible, whatever step 5 says: check the result in a document.
- Fields do not lock the rest of the text: whoever may change the file can change all of it. Only a person who signs without the right to change the file is held to the fields.
- The panel of a document shows only what people fill in. Number, subject, date, description, counterparty data and card fields that already have a value are taken from the document and changed there.
- With several counterparties the ready counterparty data come from the first one; only "Сторони – Контрагент" and "Сторони - Організація" let you choose.
- **Does not work when:** the counterparty's card has no such value (the place shows the name of the field, or a blank as in step 5), or the document is an inter-company one (fields that take a value from a directory are not offered).

## What happens by itself and to others
- If the document's data change after the file was saved, the file keeps the old value. Such a field appears greyed in the panel; press "Зберегти поля" to bring it up to date.
- The signing window does not let a signer sign until the fields they may change are filled in; an unticked checkbox does not hold it back.
- What people type into their own fields stays in the file: it is not written to the document's card, so filters and rules do not see it.
- Closing without saving asks "Закрити без збереження?".
- A changed template file reaches only documents created later. Changing or deleting a field offered to all templates does not touch files where it already stands: there it stays as it was and is still filled; nothing warns that it is in use.

## Limits
Saving fields changes the file: after signatures -> `../signing/signatures-after-change.md`.

## Undo
Fill the field again and save, or return an earlier version -> `../files/file-versions.md`.

## Related
- `create-template.md`
- `../files/files-to-sign.md`
