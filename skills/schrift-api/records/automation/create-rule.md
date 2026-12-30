# Create an automation rule and switch it on or off

**Asks like:** зробити правило щоб документи самі йшли на погодження, настроить автоматизацию по сумме договора, як увімкнути правило, правило створив а нічого не відбувається, вимкнути правило, правила гальмують
**In short:** A rule checks conditions and then acts on documents. A new or copied rule is off; switching a rule off later removes what it planned and that is not yet done, and deletes the tasks it created with the work in them.
**Not this:** the same route in every document of one kind -> `template-route.md`; stop all automation or one document -> `stop-rules.md`; old documents -> `recalculate-rules.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Правила автоматизації", tabs "Тригер документа" and "Тригер призначення", button "Правило".
- API: `CreateAutoRule`, `UpdateAutoRule`, `CopyAutoRule`, `DeleteAutoRule`, `CreateAutoRuleStep`. Through the API a rule whose first step has no conditions is not switched on without an explicit allowance.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- Say the condition and the result in words. Rules run on tasks, e-mails and folders as well as documents: narrow a rule by "Тип сутності" when it is meant for one kind.
- The positions, types, tags and templates it names exist and are active.

## Already filled in
New rule: "Неактивне", last in the list; trigger "Створення або зміна документа".

## Steps
1. Press "Правило", name it.
2. In "Тригер" keep the document trigger, or choose "Нове штатне призначення на посаду" (a new person appointed to a position); "Для яких призначень спрацьовує" narrows it, "Порахувати" shows how many documents. It cannot be active over 100.
3. Add steps: conditions -> `rule-conditions.md`, actions -> `rule-signers.md`, `rule-sends-and-assigns.md`, `rule-access.md`, `rule-changes-document.md`.
4. To test while the rule is off (a rule that is off does not react to changing or copying a document): filter the list "Документи" down to one test document and use "Перерахувати правила" with this rule only -> `recalculate-rules.md`; what it sends is sent for real. Not for a rule that creates tasks: the pass of all rules that follows may delete the task again. Try such a rule switched on, with a condition by a tag that only the test document has. The button "Перерахувати" inside the rule takes all documents.
5. Press the badge "Неактивне" to make it "Активне".

## What it does not do
- Switching on does not touch existing documents until they are changed or recalculated.

## What happens by itself and to others
- From then the rule runs in the background on documents created or changed.
- A rule belongs to the company, not to its author: it keeps working after that person leaves.
- After switching off, at the next pass over a document the rule's signing rows without a valid signature, unfinished sendings and the notes, messages, files and access it added are removed, unless another rule needs them. Signed rows stay.
- **Cannot be undone:** if the removed row was the last one still to sign and the others are signed, the document counts as fully signed and goes to registration; with "Автоматично" it gets its number without that signature. Look through documents under way before switching off.
- Tasks made by the action "Створити задачу" are deleted then too, for good, with everything done in them, finished ones included.
- **Does not work when:** the last active document-trigger rule was switched off (nothing is taken back until a document rule is active again, also after recalculating a chosen rule), the document has empty required fields, or an assignment-trigger rule made the result: then nothing is taken back, access included.
- Rows that cannot be deleted stay too: a signing row of a registered document or its row from "Розсилка та резолюції", an inter-company row, a row already passed to Вчасно or another integration.

## Limits
Names are unique. When rules make documents slow, according to the help center: merge rules with the same condition, drop access actions that change nothing, split very long rules, and recalculate in bulk outside working hours.

## Undo
Switch off with "Активне" (see above); replacing a rule by its copy -> `rule-conditions.md`. Switching on again makes the rows anew at the next pass; a deleted task is not restored, a new empty one is made.
**Cannot be undone:** deleting a rule; its results are removed at a later pass as after switching off, tasks included.

## Related
- `rule-order.md`
- `why-rule-did-not-work.md`
