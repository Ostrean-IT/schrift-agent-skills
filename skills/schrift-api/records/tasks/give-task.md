# Give a task

**Asks like:** як поставити задачу співробітнику, дати доручення колезі, як створити задачу з терміном, поставить задачу сотруднику, чим високий пріоритет відрізняється від зірочки, почему мою задачу видят лишние люди
**In short:** A task has one "Виконавець" (executor), one "Власник" (owner) and, if set, a deadline. The costliest mistake is saving it with the tags and observers silently taken from your previous task.
**Not this:** a job for whoever of a group is free -> `group-task.md`; assignments that belong to a document's route -> `../signing/resolutions.md`; a to-do for yourself -> `own-tasks.md`.

## Where
"Створити" -> "Задача". "Створити копію" or "Створити пов'язану задачу" in the menu of a task open the same window with data filled in.
API: `CreateTask`; change later with `UpdateTask`. Unlike the window, an executor given there as a department or list creates a separate task for each staffed position, unless it is an alternative execution.

## Who can
A position with the right "Об'єкти - Дії". Whom you may address depends on the company's sending rules -> `../people/who-may-write-and-assign-tasks.md`.

## Before you start
Decide who accepts the result: the owner accepts it, moves the deadline and closes the task.

## Already filled in
- "Власник" is your current position.
- The status is "В роботі", or the company's own working status named "To do" if there is one: the task goes to the executor as soon as it is saved.
- In a new "Створити" -> "Задача" window, tags and the people in "Доступ до задачі" come from the last task created in the same browser; a copy carries the observers of the copied task, and "Створити пов'язану задачу" does not take them from your last task.
- **Opens access:** the people carried over in "Доступ до задачі" will see the new task, so remove the extra ones.
- "Виконавець" may be filled from the position filter chosen in the tasks section.

## Steps
1. Enter the subject (up to 100 characters) and check "Виконавець" and "Власник".
2. Set "Термін виконання" if there is one; an ordinary task may stay without it.
3. If it is urgent, mark "Високий пріоритет": everybody in the task sees it. The star ("Обрані") is your own mark, nobody else sees it.
4. Check tags and "Доступ до задачі", add description and files, save.

## What it does not do
- There is no co-executor field. If each person must do a part, create a task for each; observers only follow.
- A task linked to a document does not by itself open the document to its executor -> `../documents/open-access.md`.
- A deadline that passes does not close the task and does not move it to anyone else.

## What happens by itself and to others
- **Sends a message:** the executor receives a task saved in work.
- Observers are notified according to the mark beside each name.

## Limits
A deadline earlier than today is refused.

## Undo
Change the fields on the card, or cancel or delete the task -> `cancel-or-refuse-task.md`.

## Related
- not to send it yet: `draft-or-confirmation.md`
- split into parts: `subtasks-and-projects.md`
