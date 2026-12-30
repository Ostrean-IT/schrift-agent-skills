# A rule that sends a document for work or creates a task

**Asks like:** щоб рахунок сам ішов бухгалтеру на виконання, автоматически создавать задачу по документу, правило відправляє на ознайомлення, чому задача з'явилась сама
**In short:** A rule can add distribution rows, send the document at once, or create a separate task. Sending at once reaches people immediately, and editing the rule does not surely take it back; a task it created is deleted for good once its step stops applying.
**Not this:** signatures -> `rule-signers.md`; only opening access -> `rule-access.md`; documents for a newly appointed person -> `rule-for-new-person.md`.

## Where
- Rule step, "Змінити", block "Дії": "Направити документ", "Створити задачу", "Запустити автонаправлення", and rows in "Розсилка та резолюції".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- Choose: a row that waits for registration, sending right away, or a separate task with its own card.

## Already filled in
"Виключати вакантні посади" is off.

## Steps
1. "Розсилка та резолюції": rows for work, information or resolution; they start at registration -> `../documents/send-after-registration.md`. To show the document's number in the task, insert the formula "Реєстраційний номер" in the row's name: it is filled at registration for rows not yet started, except in an encrypted company.
2. "Направити документ": goes at once, with no stage; the message comes from the system bot, the control of the task stays with the document owner.
3. "Створити задачу": a separate task; its "open access" mark also opens the document to the task's participants.
4. "Запустити автонаправлення": starts collecting signatures once; if stopped later, start it by hand.

## What it does not do
- A rule does not add a second row where a rule already planned the same one. A work or information row added by hand does not count: the person can get both. (A signing row added by hand is taken over -> `manual-change-and-rules.md`.)
- "Створити задачу" does not add a row to the document's route.
- After you change whom a "Направити документ" or "Створити задачу" action names, documents it has already sent get nothing for the new one; an execution or resolution naming several positions or a department is the exception and reaches the added ones. A new action does send.

## What happens by itself and to others
- **Sends a message:** recipients get the document or the task, without a person pressing anything; a recalculation does this for every old document that matches.
- A vacant position still gets the task unless excluded; it waits for whoever takes the position.
- **Cannot be undone:** when a step stops applying (conditions no longer hold, the action or rule is removed or switched off), a later pass deletes the task made by "Створити задачу" with everything done in it, finished work included. Exceptions: a task shared between companies, a document with empty required fields, results of an assignment-trigger rule; when no pass runs -> `create-rule.md`.
- Then the rule also removes its other unfinished rows and sendings; some rows already sent at once stay, and in a registered document so do its rows from "Розсилка та резолюції". Do not count on it to take back what people have seen.

## Limits
One failing action does not stop the other actions.

## Undo
Recall the row or task in the document or task -> `../signing/recall-from-signing.md`, `../tasks/cancel-or-refuse-task.md`. A message already read cannot be unread. A deleted task does not come back: if the conditions hold again, a new empty one is made.

## Related
- `rule-creates-task.md`
- `create-rule.md`
