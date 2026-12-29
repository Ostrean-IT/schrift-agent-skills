# A task that repeats

**Asks like:** задача щотижня, повторювана задача, регулярное поручение каждый месяц, як зробити щомісячний звіт задачею автоматично
**In short:** Tasks and reminders have no repeat setting. Promising an automatic monthly task by a setting is the mistake to avoid: choose one of the replacements.
**Not this:** a regular meeting -> `../calendar/repeating-meeting.md`.

## Where
No repeat field in the task or reminder window.
API: `CreateTask`, called by your own program on the needed days.

## Who can
As for creating a task.

## Before you start
Choose by need: a signal, a new task each time, or a task tied to documents.

## Already filled in
none

## Steps
- Only a regular signal: a repeating calendar event with a reminder. It is not a task: nobody reports or closes it.
- The same work now and then: "Створити копію" in the task menu and set a new date; a deadline that has passed is not carried into the copy, so without a new one the copy has none.
- One long task checked regularly: a reminder, moved to the next date each time.
- The same task for every document of a kind: an execution row in the document template or a rule that creates a task -> `../signing/resolutions.md`.
- Without a person: your own program or AI assistant using the API.

## What it does not do
A rule acts on an event of a document, not by the calendar.

## What happens by itself and to others
The company setting "Автоматичне створення задач підтвердження цінностей" creates inventory tasks for valuables only, by period.

## Limits
none

## Undo
none

## Related
- reminders: `reminders.md`
- changing or cancelling a running calendar series: `../calendar/repeating-meeting.md`
