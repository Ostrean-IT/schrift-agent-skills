# One task for a group: whoever is free

**Asks like:** задача на весь відділ, щоб виконав хто перший візьме, альтернативне виконання, задача на отдел одна на всех, як взяти задачу собі, новий співробітник не бачить задачу відділу, "В обраній групі немає посад", "Задачу вже виконано"
**In short:** With "Альтернативне виконання" one task is given to a group and closes for all when one member finishes it. The list of member positions is fixed when the task is given: a position added to the department later does not get it, while a new person on a member position does.
**Not this:** everyone must do their own part -> a separate task for each, `give-task.md`; any one of a group signs -> `../signing/any-one-signs.md`.

## Where
The checkbox "Альтернативне виконання" at the top of the window of a new or copied execution task; only with it the executor field accepts departments and recipient groups.
API: `CreateTask` with the alternative execution mark (without it a group executor makes a separate task for each staffed position); `TakeTask`, `ReturnTaskToGroup`, `LeaveTaskGroup`, `ReturnToTaskGroup`.

## Who can
Members take, leave and rejoin. "Повернути в групу" is for the one who took the task or a task manager.

## Before you start
The mark cannot be added to an existing task, so decide at creation.

## Already filled in
The mark is off.

## Steps
1. Tick "Альтернативне виконання", choose the group, save.
2. A member presses "Взяти собі" before starting; the card shows "Взяв собі".
3. That member closes the task or reports on it.

## What it does not do
- Until someone takes it, every member answers for it, and two can start the same work.
- A missed deadline does not return a taken task to the group.
- Do not record who took it by changing "Виконавець": that replaces the whole group.

## What happens by itself and to others
- After one member takes it, the others still see the task but cannot take it.
- A refusal ("Відмовити") by a member, while nobody else has taken the task, refuses it for the whole group; to step out alone use "Вийти з групи".
- A report instead of closing leaves the task waiting for the owner to accept; when accepting, the owner may clear "Закрити задачу" so it goes on.

## Limits
- "В обраній групі немає посад" comes when a group is given separate tasks or signing rows, one for each position (without "Альтернативне виконання"): the chosen department, organization or group has no active position with an employee. Choose another executor, or first appoint people to its positions.
- "Вийти з групи" is not available to the last member, nor while that member's report or request waits (withdraw it first).
- "Задачу вже виконано: …" with a name: that member finished the task while your page was open. Nothing is left to do, reload the page.

## Undo
"Повернути в групу" gives a taken task back; "Повернутися до участі" brings back a member who left. The members of an existing group task are changed in "Змінити задачу".

## Related
- report and acceptance: `accept-result.md`
