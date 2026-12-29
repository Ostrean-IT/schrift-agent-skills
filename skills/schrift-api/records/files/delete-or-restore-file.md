# Delete or restore a file

**Asks like:** видалив файл, як повернути, удалить файл из подписанного договора, як очистити кошик, чи не пропаде мій файл, файл позначений як заражений, "Деякі файли не були видалені"
**In short:** A deleted file goes to the trash of its document and can be restored, but it comes back as a supporting file even if it was one to sign. Final deletion cannot be undone.
**Not this:** delete the whole document -> `../documents/delete-document.md`.

## Where
- "..." of the file -> "Видалити" (the whole file with all versions), or "Видалити версію" (one version that is not current).
- Trash: tab "Файли" -> "Показати видалені" -> "..." -> "Відновити файл"; for good: "Видалити файл з кошика" or "Видалити все".
- API: `DeleteDocumentFile`, `RestoreDocumentFile`, `DeleteDocumentFileFinal`.

## Who can
A position with the right "Об'єкти - Дії" and access to the file. While the company setting "Вільна постановка задач" is on (the default), that is enough even for somebody else's file; with it off, only the file's owner, a position that may give tasks to the owner, and whoever may edit the document. A version that is not current may also be deleted by its author. A file to sign can be deleted only while files to sign are open for changes -> `files-to-sign.md`.

## Before you start
For a file to sign the system warns "Отримані підписи стануть недійсними".

## Already filled in
none

## Steps
1. Delete; confirm the warning if it appears.
2. To return it, restore from the trash and, if it must be signed, tick "Підписується" again.

## What it does not do
- **Another way:** a deleted file is not hidden. Whoever received it when it was added or sent to them can still find it under "Показати видалені" and in "Файли" -> "Видалені" and can open it until it is removed for good. A file added by mistake: delete it from the trash too; if that is refused, do not promise that it is hidden.
- Restoring does not make the file "to be signed" again and does not bring back lost signatures.
- A version deleted alone does not return among the versions: it comes back as a separate supporting file.
- Final deletion is not offered for a signed or approved file, nor for one another employee could open longer than the company limit (24 hours by default; no limit when the position that added it may change "Загальні налаштування", by default only the role "Власник"), nor when the file was moved to the trash by a position other than the one that added it.

## What happens by itself and to others
- **Cannot be undone:** final deletion, and signatures lost by deleting a file to sign.
- The trash is emptied by itself after 14 days by default (the web app has no setting for this period); protected files stay.
- **Cannot be undone:** deleting the event that added a file deletes that file for good, past the trash; if it added the current version, the previous one becomes current. An event is not deleted while its file has later versions or is tied to another event, such as a signature.
- "Видалити все" silently leaves files that cannot be removed for good.
- Uploaded files are checked by antivirus: an infected one is marked and cannot be downloaded.

## Limits
The hint in the trash names the period that really applies in the company.

"Деякі файли не були видалені." with a count after deleting several files: the others are in the trash. Delete the remaining ones one by one: each refusal then names its reason.

## Undo
"Відновити файл" while the content is still there.

## Related
- `file-versions.md`
- `../documents/document-vanished.md`
