# Edit a file in the browser

**Asks like:** як виправити договір без скачування, немає кнопки "Зберегти", редактировать Word прямо в Schrift, чи залишиться старий текст, хто що змінив у файлі
**In short:** Word (DOCX), Markdown and HTML can be edited inside Schrift. "Зберегти" writes over the same file with no version; "Зберегти як..." keeps the old text.
**Not this:** replace a file with a new one from your computer, accept a version -> `file-versions.md`.

## Where
Open the file (a double click opens it for viewing only) -> panel "Властивості файлу" -> "Змінити файл". Only then the save buttons appear.

## Who can
- "Змінити файл" for DOCX, HTML and Markdown is offered even without the right to change the file: then only "Зберегти як..." is left. Other formats offer "Створити копію" instead.
- "Зберегти": only the position that added the file, while the file is not signed or approved and nobody else has had access to it longer than the company limit (24 hours by default; no limit when that position may change "Загальні налаштування", by default only the role "Власник").

## Before you start
If "Зберегти" is missing, one of those conditions failed: use "Зберегти як..." - a new version or a separate file.

## Already filled in
"Трекінг змін" (track changes) is on from the start for a Word file to be signed while the document is a draft, on review, signing or registration. It is off for supporting files and for a registered document.

## Steps
1. Press "Змінити файл" and edit.
2. Press "Зберегти як..." to keep the old text, or "Зберегти" to overwrite.

## What it does not do
- "Зберегти" makes no version: the old text remains only in the marked changes, and only while marking was on.
- The employee can switch marking off, so no marks do not prove that nothing changed.
- Content fields of a template file are written into it only after "Зберегти поля". A value typed in the file's field panel stays in this file: the card of the document does not change, and in this file it wins over the value of the card.

## What happens by itself and to others
- Typing changes nothing for others until you save.
- **Cannot be undone:** "Зберегти" over a file replaces its previous content.
- Saving a new current version of a file to sign makes earlier signatures invalid -> `../signing/signatures-after-change.md`.
- Unsaved text of a file that is not very large is offered back after a reload in the same browser: notice "Ви не закінчили редагування" with "Відновити текст" or "Видалити чернетку" (the latter removes it for good).

## Limits
The company time limit is a company setting -> `../company/general-settings.md`.

## Undo
After "Зберегти як..." make the old version current -> `file-versions.md`. After "Зберегти" there is no old version to return to.

## Related
- `file-versions.md`
- `../automation/create-template.md` - content fields that limit what is editable
