# Open a position's documents to another position

**Asks like:** дати новій посаді доступ до документів колеги, відкрити архів відділу іншій посаді, показать старые документы новичку, нова посада не бачить старих документів, скопіювати доступ
**In short:** Gives another position access to chosen documents and tasks; the first keeps everything. By default only events open to the whole working group are shared and no child tasks.
**Not this:** move and take away from the source -> `hand-over-position-work.md`; let a person act for the position -> `substitute-during-absence.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position that has the documents -> "Змінити доступ до об'єктів" -> "Відкриття доступу".
API: `OpenAccessToPositionObjects`.

## Who can
The right "Управління доступом до об'єктів" (change): by default "Власник" and "Адміністратор", not a department administrator. Objects of a position with "Власник" - only a staff owner. Same rules as in `hand-over-position-work.md`.

## Before you start
The source position is active; objects are picked from its list. No other access process runs in the company.

## Already filled in
No target and no objects; "Відкрити доступ до дочірніх задач" and "Відкрити доступ до всіх подій, доступних вихідній посаді" are unticked.

**Opens access:** if the position has closed personal chats, "Включно із закритими особистими чатами" appears after the target is chosen and ticks itself while the protection in `personal-chats-on-staff-change.md` is off or the same person holds both positions; a ticked box opens all of them even with nothing chosen, so untick it if they must stay closed.

## Steps
1. "Відкриття доступу" -> "Цільова посада".
2. "Вибрати об'єкти" - with search and filters. The checkbox "Усі" ticks the rows already loaded in the list: scroll to the end first and compare the number chosen with "Доступно об'єктів".
3. Tick the two boxes if child tasks and earlier events are needed.
4. **Opens access:** press "Виконати".

## What it does not do
- Does not change owner, executors or signers and gives no tasks.
- Does not cover documents the source gets later: a one-time action, not a rule. For the new ones: add the position to the documents as they are created (a template or an automation rule can do it), let it read the journal, or repeat this action.
- Does not raise the access level: a more secret document stays hidden from the target's person.

## What happens by itself and to others
The target is not notified from this window; the source's access does not change.

## Limits
There is no single choice "all objects" as in the handover: they are ticked in the list, one source position at a time. A personal chat that two active positions still hold cannot get a third: "Особистий чат: усі місця зайняті, нову посаду додати не можна". Closed personal chats -> `personal-chats-on-staff-change.md`.

## Undo
Close access for the target position on the same objects -> `close-position-access.md`; there is no one-click reversal of what was opened. Closing takes all of the target's access to a chosen object, also what it had before this opening, and without a recipient refuses signatures it owes there.

## Related
- when the source must lose access: `hand-over-position-work.md`
