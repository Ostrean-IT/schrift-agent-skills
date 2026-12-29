# What happens to manual changes when rules run again

**Asks like:** прибрав погоджувача а він повертається, змінив вручну а правило перезаписало, чи залишиться мій підписант після перерахунку, не можу видалити рядок
**In short:** Rows added by hand stay, except a signing row for a person a rule also names: the rule takes it over. What a rule set (fields, parties, tags, owner, access) is set again while its step applies, and a row the rule still needs comes back or cannot be removed.
**Not this:** switch rules off for a document -> `stop-rules.md`; a signature broken by a change -> `../signing/signatures-after-change.md`.

## Where
- Document: "Деталі" -> "Додатково": update icons and the checkbox "Автоматичне використання правил автоматизації".
- API: `ProcessDocumentAutoRules`, `StopDocumentAutoRules`.

## Who can
The owner or whoever may assign tasks to the owner; the full update also needs the right "Правила автоматизації"; stopping needs "Особливі права в документах" only when "Увімкнути контроль етапів та правил" is on.

## Before you start
Find which rule made the thing you want to change: the rule journal shows it -> `why-rule-did-not-work.md`.

## Already filled in
"Оновити згідно з правилами автоматизації (якщо є відповідність)" is the soft update; it does not undo manual edits of rows, but sets card values, parties, tags, owner and closed access again.

## Steps
1. For a lasting exception, change the rule condition.
2. For this document only, untick the checkbox, then edit by hand. Recalculating one chosen rule still runs on this document. To replace a signer, add the new row before deleting the old one: once the last unsigned row is gone, a document signed by the others goes to registration.
3. To go back to what rules say, use the second icon (full update).

## What it does not do
- A signed row is never rewritten; if the rule now wants something else, a new row can appear beside it. But a signing action with "Скасовувати підписи, щоб зберегти етап" cancels signatures at later stages (`rule-signers.md`).
- A signing row added by hand for a person the rule also names is not doubled but taken over: the rule sets its signature requirements and can later remove it. The same happens to rows of a copied document. A work or information row added by hand is left alone, and the rule adds its own.
- A signer replaced by hand in a rule's row, and a stage changed there, stay only until the action is edited, its formula gives another person, or a full update; then an unsigned row is rewritten or removed and its request recalled. A stage set by the rule as "Захищений" is put back at once.
- A comment, term or priority changed by hand is not touched by ordinary updates.
- **Does not work when:** you lack "Особливі права в документах": in a rule's row the signer, stage, term and comment can be changed, but the type of signature and the КЕП requirement stay as they were, without a message; in a protected row the signer stays too.

## What happens by itself and to others
- While the document's rules are on and the company has an active document rule, the screen offers no deletion for any row a rule added: stop the rules of the document first. Through the API only a row without a stage of an active rule's "Направити документ", or one the step protects, is refused; another deleted row comes back on a later pass if the rule still needs it. A row made by an appointment rule is deleted like a manual one.
- A counterparty or tag removed by hand is added again; a subject, type, field or owner set by the rule is written back (subject and type not on a document with locked content).
- "Скасувати доступ" closes reopened access again.
- Deleted or edited items return as soon as the checkbox is ticked again, or when the document is updated, even while stopped.
- **Cannot be undone:** the full update removes unsigned rule rows and rebuilds them; a term or other setting changed by hand in them is lost. What was already sent by an action without a stage is not sent again.

## Limits
Empty mandatory fields: rules add what is missing but remove and change nothing.

## Undo
Repeat the manual edit after stopping the rules; recalled tasks are not restored.

## Related
- `recalculate-rules.md`
- `stop-rules.md`
- `rule-changes-document.md`
- `../signing/row-states-and-errors.md`
