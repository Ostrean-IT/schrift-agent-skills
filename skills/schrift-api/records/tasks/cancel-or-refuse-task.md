# Cancel, delete, refuse or resume a task

**Asks like:** як скасувати задачу, видалити помилково створену задачу, чому немає кнопки видалити, відмовитися від задачі, отменить поручение, вернуть закрытую задачу в работу
**In short:** "Скасувати" stops a task and keeps its history; "Видалити" removes a mistaken one and is offered only under strict conditions; "Відхилити" is the executor's refusal and closes the task, it does not pass it to anyone.
**Not this:** only the person is wrong -> `change-executor.md`; reject a sent report -> `accept-result.md`.

## Where
The menu of the task: "Скасувати", "Видалити", "Відхилити" (on the card and in the window it is "Відмовити"), "Відновити роботу".
API: `CancelTaskExecution`, `DeleteTask`, `RejectTaskExecution`; resume through `UpdateTask`.

## Who can
- Cancel: the owner at any time while the task is in work, also with a report or request waiting. Another task manager (who that is -> `accept-result.md`; by default nearly every colleague with access to the task) only while no report or request waits.
- Resume: the owner or another task manager.
- Delete: the owner. A super administrator acting as such can also delete an execution task that does not meet the conditions below.
- Refuse: the executor of a task "В роботі". The button is hidden when the owner may give tasks to the executor but the executor may not give tasks to the owner.

## Before you start
Delete depends on where the task lives:
- A separate task (not inside a document) of any kind except an inventory: only while nobody else has added anything to it - a message, a file, a report. After that its owner cannot delete it, also within the time limit.
- A task inside a document: only an execution task that is not part of the document's plan.

In both cases, if others already have the task, the company's time limit "Ліміт за часом, протягом якого можлива зміна та видалення багатосуб'єктних подій" must not have passed.

## Already filled in
"Відновити роботу" opens "Відновити роботу із задачею" with the task's data, but a deadline that has already passed is not filled in: saved like that, the task resumes with no deadline. If the position of the owner is inactive or vacant, your current position is put in "Власник" instead; you can choose another active one.

## Steps
1. Choose the action in the menu and add a comment where asked.
2. To resume, check the executor and set a new deadline; a new day already past is refused.

## What it does not do
- "Скасувати" inside a window only closes that window; it does not cancel the task.
- "Відмовити" under a sent report, "Відхилити виконання задачі" in the menu, is another action: the owner returns the work to the executor and the task stays open -> `accept-result.md`. The executor's refusal is "Відхилити" in the menu of the task, and it closes the task.
- Linked tasks made from this one are not cancelled with it.
- Resuming is offered for execution tasks only.
- A refused task is not reassigned: the owner resumes it with another executor.
- Cancelling does not remove the task from "Усі задачі".
- Cancelling or refusing after the deadline does not remove the overdue from the monthly score -> `../analytics/reports.md`. If the deadline no longer matters, a task manager can, before the month ends, resume the execution task with the deadline left empty and cancel it again: a task without a deadline is not counted. The executor and the owner are notified of both actions; closed months do not change.
- The owner of a cancelled task cannot be changed on its card: only in the window "Відновити роботу із задачею".

## What happens by itself and to others
A cancelled task shows "Скасовано", a refused one "Відмовлено". It leaves "Контрольні" of its participants, unless an unfinished reminder keeps it there: tick "Завершити всі нагадування" (off at first) to finish those you may finish; the others stay and still signal. They keep their access to it.

## Limits
If there is no "Видалити", use "Скасувати".

## Undo
- Cancellation and refusal: "Відновити роботу".
- **Cannot be undone:** a deleted task does not go to the trash and cannot be restored; create it again.

## Related
- report and closing: `accept-result.md`
