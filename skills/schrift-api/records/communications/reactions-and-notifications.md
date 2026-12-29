# Reactions and the panel of system notifications

**Asks like:** що за смайлик біля меню, де подивитися реакції на мої повідомлення, поставити лайк, хто поставив реакцію, куди зникли нотифікації, дзвіночок у меню, где уведомления системы
**In short:** The smiley in the main menu opens one panel with reactions to your events and notifications from the system. General notifications of the system leave the panel after 30 days; reactions stay.
**Not this:** messages addressed to you -> `incoming-feed.md`; phone push and pop-ups -> `push-and-live-signals.md`; letters about new events -> `email-notifications.md`.

## Where
- The smiley button in the main menu; the panel is titled "Нотифікації від системи та реакції на ваші події".
- To react: point at a message or another event -> "Додати реакцію".
- API: `AddEventReaction`, `DeleteEventReaction`; for reading the panel look for the operation in the OpenAPI file.

## Who can
- React: whoever has access to the event.
- The panel shows only what concerns you. Problems of exchange with Вчасно come to positions that may change "Налаштування інтеграцій".

## Before you start
none

## Already filled in
none

## Steps
1. A bell on the smiley means there is something new. Press the smiley.
2. Read the entries: they are grouped by day.
3. The icon with an arrow opens the event that got the reaction, or the Вчасно document.
4. Press Esc or click outside the panel to close it.

## What it does not do
- The panel does not hold messages or tasks; look for those in the feed and in the task list.
- A reaction is not an answer, an agreement or a signature, and it does not close a task.

## What happens by itself and to others
- **Sends a message:** a reaction to someone else's event puts a notification into its author's panel. A reaction to your own event notifies nobody.
- Everybody who sees the event sees the reactions under it.
- One person puts the same reaction once, however many positions they hold; different ones may stand together.
- Opening the panel marks the shown entries as read, and the bell goes out. A reaction already seen under the event in the feed is marked as read too.
- From the system come, for example: "Користувач прийняв запрошення до компанії", "Результат за місяць по Score", switching the exchange with Вчасно on or off for an organization and its errors ("Документ не надіслано у Вчасно"), blocking of communication with a contact or counterparty, "Правило автоматизації деактивовано", "Документ не передано компанії-партнеру".
- When a person's access to the event is closed, their reaction is no longer counted.

## Limits
System notifications that belong to no document or task (an accepted invitation, blocking of communication, a switched exchange) are erased by a daily cleanup when older than 30 days. Entries about a certain object, such as reactions, stay while the event exists. If a problem has to be kept, write it down in a task or message.

## Undo
Remove your own reaction: its notification leaves the author's panel too. A reaction of another person cannot be removed.

## Related
- `write-message.md` - answer in words
- `was-it-read.md` - whether a message was read
