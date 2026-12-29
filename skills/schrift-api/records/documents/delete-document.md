# Delete a document

**Asks like:** видалити документ, чому немає кнопки видалити, удалить ошибочный договор, не даёт удалить, удалить документ уволившегося
**In short:** Moves the document to the trash for about 30 days; restoring it does not return withdrawn signature requests and links.
**Not this:** keep it with its history but stop it -> `reject-document.md`; get it back or erase it now -> `restore-or-delete-for-good.md`; only take it off one person -> `close-access.md`.

## Where
- The menu of the document -> "Видалити" -> window "Видалити документ?".
- Someone else's document: participants list of the card -> its settings -> "Видалити об'єкт".
- API: `DeleteDocument`; for "Видалити об'єкт" - `CheckDocumentEnforceDelete`, then `EnforceDeleteDocument`.
- **Cannot be undone:** when the check says it cannot delete (a document of a partner company or open to its protected person) but may close access, `EnforceDeleteDocument` still moves the document to the trash and also closes the access of positions, counterparties and contacts; restoring does not open it again. Read the check answer and ask the person first.

## Who can
- "Видалити": the owner (who holds the document now, not always its creator).
- "Видалити об'єкт": a position with the right "Управління доступом до об'єктів" that itself has access and may act for a participant; if a participant holds the company owner role, only a position with that role.
- A super administrator of the company; a registered document only while its editing is open.

## Before you start
"Видалити" is refused to the owner when:
- somebody else has linked the document or acted in it;
- others can see it and it is locked by signatures or registration, or the company time limit has passed since another position first became a recipient or copy of an event here - access opened "Без сповіщення" or through a journal does not start it (setting "Видалення і зміна інформації", 24 hours by default; switched off means no limit). A position that may change "Загальні налаштування" (by default only the role "Власник", not "Адміністратор") has no time limit.
While only the owner sees it and nobody else acted, it can be deleted at any time, even registered. A document exchanged with a partner company cannot be deleted by its owner; super-administrator mode is not stopped by this. If deletion is refused and the document is not registered, reject it instead.
"Видалити об'єкт" ignores the owner's conditions and works on registered documents, but its line is inactive for a document of a partner company or open to a protected person of one. The hint of the inactive line names the reason: "Видалити об'єкт не можна: його отримано від контрагента або контрагент уже працював з ним" or "Видалити об'єкт не можна: ваша посада ним не керує"; a general hint about missing rights is also possible.

## Already filled in
none

## Steps
1. Choose "Видалити".
2. Read the window: "Цей документ буде переміщено до кошика. Ви зможете відновити його або видалити остаточно пізніше."
3. Press "Видалити".

## What it does not do
- Does not erase at once: the document gets the status "Видалено".
- Does not close execution and other tasks.
- Does not hide the document from those who had access: they find it under "Статус" -> "Видалено" and can restore it. To take it from a person, close their access (`close-access.md`).

## What happens by itself and to others
- The registration task is closed and unanswered signature requests are withdrawn; messages scheduled for later in the document are removed unsent.
- Links to other objects and group-signing links are removed; the link with Вчасно is broken and the document is removed there.
- The number becomes free for the journal.
- **Cannot be undone:** "Видалити об'єкт" on a document already in the trash erases it for good.

## Limits
A rule action can move a document to the trash but does not erase it.

## Undo
`restore-or-delete-for-good.md`. Withdrawn requests and links do not return.

## Related
- instead: `reject-document.md` - when deletion is refused
- after: `restore-or-delete-for-good.md`
