# Put a document under control

**Asks like:** поставити документ на контроль, нагадати мені про договір, контроль по документу, поставить письмо на контроль, поставил на контроль но напоминание не пришло
**In short:** "Додати нагадування" on a document or chat normally creates a task for it under your control. By default the reminder has a date without a time, and then no notification comes.
**Not this:** a reminder on an existing task -> `reminders.md`; give execution of a document to somebody -> a row "До виконання" in its distribution, `../signing/resolutions.md`.

## Where
"Додати нагадування" in the menu of the document or chat.
API: `TurnOnTaskControl` works on an existing task; for a document add a plan row with `CreateDocumentPlanItem`.

## Who can
Any position with the right "Об'єкти - Дії" that has access to the document or chat.

## Before you start
The window says that "Для цього нагадування буде створена задача" and asks for its subject. If your position already gave an execution task in this document with the same subject as the document's name, the reminder is added to that task, even a closed one, and no subject is asked.

## Already filled in
The date is tomorrow without a time. "Власник" is you. "Виконавець" of the reminder is not necessarily filled: "Призначити мене" puts yourself.

## Steps
1. Enter the subject and the text, choose whom to remind.
2. Set a time if you want a signal, and save.

## What it does not do
- Without a time the document only appears in the task list on that day.
- It sends nothing to signers and changes no signing deadline.
- It is not an assignment with acceptance: to give the work to somebody, add an execution row.

## What happens by itself and to others
- The task stands in "Контрольні" of the reminder's executor and owner on the chosen day and stays until the reminder is finished or moved.
- **Opens access:** a colleague chosen as "Виконавець" or given access gets access to the task and to the document; finishing the reminder does not take it back.

## Limits
none

## Undo
"Завершити нагадування" removes it from "Контрольні"; the task and its row on the document remain.

## Related
- where documents stand: `../documents/find-documents.md`
