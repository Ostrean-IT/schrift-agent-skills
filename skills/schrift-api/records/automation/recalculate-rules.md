# Apply rules to existing documents (recalculation)

**Asks like:** змінив правило а старі документи не змінились, перерахувати правила по всіх документах, пересчитать правила только по договорам, после пересчёта пропали подписанты
**In short:** A changed rule reaches an old document when something in that document next changes, or when you recalculate it. Recalculation adds what the rules now require and can remove earlier results of rules, such as unsigned rows, access and tasks.
**Not this:** switch rules off -> `stop-rules.md`; why nothing happened -> `why-rule-did-not-work.md`.

## Where
- One rule: "Перерахувати" in the rule ("Перерахувати правило?").
- All active rules: "Перерахувати все".
- Filtered documents: list "Документи" -> menu "…" -> "Перерахувати правила", one rule or all; shown only with the right below and when rules exist.
- One document: "Деталі" -> "Додатково" -> "Оновити згідно з правилами автоматизації (якщо є відповідність)", or the second icon, the full update.
- API: `PlanAutoRuleProcessing` (start a new one when `GetAutoRuleProcessingTotal` is 0); one document: `ProcessDocumentAutoRules`.

## Who can
Company-wide and list recalculation: the right "Правила автоматизації" (by default the owner, an administrator, the role "Управління довідниками"). One document: its owner or whoever may assign tasks to the owner; the full update also needs the right "Правила автоматизації".

## Before you start
- Say which results may disappear and on how many documents, and get confirmation. The list window shows the count, including documents you cannot see yourself; they are recalculated as well.
- Every action of the rule is performed, not only the one you changed, and after the chosen rule the other active rules run on those documents too.
- **Cannot be undone:** rules act on old documents too, including deletion, rejection, sending and registration numbers.

## Already filled in
The list window takes the current filters; with no rule chosen, all active rules run.

## Steps
1. Try one document first.
2. Start the recalculation; it runs in the background; the screen of the rules shows the banner "Очікує перерахунку правил автоматизації".

## What it does not do
- Running "all" skips documents whose rules are switched off.
- A change in a directory (a manager in a counterparty card, a row of your own table) does not run rules on documents: each needs its own change or a recalculation.
- Rows with a valid signature are not removed, nor are rows added by hand, except a signing row a rule has taken over -> `manual-change-and-rules.md`. In a registered document a planned signing row in a stage stays unless editing is opened.

## What happens by itself and to others
- Switching a rule off, deleting it or its dates running out: at the next pass its unsigned rows go (when it was the last active document rule, only at a pass after one is active again; recalculating a chosen rule does not remove them); signed rows stay.
- **Cannot be undone:** if a removed row was the last one still to sign, the document goes to registration, and with "Автоматично" it is numbered without that signature - if it already has another signature or a seal, or is incoming.
- A single chosen rule runs even if "Неактивне", and also on documents where rules are switched off; other documents then get a pass of all rules too. Rows and access that an "Неактивне" rule adds this way are not tied to it and stay, while a task it creates may be deleted by that pass.
- Results no longer required are removed: unsigned rows (their tasks are recalled), access the rule opened, tasks it created (deleted). Nothing is removed while mandatory fields are empty.
- Values, tags, owner and access set by rules are applied again over manual changes -> `manual-change-and-rules.md`.
- A signer action with "Скасовувати підписи, щоб зберегти етап" can cancel later signatures of a draft for good.
- **Sends a message:** new rows, tasks and access notify people. What an action without a stage already sent is not sent again.

## Limits
Greyed out while rules are still working in the background or the company's automation is stopped.

## Undo
No undo of a recalculation. Correct the rule and recalculate; recalled requests, cancelled signatures and deleted tasks do not come back.

## Related
- `stop-rules.md`
- `manual-change-and-rules.md`
- `create-rule.md`
