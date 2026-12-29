# Delete a letter

**Asks like:** видалити лист, як видалити кілька листів, чому немає кнопки видалити в листі, відновити видалений лист, удалить письмо навсегда, отозвать письмо, хто бачить видалений лист
**In short:** A letter goes to the trash for about 30 days and can be returned. Usually only a letter that no colleague has access to can be deleted, and the copy of the person outside the company stays with them.
**Not this:** advertising and strangers -> `spam.md`; an address that should stop getting mass letters -> `unsubscribe.md`; a document -> `../documents/delete-document.md`.

## Where
- The letter -> the button "Видалити", or menu "⋯" -> "Видалити"; the same line is in the menu of the letter in the list.
- Deleted letters: mail section -> main filter "Видалено" -> the letter -> "Відновити" or "Видалити назавжди".
- API: `DeleteDocument`, `RestoreDocument`, `DeleteDocumentFinal` with the id of the letter; `ListEMails` finds it.

## Who can
- "Видалити": the sender of your outgoing letter or draft; for a letter received from outside, the only position that has it.
- "Відновити": whoever has access to the deleted letter, not only the one who deleted it.
- "Видалити назавжди": on the same conditions as "Видалити".

## Before you start
**Does not work when:** any of these is true; "Видалити" is then not shown:
- another position of your company also has access to the sent or received letter, for example it was a recipient or the letter was forwarded to it;
- a colleague acted in the letter or linked it to another object;
- the letter is shared with a partner company.

A draft that colleagues can see may be deleted by its sender only within the company time limit: the setting "Видалення і зміна інформації", 24 hours by default, counted from the first event where another position was a recipient or copy (silent access does not start it). There is no limit for a letter only you have, for a position with the change right "Загальні налаштування" (by default only the owner), or when the setting is off.
**Another way:** a letter shared with colleagues can be deleted by a super administrator, or with "Видалити об'єкт" by a position that has the right to it; when it warns that it can only close access, the others lose the letter and restoring does not open it to them again (`../documents/delete-document.md`). If you shared the letter yourself and no colleague acted in it, close their access first: "Видалити" then appears.

## Already filled in
none

## Steps
1. Open the letter -> "⋯" -> "Видалити".
2. Read the question: "Цей документ буде переміщено до кошика. Ви зможете відновити його або видалити остаточно пізніше."
3. Press "Видалити". There is no message about success: the letter leaves the list.
4. Several letters: repeat for each one; according to the help center they cannot be deleted at once.

## What it does not do
- **Cannot be undone:** a sent letter is not recalled. The recipient outside keeps it, whatever you delete here.
- "Видалити" does not close access: a colleague who had the letter still finds it under "Видалено" and can restore it.
- Does not stop further letters from the same sender.

## What happens by itself and to others
- The letter disappears from the usual lists of everybody who had it, and its unread marks are cleared.
- Links to other objects are removed and unanswered signature requests are withdrawn.
- **Cannot be undone:** "Видалити назавжди" erases the letter with its files for everybody at once.

## Limits
A letter in the trash is erased for good by itself about 30 days after deletion.

## Undo
"Відновити" under the filter "Видалено". The letter returns as sent, received or draft; removed links and withdrawn requests do not return. An erased letter cannot be returned.

## Related
- `../documents/restore-or-delete-for-good.md` - the trash
- `write-letter.md` - send a correction
