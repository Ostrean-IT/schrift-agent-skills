# Read, remove, postpone and pin in the feed

**Asks like:** прочитати все одразу, прибрати прочитані з вхідних, як відкласти повідомлення, закрепить чат наверху, змінити порядок закріплених чатів, чому всі повідомлення стали прочитаними
**In short:** Bulk and per-row actions clear the feed. The most costly slip: "Прочитати все" and removing rows mark things read for the senders, with no undo.
**Not this:** choosing the lists you see -> `incoming-feed.md`; deleting a message -> `change-or-delete-message.md`; a favourite star is a personal selection, not a pin.

## Where
- "Комунікації": buttons above the feed and on a row when you point at it; flag icon on an event.
- API: `MarkEventsAsRead`, `HideFeedDocument`, `ReturnFeedDocument`, `PinFeedDocument`, `ChangeEventsImportance`, `ChangeEventsWorkOut`.

## Who can
Needs the change right "Об'єкти - Дії". Hidden and pinned state belongs to the position: a referent or acting person changes it for the holder.

## Before you start
Set the filter first: bulk buttons take everything matching the filter, not only visible rows. They are disabled while you search.

## Already filled in
none

## Steps
1. "Прочитати все" (in "Вхідні" and "Усі", while something is unread): after a confirmation reads all matching.
2. "Прибрати прочитані" (only in "Вхідні", work style "Як пошта"): removes all read rows, pinned too.
3. "Прибрати з вхідних" on a row: the object leaves "Вхідні" and its unread events become read.
4. "Прибрати все" in "Розібрати": asks to confirm, removes everything matching except postponed ones and marks what it removes as read.
5. "Відкласти" (flag) on an event, "Готово" to finish. "Відкладені" lists them; in "Розбираю події" they stay in "Розібрати".
6. "Закріпити" keeps an object above "Усі"; "Відкріпити" removes it. Drag pinned objects to change their order (on the phone press and hold, then drag); the others go by their latest events and cannot be arranged by hand.

## What it does not do
- Nothing is deleted; removed objects stay in "Усі".
- "Прибрати прочитані" reads nothing.
- Postponing sets no date or reminder, and others do not see the flag.
- A pin does not bring a removed object back to "Вхідні".

## What happens by itself and to others
- **Sends a message:** marking read, by any of these, shows authors that you read.
- A removed object returns to "Вхідні" when a new unread event for your position arrives.

## Limits
Up to 20 pinned objects per position: "Можна закріпити не більше 20 об'єктів".

## Undo
**Cannot be undone:** read marks stay. There is no "Скасувати" toast; "Повернути у вхідні" on the row in "Усі" returns an object removed from "Вхідні". In "Розбираю події" an event removed from "Розібрати" is put back through its menu.

## Related
- who sees the read mark: `was-it-read.md`
- finding a removed object: `find-correspondence.md`
