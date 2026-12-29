# Restore a deleted document or erase it for good

**Asks like:** відновити видалений документ, повернути з кошика, восстановить удалённый договор, удалить навсегда, номер зайнятий
**In short:** A deleted document can be returned for about 30 days, but without its withdrawn signature requests and links; erasing it for good cannot be undone.
**Not this:** delete it first -> `delete-document.md`; a rejected document is stopped, not deleted -> `reject-document.md`; a deleted file -> `../files/delete-or-restore-file.md`.

## Where
- "Документи" -> main filter "Усі" -> "Статус" -> "Видалено" -> the document -> "Відновити" or "Видалити назавжди".
- API: `RestoreDocument`, `DeleteDocumentFinal`.

## Who can
- "Відновити": whoever still has the document under "Видалено", not only the owner, if their role and access level allow documents.
- "Видалити назавжди": the owner, on the same conditions as for deleting, time limit included (`delete-document.md`), or a person in super-administrator mode, without these conditions. For another person's document use "Видалити об'єкт" in the participants list.

## Before you start
Under "Видалено" you see only documents you had access to.

## Already filled in
none

## Steps
1. Open the list with the status "Видалено" and the document.
2. Press "Відновити".
3. If the window "Номер зайнятий" appears, another document of the journal took the number: "Відновити" restores it with the next free suffix (238 becomes 238/1, or 238/2 if 238/1 is taken); the window names the new number; the choice is made during restoring, a restored document is not renumbered by it, "Скасувати" leaves it in the trash. By API the refusal stays until the call confirms the suffix (`WithNumberSuffix=true`): ask the person first.

## What it does not do
Restoring does not bring back the withdrawn signature requests, the registration task, links to other objects, group-signing links or the link with Вчасно: send for signing and link again.

## What happens by itself and to others
- The document returns with its files, history and signatures; its status is worked out again, so do not promise it is exactly as before. A free number is kept, but look in the journal and read the number back after restoring.
- **Cannot be undone:** "Видалити назавжди" erases the document for everybody at once.
- Without any action the trash erases a document 30 days after its last deletion by a daily cleanup; the hour is not fixed. Documents exchanged with a partner company are not erased this way. Files may be erased from the trash earlier: `../files/delete-or-restore-file.md`.

## Limits
none

## Undo
Delete the restored document again. An erased document cannot be returned.

## Related
- before: `delete-document.md`
- usually next: `../signing/send-for-signing.md`
