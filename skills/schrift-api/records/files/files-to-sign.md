# Which files are signed and which are just for reference

**Asks like:** які файли підписують, як зробити додаток без підпису, что именно подписывает директор, зняти галочку "Підписується", чому не можу замінити файл у підписаному документі
**In short:** Files marked "Підписується" are what the signers sign; the others are supporting material. Changing a file to sign after signatures were given makes them invalid.
**Not this:** add a file -> `add-or-create-file.md`; accept someone's new text -> `file-versions.md`.

## Where
- The mark is set in the window when adding; later "..." of the file -> "Змінити властивості".
- The document card itself (tile "Картка документа") has "Додати до файлів, які підписуються" and "Виключити з файлів, які підписуються".
- API: `UpdateDocumentFile`.

## Who can
Whoever may edit the document. A member of the working group without that right can only offer a new version for review -> `file-versions.md`.

## Before you start
When the files to sign are closed:
- Before registration, signatures of your own employees and of outside people who signed by a link do not close them: the system warns, and after the change those signatures are invalid and must be collected again.
- When both your side and a partner company working in Schrift have signed, a change needs the signers' consent ("Дозволити зміну документа").
- After registration they are closed for everybody until "Відкрити редагування" is used and signers agree -> `../documents/edit-signed-or-registered.md`.
- A document sent through Вчасно is open only until the first valid signature; one received through Вчасно is closed from the start.
- A rejected document and a document in group signing: closed.

## Already filled in
See `add-or-create-file.md`: the tick depends on where the file was added from.

## Steps
1. Open the file's properties or the card tile's menu.
2. Change the mark and confirm the warning about signatures if it appears.

## What it does not do
- The mark sends nothing for signing.
- The document card cannot be left out unless there is at least one file to sign.

## What happens by itself and to others
- A file to sign opens to the whole working group; it can carry signature stamps on the PDF -> `stamps-on-pdf.md`.
- **Cannot be undone:** signatures made invalid by the change do not come back; they are collected again -> `../signing/signatures-after-change.md`.
- Supporting files do not depend on these rules: they can be added and changed after signing and registration.

## Limits
none

## Undo
The mark can be set back while the files are open for changes; lost signatures do not return.

## Related
- `replace-with-pdf.md` - fix the look before signing
