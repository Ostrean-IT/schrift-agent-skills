# Choose how "Комунікації" shows incoming items

**Asks like:** як налаштувати вхідні, де кнопка «Розібрати», чому в мене немає «Вхідні», как перейти в режим почты, прибрати зайві документи зі стрічки, у телефоні немає вкладки «Розібрати»
**In short:** Three work styles decide which lists "Комунікації" has. The most costly slip: opening "Розібрати" already marks unread events as read, and senders see it.
**Not this:** removing rows or reading in bulk -> `clear-unread.md`; looking for a particular letter -> `find-correspondence.md`; notification letters -> `email-notifications.md`.

## Where
- Your position name at the top of the web app -> "Профіль співробітника" -> "Налаштування оформлення" -> "Як я працюю з подіями".
- API: `ListEvents` for events by filter.

## Who can
Every employee, only for themselves; it applies on all their devices.

## Before you start
When someone says "I have no such item", ask which style they use.

## Already filled in
"Як месенджер".

## Steps
1. "Як месенджер": "Усі", "Відкладені", "Видалено"; opens "Усі".
2. "Як пошта": "Вхідні", "Усі", "Відкладені", "Видалено"; opens "Вхідні".
3. "Розбираю події": "Розібрати", "Усі", "Видалено"; opens "Розібрати".
4. In "Усі" choose "За перепискою" (only objects where you take part in correspondence) or "За доступом" (default: any event you may see raises the object).
5. "Непрочитані" above the feed leaves only objects with unread events; on a row "Прочитати" reads one, "Показати" expands a long text or several unread events.

## What it does not do
- The choice does not change access or notifications.
- The switch is off while there is text in the search: search in "Усі" always works "За доступом".

## What happens by itself and to others
- **Sends a message:** in "Розібрати", opening or clicking the list marks unread events as read, including ones not yet shown on screen; authors see that you have read them.
- A referent or acting person who opens or processes events does it for the holder of the position too.
- "Розібрати" keeps events until you remove them; reading alone does not remove them.
- Your own reply or access given without notification does not bring a removed object back to "Вхідні"; a new unread event for you does.

## Limits
none

## Undo
Change the style back; read marks are not returned.

## Related
- usually next: `clear-unread.md`
- signals: `push-and-live-signals.md`
