# Notify a person or give quiet access

**Asks like:** надіслати без сповіщення, тихий доступ, чому співробітник не отримав сповіщення, сообщить без уведомления, дзвіночок біля одержувача
**In short:** The bell beside each recipient decides signal or silent access. The most costly slip: the bell is off for "Робоча група", departments, companies and mailing lists, so they see but are not told.
**Not this:** choosing recipients -> `message-recipients.md`; following an object is its bell "Відстеження подій"; notification settings -> `email-notifications.md`.

## Where
- The bell next to each name in "Одержувачі" (recipients must be shown); the same in access windows.
- API: the access type in `Targets`.

## Who can
The sender.

## Before you start
Show the recipients, otherwise you cannot see or change the bells.

## Already filled in
On for individual people; off for "Робоча група", a department, a company or a mailing list. In "Комунікації" the group is added with the bell on.

## Steps
1. Choose recipients.
2. Press the bell beside each to switch it.
3. Send.

## What it does not do
- Without the bell there is no signal, no "Розібрати" entry and no read mark.
- A silent recipient still sees the message in the object, except an outside contact covered only by "Робоча група" with the bell off: the message is not opened to them.
- A message cannot be scheduled for later when every chosen recipient has the bell off: "Оберіть одержувача зі сповіщенням".

## What happens by itself and to others
- **Sends a message:** with the bell the recipient gets an unread event, counter, web pop-up, phone push, and it counts for the e-mail about new events; reading is recorded.
- **Sends a message:** while recipients are hidden, the whole working group is notified, whatever bells would otherwise show.
- A bell on "Робоча група" notifies its members at the moment of sending; a colleague who joins later sees the message without a notification.
- **Opens access:** silent access still opens the content.
- **Sends a message:** a contact without a Schrift account with an e-mail address gets a letter with a link even when the bell is off.
- Someone who turned on "Відстеження подій" for the object is notified of its shared events anyway.
- Acting persons and referents of the position get the same.

## Limits
Confirmation from 5 people to be notified.

## Undo
A sent signal cannot be recalled. To notify later, send a new message with the bell on, or schedule one -> `write-message.md`.

## Related
- `was-it-read.md`
- `push-and-live-signals.md`
