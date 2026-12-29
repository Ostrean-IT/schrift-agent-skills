# Edit or delete a sent message

**Asks like:** відредагувати повідомлення, видалити відправлене, чому не можу видалити свій коментар, убрать сообщение у всех, немає кнопки редагування, змінити вчорашнє повідомлення, випадково додав у повідомленні не ту людину, як забрати доступ, я не адміністратор, видалив повідомлення, а людина все одно бачить задачу
**In short:** The author can change the text or delete within a company time limit. The most costly slip: deleting also removes the files attached to the message and closes the access it gave.
**Not this:** removing a row from your own feed -> `clear-unread.md`; a message scheduled but not yet sent -> its card, `write-message.md`; closing one person's access only -> the event details; cancelling a signature or task is another action.

## Where
- The menu of the event in the feed, "Події" or "Деталі".
- Company term: "Адміністрування" -> "Акаунт компанії" -> "Ліміт за часом, протягом якого можлива зміна та видалення багатосуб'єктних подій".
- API: `UpdateEventDescription`, `DeleteEvent`, `CloseEventAccess`.

## Who can
The position that sent it. While only the author has access, there is no time limit. Otherwise the company term applies: 24 hours in a new company; with the limit off there is none. For a position with the change right "Загальні налаштування" (by default only the owner) there is no term, but still only for its own events.

## Before you start
Save attached files you still need.

## Already filled in
none

## Steps
1. Open the event menu.
2. Edit the text, or delete and confirm.
**Another way:** to keep the message and take it from one person, close their access in "Деталі" of the message, within the same term. If the message is open to "Робоча група", first press "Залишити доступ лише учасникам події" there (then only the named participants see it): otherwise a member of the group keeps seeing it.

## What it does not do
- Recipients of a sent message are not changed by editing: open access or send again.
- An event whose files have newer versions or are linked to later events cannot be deleted while those exist: delete from the latest to the earliest, or close its access. Signature events sharing one file cannot be deleted at all, nor can some other events, for example a task given to a person of a partner company.

## What happens by itself and to others
- Editing marks the event changed ("Змінено") and unread for recipients again; do not expect a new phone push, so write a new message if it matters.
- **Cannot be undone:** deleting removes the message for everyone, its files and the access it gave, including access passed on from it; access a person also has on other grounds stays. Deleting a creation event deletes the object itself (for example a task).
- What was read stays read, and a delivered e-mail is not taken back.
- The phone app is told to remove an unread push; do not promise it.

## Limits
**Does not work when:** the company term has passed or the message is not yours: the menu items disappear; send a correction as a reply.

## Undo
none for a deleted message; an edit can be edited back within the term.

## Related
- `was-it-read.md`
- `write-message.md`
