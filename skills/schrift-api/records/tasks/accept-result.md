# Report, accept or reject a result, close a task

**Asks like:** як відзвітувати про виконання, прийняти результат задачі, виконавець сам закрив задачу без мене, зробив задачу, а кнопки закрити немає, тільки звіт, хто крім мене може закрити задачу, вернуть задачу на доработку
**In short:** The executor either closes the task or sends a report that the owner accepts or rejects. While "Вільна постановка задач" is on (the default), the executor can usually close it without any acceptance.
**Not this:** the work is not needed or will not be done -> `cancel-or-refuse-task.md`; signing a document -> `../signing/sign-document.md`.

## Where
The task card and its menu: "Відзвітувати про виконання", "Прийняти результат", "Відмовити", "Закрити задачу".
API: `MarkTaskExecution`, `WithdrawTaskResult`, `AcceptTaskResult`, `RejectTaskResult`, `CloseTaskExecution`. `AcceptTaskResult` closes the task only if the request asks to close it; otherwise the task returns to work.

## Who can
- Task manager = the owner always, and with "Вільна постановка задач" on (the default) every position with the right "Об'єкти - Дії" that has access to the task, so usually the executor too. With it off: besides the owner, only a position with that right that may give tasks to the owner or may edit the task.
- Report: the executor of a task "В роботі" whose owner is another position, while no other request waits.
- Accept or return the report: a task manager. The owner has "Прийняти результат" and "Відмовити" under the report; another manager finds them in the menu of the report as "Прийняти результат виконання" and "Відхилити виконання задачі".
- Close: the owner at any time while the task is in work, also with a report or request still waiting (it closes too). Any other task manager only while no report or request waits.
- **Does not work when:** an executor who is not a task manager has no "Закрити задачу", only "Відзвітувати про виконання"; the owner then accepts or closes.
- **Another way:** while a report waits, a task manager who is not the owner has no "Закрити задачу", but accepting the report from its menu closes an ordinary task.

## Before you start
- If acceptance must be mandatory, turning "Вільна постановка задач" off is not enough: by default everybody with access to a new task may also edit it, and so close it. Choose as well "Тільки у власника" in the company setting "Право на редагування нового об'єкта системи за замовчуванням" (it acts on new objects only; both are changed with the right "Загальні налаштування", by default only the owner), and the executor must be neither allowed to give tasks to the owner nor the one who created the task.
- If acceptance is not needed, keep that setting on or make the executor the owner. It also decides who may assign to whom -> `../people/who-may-write-and-assign-tasks.md`.

## Already filled in
In the report window another "Власник" is asked for only if the present one has lost access.

## Steps
1. Executor: "Відзвітувати про виконання"; the task waits under review. Or, where it is offered, "Закрити задачу" with a final comment and, if needed, a file.
2. Owner: "Прийняти результат" closes an ordinary task at once; "Відмовити" opens "Надіслати задачу на доопрацювання" and returns it to work.

## What it does not do
- Returning a report is not refusing the task. "Відмовити" under a report ("Відхилити виконання задачі" in the menu) is pressed by the owner: the task goes back to the same executor. "Відхилити" in the menu of the task ("Відмовити" on the card) is pressed by the executor: it closes the task as refused -> `cancel-or-refuse-task.md`.
- Nothing is accepted by itself if the owner keeps silent.
- A report does not stop the deadline for the monthly score: an ordinary (not group) task accepted after its deadline counts as overdue even if the report came in time -> `../analytics/reports.md`.
- Rejection keeps the old deadline: move it yourself if needed.
- Closing does not finish reminders unless "Завершити всі нагадування" is ticked; it is off at first, and it finishes only the reminders you may finish.

## What happens by itself and to others
- Closing takes the task out of "Контрольні", except where an unfinished reminder keeps it there; unanswered reports and requests close with it.
- When the executor closes the task, the owner is told, with the final comment, and can return it to work.
- Closing takes nobody's access to the task away.
- Closing the last open signing-stage task of a document may move the document on to signed or to registration.

## Limits
One waiting report per position.

## Undo
Before the answer the executor presses "Відкликати" on the card. A closed task is returned with "Відновити роботу", by a task manager.

## Related
- one task for a group: `group-task.md`
