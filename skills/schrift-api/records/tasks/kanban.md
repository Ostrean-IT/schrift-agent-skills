# Stages of all tasks: the board and the list

**Asks like:** канбан доска задач, бачити всі задачі по статусах, як вивантажити список задач в Excel, чому не видно виконаних на дошці, перетягнути задачу в інший стовпчик
**In short:** "Канбан-дошка" shows tasks by stage and lets you drag execution tasks. "Виконана" shows only the last 2 weeks at first, and the Excel button gives logged time, not the task list.
**Not this:** overdue and speed figures -> `../analytics/reports.md`.

## Where
"Задачі" -> "Канбан-дошка". It is not shown on a narrow phone screen: use the list there.
API: `ListTasks` with filters.

## Who can
Everyone, over the tasks open to their position; a card moves only if the matching action is allowed to them.

## Before you start
none

## Already filled in
"Показувати виконані за": 2 weeks. The gear "Налаштування" in the "Виконана" column changes it to 1, 2 or 4 weeks or "Усі". The browser remembers this and the collapsed columns.

## Steps
1. Open the board and filter by direction, type, tags or "Мої фільтри".
2. Drag a card: it does the same as the button (start, report, accept or reject, close, resume).

## What it does not do
- **Does not work when:** the task is not an execution task: signing, resolution, registration and valuables tasks are not dragged.
- A task under review goes to "Виконана" only by accepting the report.
- A deadline change is not requested by dragging.
- There is no export of the task list to Excel from this section: the button above the list opens the logged-time report.

## What happens by itself and to others
- "Виконана" holds done, cancelled and refused tasks together.
- The columns are "Чернетка", "На підтвердженні", "В роботі" and "Виконана"; inside them stand the company's own statuses, a waiting deadline request and "На розгляді". A type filter hides the columns that do not fit it.

## Limits
If a column does not accept a card, the action is not allowed to you or does not exist.

## Undo
Drag back where allowed; a closed card dragged to "В роботі" resumes the task.

## Related
- logged time: `time-spent.md`
- projects by tag: `subtasks-and-projects.md`
