# Attach or create a file in a document

**Asks like:** як додати файл у документ, прикрепить договор к документу, створити файл прямо в Schrift, чому мій файл бачу тільки я, додав скан, а документ досі чекає підпису, "Не вдалося обробити файл", "Зміст файлу недоступний"
**In short:** A file is added either as one to be signed or as a supporting one, and the button you use decides which is preselected. A scan of a wet signature is only a supporting file: it signs nothing.
**Not this:** replace the text of a file that is already there -> `file-versions.md`; change what is signed -> `files-to-sign.md`.

## Where
- In the document: tab "Деталі" -> "Додати файли" (or drag a file there); tab "Файли" -> "Файл" or "Додати" / "Створити" (image from the clipboard "З буфера обміну", Word, Markdown, HTML).
- In the upload window a file can also be taken from files already in Schrift or from Google Drive -> `google-drive.md`.
- API: `UploadFile`, then `AddDocumentFiles`.

## Who can
- A supporting file: anyone who has access to the document, guests and partner companies included; an employee also needs the right "Об'єкти - Дії" with change level. The right to edit this very document is not needed.
- A file to be signed: only someone who may edit the document, while its files to sign are open for changes -> `files-to-sign.md`.

## Before you start
Decide which kind the file is. If the document is not open for editing, "Підписується" is off with the hint "Файли будуть додані як такі, що не потребують підписання, тому що документ недоступний для редагування".

## Already filled in
- Added from "Деталі" (or "Додати файли"): "Підписується" is ticked.
- Added from the tab "Файли": it is not ticked.
- For a supporting file the whole working group of the document is already chosen as recipients.

## Steps
1. Press the button for the kind you need and choose or create the file.
2. Check "Підписується" and the recipients. "Додати як..." adds it as a version of an existing file instead of a new one.
3. Confirm.

## What it does not do
- A file taken from another object of Schrift is added as a copy: changing one does not change the other.
- Adding a file sends nothing for signing: a signer row and sending do that.
- A scan of a paper with a wet signature leaves the signer's row unsigned, and the document keeps waiting for it. When the electronic signature is needed -> `../signing/outside-signer.md` or `../signing/import-signature.md`.
- Text on a photo is not read by the search: put the key numbers and names into the subject or description.

## What happens by itself and to others
- A file to be signed is visible to everyone who has access to the document, guests and partner companies with access included.
- For a supporting file the author decides: if you clear the recipients, only you see it.
- A file to be signed added after signatures were given makes them invalid; the system warns first -> `../signing/signatures-after-change.md`.
- Files of the document template come into every new document -> `../automation/create-template.md`.

## Limits
In the web app one file is up to 100 MB; to be signed with a qualified signature, up to 50 MB. Files are checked by antivirus; an infected one is blocked. An empty file (0 bytes) is not accepted.
- "Не вдалося обробити файл. Будь ласка, спробуйте ще раз." when adding: the uploaded file is no longer there or you have no access to it. Repeating with the same upload does not help: refresh the page and attach the file again.
- "Зміст файлу недоступний": the storage could not read the file now. Repeat later; if it stays, upload the file again.

## Undo
Delete the file, it goes to the trash -> `delete-or-restore-file.md`. Signatures that became invalid do not come back by deleting it.

## Related
- `files-to-sign.md`, `file-versions.md`
- access for others: `../documents/open-access.md`
