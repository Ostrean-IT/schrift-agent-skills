# Versions of a file

**Asks like:** моя правка замінила файл чи ні, где старый текст договора, як порівняти дві версії, прийняти чи відхилити версію партнера, повернути попередню редакцію, "Файл не доступний", "Файл змінено"
**In short:** A new version keeps the old text in the history; "Зберегти" in the editor does not make one. A new current version of a file to sign makes earlier signatures invalid.
**Not this:** editing in the browser and the two save buttons -> `edit-file-in-browser.md`.

## Where
- Open the file -> side panel "Версії" -> "Версія"; or "..." of the file -> "Додати нову версію"; or "Додати як..." in the adding window.
- Deciding on a version: "..." of the version -> "Прийняти версію", "Відхилити версію", "Зробити поточною версією".
- Difference between two versions: "Порівняти з" in the menu of a version compares it with the open one, Word (DOCX) only; the template can be compared too.
- What changed since a person signed: when their signature became invalid or is awaited again and there is a DOCX file, their signer row has the icon "Показати результат порівняння поточної версії з версією файлів, які раніше вже отримали підпис цього підписанта".
- API: `UpdateDocumentFile`, `ListDocumentFileVersions`, `AcceptDocumentFile`, `RejectDocumentFileVersion`, `AcceptDocumentFileMainVersion`.

## Who can
- Offer a version of a file to sign: those in the working group; of a supporting file: those given access to it; both only where the company recipient rules let them send to the file owner.
- Make it current or accept: a position with the right "Об'єкти - Дії" and access to the file that owns the file, may give tasks to the owner, or may edit the document; while "Вільна постановка задач" is on (the default), every position may give tasks to anyone.

## Before you start
A file to sign must be open for changes -> `files-to-sign.md`.

## Already filled in
none

## Steps
1. Add the version and choose "Поточна версія" (replaces the text at once, needs the right to decide) or "Версія на розгляді" (the text does not change until accepted).
2. Accept or reject a version under review. To return an old or rejected text use "Зробити поточною версією".

## What it does not do
- A version under review changes nothing for signers.
- A new version does not hide wrong or secret content: the old text stays in "Версії", and those who received it can still open it. Removing it -> `delete-or-restore-file.md`.

## What happens by itself and to others
- The owner of the file gets every new version, also one under review, in their feed and may open it. The owner is the document's owner for a file to sign and whoever added it for a supporting one.
- **Does not work when:** the owner of the file is inactive: a new version is refused; add the file as a new one.
- A new current version turns the other versions under review into rejected ones.
- **Cannot be undone:** a new current version of a file to sign makes earlier signatures invalid, and a stamp layout saved by hand is not carried over.
- The author of a version is told when it is accepted; for a file to sign also the signers and the document owner.
- A file downloaded while the comparison is open contains the change marks under its usual name: leave the comparison before downloading a clean copy.

## Limits
- Someone saved a newer current version while you were editing: the window "Файл змінено" says who and when. "Зберегти мою версію" adds yours as the newer one, theirs stays in the history; their changes are not merged into your text, so compare the two. "Скасувати" saves nothing.
- "Файл не доступний" when saving a version: there is no current version to save over, usually because the file was deleted or you no longer have access to it. Keep your text, reload the document, then add a version to the current file or add yours as a new file.
- No button to accept usually means the version is already decided, the document is closed, or the position may not decide.

## Undo
An earlier version can be made current again; the lost signatures are not restored. An old version that is not current can be deleted -> `delete-or-restore-file.md`.

## Related
- approving the text before signing: `../signing/agree-text-first.md`
