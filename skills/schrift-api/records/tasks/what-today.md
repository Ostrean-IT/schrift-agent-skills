# What I have to do today

**Asks like:** що мені робити сьогодні, задача зникла зі списку, чому лічильник не сходиться, де прострочені задачі, пропала задача, як знайти все що зависло на посаді
**In short:** "Задачі" with "Контрольні" shows what waits for your position. An empty or short list usually means a remembered filter, the day "Сьогодні", or another chosen position.
**Not this:** all objects that came to you -> `../communications/incoming-feed.md`.

## Where
"Задачі": "Контрольні" or "Усі задачі"; direction "Власні", "Вхідні", "Вихідні", "Доступні мені"; the date button "Сьогодні", "Усі дати", "Термін не встановлений"; "ФІЛЬТРИ" and "Обрані".
API: `ListTasks`, `ListActiveTasksByDueDates`, `CountTasksByDueDates`.

## Who can
Each position sees its own list.

## Before you start
Check the chosen position.

## Already filled in
The first time the list opens on "Усі дати"; then the browser remembers "Сьогодні" or "Усі дати". A concrete day or "Термін не встановлений" stays only while this browser tab is open: Schrift opened anew shows "Сьогодні".

## Steps
1. "Контрольні" + "Сьогодні": due today and overdue, plus what a start date, a reminder or a request puts on today.
2. For a "lost" task: "Усі задачі", "Усі дати", clear the filters.
3. Directions: "Власні" - you are executor and owner; "Вхідні" - you execute, another owns; "Вихідні" - you own, another executes; "Доступні мені" - both are others.
4. The filters also take "Високий пріоритет" and the type of task: execution, signing, resolutions, registration or valuables.

## What it does not do
- **Does not work when:** you execute another owner's task due today or overdue and want it out of "Сьогодні": moving a reminder does not help, only a new deadline does -> `move-deadline.md`. For its owner, or in a task you gave yourself, your reminder moved to a later day does take it out, as it does a task that stands there only because of the reminder.
- A day without tasks cannot be chosen in the date button.
- "Контрольні" holds no tasks you only observe, unless you have a reminder there; a draft or a closed task stays there only while an unfinished reminder keeps it.
- Reading a task does not remove it.

## What happens by itself and to others
- A task is there while it is in work and you are its executor or owner, or you have a reminder or an unanswered request. It stands on the start date if set, otherwise the deadline; a reminder on its own day; a request to you today. A task "На підтвердженні" stands with the one who confirms and the one who asked, not yet with the future executor.
- The menu counter counts "Контрольні" up to the end of today and shows 99+ above 99, so it differs from the list with "Усі дати".
- Signing tasks are here together with execution tasks.

## Limits
To find what is stuck on one position: in "Задачі" filter by it; for signatures, "Документи" with status "Підписання", signature "Направлено" and "Підписант". The latter covers signing rows only, and also finds documents where this position only sent a row "Підпис" to somebody else.

## Undo
none

## Related
- moving a date: `move-deadline.md`
- daily e-mail of control tasks: `../communications/email-notifications.md`
