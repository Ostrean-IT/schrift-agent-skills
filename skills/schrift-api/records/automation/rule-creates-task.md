# A rule that creates a task

**Asks like:** хочу щоб задача створювалась сама, поставить задачу автору документа, правило має поставити бухгалтеру задачу з терміном, задача від правила зникла
**In short:** A rule step creates a separate task on the document. If the step later stops applying to that document, the rule deletes the task, even with work already done in it.
**Not this:** send the document itself for signing, execution or information -> `rule-sends-and-assigns.md`; one task by hand -> `../tasks/give-task.md`.

## Where
- "Правила автоматизації" -> the rule -> a step -> block "Дії" -> "Створити задачу".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- Ask what "into the task" means to the person: a separate task (this action), a row in the document's route, or only access and a notice.
- Rules have no "author of the document". The closest is the formula for the object's owner, which equals the creator only until the document is handed over.

## Already filled in
"Відкрити доступ до документа учасникам задачі" is off.

## Steps
1. Set the task's name and description (formulas may be used, for example to insert the registration number), the performer, the control position and the deadline in days. With no control position the task belongs to the document's owner. Several performers get a task each; according to the help center, the same formula in both fields gives each task its own performer and its own control position.
2. Mark "Відкрити доступ до документа учасникам задачі" if the people of the task must see the document itself.
3. Save, then apply to existing documents -> `recalculate-rules.md`.

## What it does not do
- It adds no row to the document's route, so the task holds neither signing nor registration. To hold registration until the work is done use a "До виконання" row in "Процес підписання" -> `../signing/inform-or-execute-row.md`.
- Changing the performer, control position or deadline in the action does not change a task already created, also after recalculation: change that task itself.
- It creates the task once per document for this step; a later pass does not create a second one. When the document's owner changes, a task already created stays with the previous people, while access and a not yet started route row follow the new owner.
- Without the access mark, the task alone does not open the document.

## What happens by itself and to others
- **Sends a message:** the people of the task are told about it without anyone pressing anything.
- **Opens access:** with the mark, the performer (every position of a performing group), co-performers, the control position and observers get the right to see the document. Unticking the mark or changing the people later takes nothing back.
- In a document where new access is forbidden the task may stay while the document is not opened; the rule journal says so.
- **Cannot be undone:** when the step stops applying (the condition no longer holds, the action is removed), a later pass deletes the created task for good. It is kept while mandatory fields of the document are empty; results of a rule for a new appointment are never removed this way.
- **Cannot be undone:** the same deletion follows when the rule is switched off, deleted or past its dates, at the next pass while another active rule exists.

## Limits
One failed action does not stop the other actions of the step.

## Undo
Cancel the task itself -> `../tasks/cancel-or-refuse-task.md`. Access opened to its people is closed separately -> `../documents/close-access.md`.

## Related
- `create-rule.md`
- `rule-conditions.md`
- `why-rule-did-not-work.md`
