# Hand a task to someone else

**Asks like:** передати задачу іншому виконавцю, змінити виконавця, людина у відпустці, кому віддати її задачі, переназначить задачу, поле виконавця неактивне
**In short:** Change "Виконавець" on the card; for a task in work a window about the deadline opens, and "Скасувати" there keeps the old executor.
**Not this:** all work of a position -> `../people/hand-over-position-work.md`; a temporary absence -> `../people/substitute-during-absence.md`; a new signer in a document -> `../signing/new-person-on-position.md`.

## Where
The "Виконавець" field on the task card.
API: `UpdateTask`.

## Who can
A task manager: the owner; with "Вільна постановка задач" on (the default), any position with the right "Об'єкти - Дії" that has access to the task; with it off, a position with that right that may give tasks to the owner or may edit the task (by default everybody with access to it may). An executor who is none of these cannot change the field: they refuse the task, report or ask for another deadline.

## Before you start
The field is grey when the task is closed or while a request, report or confirmation waits for an answer.

## Already filled in
The window "Встановити термін виконання", or "Зміна виконавця та терміну" for an overdue task, offers a new date.

## Steps
1. Choose the new executor.
2. Check, correct or clear the offered date and press "Підтвердити".

## What it does not do
- It moves one task only.
- In a group task the choice replaces the whole group.
- It does not change who signs or who is responsible for a document -> `../documents/change-owner.md`.
- A draft changes without the deadline window.

## What happens by itself and to others
- The new executor gets the task in work and it stands in their "Контрольні".
- While the task is active, the former executor gets a copy of the change and keeps access to the task. Sent to the wrong person who must not see it: handing over is not enough, close their access as well -> `../documents/close-access.md`, or delete the task and give it anew where "Видалити" is offered -> `cancel-or-refuse-task.md`.
- An overdue task handed over with the old deadline counts as overdue for the new executor in the current month's score: give a new date in the window, then it does not.

## Limits
A new deadline cannot be in the past.

## Undo
Choose the former executor again; check the deadline once more.

## Related
- ask before handing over: `ask-status.md`
