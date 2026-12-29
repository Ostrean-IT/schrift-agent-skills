# Ask for the status of a task

**Asks like:** як запитати стан виконання, нагадати виконавцю про задачу, виконавець мовчить, спросить как продвигается задача, где кнопка запросить статус
**In short:** "Запросити стан виконання" sends the executor a ready message asking to report; it forces no answer and changes nothing in the task.
**Not this:** a signal to yourself or a colleague on a chosen day -> `reminders.md`; a message to a signer -> `../communications/write-message.md`.

## Where
The menu of the task.
API: `AskTaskStatus`.

## Who can
In the web app the owner of a task "В роботі" whose executor is another position.

## Before you start
none

## Already filled in
The text "Прошу повідомити про стан виконання задачі". Copy recipients may be added.

## Steps
1. Choose "Запросити стан виконання", adjust the text, send.

## What it does not do
- The status and the deadline stay as they are.
- It is not repeated by itself.
- There is no built-in escalation of an overdue task to a manager or to the owner.

## What happens by itself and to others
**Sends a message:** the executor gets it in the task and answers with a message.

## Limits
Not offered for a draft or a closed task, nor while a report or request waits for an answer.

## Undo
none

## Related
- overdue tasks and what is notified: `reminders.md`
