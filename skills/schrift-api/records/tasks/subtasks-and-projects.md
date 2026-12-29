# Split a project into tasks

**Asks like:** як зробити підзадачі, розбити проєкт на задачі, є епіки чи спринти в Schrift, подзадачи и проект в задачах, бачити всі задачі проєкту разом
**In short:** There are no subtasks or projects as such: a part is an ordinary linked task with its own executor and deadline, and a project is usually a common tag. Closing the parts does not close the first task, and closing or cancelling the first task leaves the parts open.
**Not this:** one task for a group -> `group-task.md`.

## Where
"Створити пов'язану задачу" in the menu of a task; links are shown under "Зв'язки".
API: `CreateTask`, then `AddDocumentLink` with the object identifiers of both tasks; a task inside a document is linked through its document.

## Who can
Any position with the right "Об'єкти - Дії" that has access to the task.

## Before you start
Agree on one tag per project.

## Already filled in
"Створити пов'язану задачу" does not fill in the tags and observers of your last created task: set the project tag and the observers yourself.

## Steps
1. Create the main task.
2. For each part choose "Створити пов'язану задачу" and set its executor and deadline.
3. Put the same tag on all and filter the list or "Канбан-дошка" by it; save the filter with "Зберегти як новий фільтр" and open it later from "Мої фільтри".
4. If you want the project visible in every list, begin each subject with its name in brackets: the search by that name then finds all the parts.

## What it does not do
- No total progress of the parts is counted on the main task.
- A link does not open one task to the participants of another -> `../documents/links-between-documents.md`.
- There is no separate epic or project object.

## What happens by itself and to others
Each part goes to its own executor as an ordinary task.

## Limits
none

## Undo
Links are removed where they are shown -> `../documents/links-between-documents.md`; the parts are cancelled one by one.

## Related
- tags: `../documents/tags.md`
- the board: `kanban.md`
