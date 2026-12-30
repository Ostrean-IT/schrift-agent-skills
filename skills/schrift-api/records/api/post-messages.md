# Post messages from our system

**Asks like:** щоб наша система писала повідомлення у Шрифт, надіслати коментар до документа з CRM, бот пише виконавцям, чому повідомлення пішло як нотатка
**In short:** A program sends messages and notes into documents, tasks and events. A message without a receiver is saved as a note and rings for nobody, except those who follow the task or document when it is addressed to the whole working group.
**Not this:** e-mail letters outside -> `../mail/write-letter.md`; reading changes -> `read-changes.md`.

## Where
- API: `SendDocumentMessage`, `SendTaskMessage`, `SendEventMessage`, the note operations, `CreateChat`.

## Who can
The key's position needs access to the object.

## Before you start
Decide who must be told and who may only see.

## Already filled in
none

## Steps
1. Choose the object and the recipients: positions, departments, organisations, groups or the working group.
2. Mark whom to notify as receiver; others get silent access.
3. Send, with `Idempotency-Key` to avoid repeats.

## What it does not do
- Without a receiver the text is recorded as a note.
- A private object does not admit a new participant.

## What happens by itself and to others
- **Sends a message:** receivers are notified. Adding the working group as silent still notifies its members who follow the task or document.
- **Sends a message:** a contact person outside the company with an e-mail gets it as a letter, also when reached through the working group or already taking part in the event; a key "Для ШІ" is refused this until the owner allows irreversible actions.
- **Opens access:** recipients added to the message get access to the object.
- The message is shown as made by the position of the key, with the key's name in history.

## Limits
- More than 1500 visible characters or 20 lines is refused with 422; in an encrypted company this is not checked.
- Put the full text into a file in the same request and keep the beginning as the message.
- Company limits apply.

## Undo
- `UpdateEventDescription` changes the text: only the author's; the former text is not kept and receivers see it as unread again.
- `DeleteEvent` deletes a message for good, with its files. An AI key is refused the delete (422) until the owner allows it, not the change.
- After the company's period for changes both can be refused once others have access.

## Related
- `../communications/notify-or-silent.md`
- `get-key.md`
