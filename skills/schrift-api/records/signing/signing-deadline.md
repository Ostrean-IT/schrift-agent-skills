# The deadline of a signature and a late signer

**Asks like:** поставити термін підписання, директор не підписує вже тиждень, щоб після 5 числа вже не міг підписати, просрочил подпись что делать, чи прийде нагадування
**In short:** A row has a deadline; by itself it neither stops signing nor reminds. Only "Відкликати з підписання після закінчення терміну" takes the request away afterwards.
**Not this:** a task's deadline -> `../tasks/move-deadline.md`; deadline of rows already sent -> `../tasks/deadline-of-sent-rows.md`.

## Where
Web app: "Процес підписання", open the row: "Термін підписання" (date and time, or days counted from sending). API: UpdateDocumentPlanItem (DueDay or DueDate, WithdrawOnExpire, Priority).

## Who can
Whoever can edit the route, while the row is not signed and the document not registered -> `send-for-signing.md`.

## Before you start
Set it before sending: the task keeps the date it got when sent. To change a sent one: "Відкликати", set the term, send again.

## Already filled in
A row added on screen gets the company default at once (48 hours unless changed), from "Термін виконання задач підписання та реєстрації документів, передачі та списання цінностей". Changing the setting later leaves added rows alone. A template row has no deadline field. Group and joint signing rows get no default. Registration and valuables hand-over tasks always take the company default, even when another term was entered.

## Steps
1. Enter the date or days. Less than a day is a fraction: 0.2 is about 5 hours, 0.4 about 10 (when terms are counted in working time - a part of a working day).
2. Optionally tick "Відкликати з підписання після закінчення терміну" (after a date or days appear; not in templates) or "Високий пріоритет".

## What it does not do
- No reminder and no notification comes from a signing deadline alone -> `../tasks/reminders.md`.
- Without the checkbox the signer can still sign late.
- "Високий пріоритет" changes neither deadline nor order.

## What happens by itself and to others
- With the checkbox: the unsigned request is withdrawn, the signer can no longer sign, and "Автонаправлення" switches off.
- "Сплив термін" marks a row with a passed exact date for those who may change it. "Чекає підпису" and "Термін минув" in the feed are about the viewer's own signature only.
- The send button after a passed deadline first sets a new default one; with the checkbox there is no button, enter a date or untick.

## Limits
The checkbox is greyed for a protected row, or a row where КЕП was required by import, exchange or API.

## Undo
Change the date and send again.

## Related
- `mandatory-approver.md`
