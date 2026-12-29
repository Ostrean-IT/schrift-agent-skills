# Reminders

**Asks like:** як поставити нагадування, нагадування не прийшло, нагадати колезі про задачу, як дізнатися про прострочену задачу, напоминание не пришло, кто получает уведомление о просрочке
**In short:** "Нагадування" brings a task back on a chosen day without touching its deadline. It gives a signal only when a time is set, and only to the reminder's "Виконавець".
**Not this:** a reminder for a document without a task -> `task-for-document.md`; a reminder of a meeting -> `../calendar/event-reminders.md`.

## Where
Task menu "Додати нагадування", "+" at "Нагадування" on the card, or the block in the creation window.
API: `TurnOnTaskControl`, `UpdateTaskControl`, `TurnOffTaskControl`, `ListTaskActiveControls`.

## Who can
Adding: any position with the right "Об'єкти - Дії" that has access to the task. Changing: the owner of the reminder ("Власник"). Finishing: the owner, or its executor if allowed to give tasks to the owner.

## Before you start
none

## Already filled in
"Власник" is you. "Виконавець" may be empty: "Призначити мене" or choose a colleague. The date is tomorrow without a time, so no notification: until a time is set the notification box is grey, with "Щоб отримати сповіщення, укажіть час."

## Steps
1. Enter the text and "Виконавець".
2. Set "Дата нагадування" and "Час нагадування", keep the notification on, save.

## What it does not do
- The reminder's owner and people given access by "Надати доступ" get no signal: make a reminder for each person.
- Marked employees or contacts only show whom it is about: the row of people above the task list then finds every task and reminder about that person. They see it only with "Відкрити відміченим співробітникам доступ до нагадування".
- A reminder is not shown as overdue and is not finished by closing the task unless chosen.

## What happens by itself and to others
- The task stands in "Контрольні" until the reminder is finished or moved, also after the task is closed.
- **Opens access:** the reminder's "Виконавець" and those given access by "Надати доступ" can see the task, and the document it belongs to - not the executor of the task, if that is another person; finishing the reminder does not take this back.
- An overdue task has a red date with the hint "Задача прострочена". Executors of an execution task get one message about 15-20 minutes before the deadline, not repeated, except for a task that came from another company; signing and resolution deadlines send none. Neither the owner nor a manager is notified.

## Limits
Any number of reminders on a task; its card lists all active ones open to you, whatever their date.

## Undo
"Завершити нагадування"; "Перенести" moves it; "Копіювати нагадування" makes a new one.

## Related
- daily list: `what-today.md`
