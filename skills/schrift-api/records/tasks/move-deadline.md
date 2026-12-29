# Move the deadline of a task

**Asks like:** як перенести термін задачі, попросити більше часу, немає кнопки перенесення терміну, чому поле терміну сіре, перенести срок поручения
**In short:** A task manager changes the deadline on the card; an executor who may not change it asks with "Запросити перенесення терміну виконання". The old deadline holds until the answer.
**Not this:** the date of a signature in a document row -> `deadline-of-sent-rows.md`; the date of a reminder -> `reminders.md`.

## Where
The "Термін виконання" field on the card, or the menu item "Запросити перенесення терміну виконання".
API: `UpdateTask`; `AskTaskDueDatePostponement`, `ConfirmTaskDueDatePostponement`, `RejectTaskDueDatePostponement`, `WithdrawTaskDueDatePostponement`. `ConfirmTaskDueDatePostponement` sent without a date leaves the task with no deadline.

## Who can
Changing the date: a task manager, that is the same people who change the executor -> `change-executor.md`. The request is offered to the executor only when the task is "В роботі", has a deadline, its owner is another position that still has access, and no other request or report waits.

## Before you start
While a request, report or confirmation waits, the field is grey: answer it first. It is grey in a closed or cancelled task as well: resume the task first -> `cancel-or-refuse-task.md`.

## Already filled in
In the answer the proposed date is taken by "Прийняти".

## Steps
1. Executor: choose a new date, later than now and different from the old one, add a comment, send.
2. Owner: "Прийняти", "Відмовити" or "Встановити інший".

## What it does not do
- The request itself changes nothing.
- A new deadline does not move the task's reminders or the deadlines of linked tasks: change each of them.

## What happens by itself and to others
- The request stands in the owner's "Контрольні".
- If the proposed date has already passed, "Прийняти" on the task card silently sets 18:00 of today or of tomorrow instead: use "Встановити інший".
- A new deadline brings a new warning message to the executor shortly before it.

## Limits
On the card a day before today is refused, by the rule and not by a fault; an hour of today that has already passed is accepted, and the task is past its deadline at once; a requested date must be later than now.

## Undo
The executor withdraws an unanswered request with "Відкликати" on the card. After an answer, change the date again or send a new request.

## Related
- deadlines counted in working time: `../company/working-time-and-deadlines.md`
