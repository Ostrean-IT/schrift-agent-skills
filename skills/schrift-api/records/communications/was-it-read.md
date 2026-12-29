# Check who received and read a message

**Asks like:** чи прочитали моє повідомлення, хто ознайомився з документом, кто прочитал сообщение, одна чи дві галочки, чому немає позначки про прочитання, що саме змінили в задачі
**In short:** Details of an event show who was notified and when they read it. The most costly slip: treating a missing mark of a quiet recipient as "did not see".
**Not this:** requiring confirmation by signature or a task is a different thing; notification choice -> `notify-or-silent.md`.

## Where
- The icon "ⓘ" on the event -> "Деталі".
- API: `ListEventAccesses`.

## Who can
Whoever can open the event's details.

## Before you start
none

## Already filled in
none

## Steps
1. Open the event details.
2. In "Надіслано зі сповіщенням" see the date and time of reading, with the name of an acting person or referent who read for the position.
3. "Очікується прочитання" means not read; "Доступ був закритий до прочитання події" means access was taken away first.
4. "Доступ відкрито" lists people without a notification, "Надіслано на email" the guests and mail recipients.
5. In "Задача змінена" the details show what was changed, the old and the new value; "Показувати деталі змін" in the events filter shows it in the list.

## What it does not do
- **No read mark does not prove nobody saw it:** a phone push may show the text.
- Only those notified have a reading mark; others have none even if they read.
- Ticks on your message in the list: one - sent, two - at least one notified recipient read, not necessarily all.
- In "Надіслано на email" a blank read date does not prove the letter was not opened: it may stay blank when the mail program blocks pictures.

## What happens by itself and to others
- When you edit the text, the message becomes unread for its recipients again.
- A new employee not yet accepted into the company does not see messages at all.

## Limits
none

## Undo
none

## Related
- `change-or-delete-message.md`
- `write-message.md`
