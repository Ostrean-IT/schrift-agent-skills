# A rule did not work

**Asks like:** правило не спрацювало, чому не додався погоджувач, на этом документе не работают правила, після зміни атрибута старий погоджувач залишився, чому зникли рядки, "Дія правила посилається на запис довідника, якого немає або який в архіві"
**In short:** Look in the document's rule journal before blaming the rule: it shows the actions that ran, what was removed and which action failed. A step whose condition did not match leaves no line, unless the rule's author wrote a text for that outcome.
**Not this:** set up a rule -> `create-rule.md`; rules fighting manual edits -> `manual-change-and-rules.md`.

## Where
- Document: "Деталі" -> "Додатково" -> "Записи щодо застосування правил автоматизації" -> "Відкрити".
- One rule: "Журнал правила"; under rules in the list "Документів з помилками налаштування: …"; filter "Лише помилки".
- API: `ListDocumentAutoRuleProcessedStepItems`, `ListAutoRuleProcessedStepItems`, `ListTroubledAutoRuleProcessedStepItems`.

## Who can
The document journal: whoever has access to the document (the line is shown when it has active rules or journal entries). The rule journal: the right "Правила автоматизації" (by default the owner, an administrator, the role "Управління довідниками").

## Before you start
Note how and when the document was made: by form, copy, exchange or API, with or without a template.

## Already filled in
none

## Steps
1. Is the rule "Активне" and within its dates, the company not stopped (banner), the document checkbox ticked?
2. Has the document changed since the rule was corrected? If not, update it -> `recalculate-rules.md`.
3. Is there a warning about empty mandatory fields? Until they are filled, rules remove and change nothing they made earlier; missing rows are still added, so this alone does not explain an absent approver.
4. No journal line of the rule: it was not run or its condition did not match. The journal names the failed step only when the step has a comment for that outcome: add comments for "matched" and "not matched" to the steps and update the document. Otherwise compare the document with "Умови". A rule that tests the template misses a document made without one; a copy keeps the template of the original.
5. An error on an action: nobody found by the formula, inactive position, empty group, locked content, missing СЕВ ОВВ connection. "Дія правила посилається на запис довідника, якого немає або який в архіві: …": the action names a deleted status, document type, tag or template, or an archived template. Choose an existing one in the action (an archived template can be made active instead), save the rule and update the document.
6. The document is registered: stages, subject, journal and blocking are closed to rules -> `rule-signers.md`, `rule-changes-document.md`. A checkbox nobody touched is empty, not off -> `rule-conditions.md`.
7. A rule with "Нове штатне призначення на посаду" runs only on appointments.

## What it does not do
A match of conditions in the journal does not mean the action succeeded. A one-time action does not send again. Comments of the step outcomes help find why a step was skipped; they may contain formulas, so the journal shows the actual value.

## What happens by itself and to others
- Rows disappearing or a document changed by the system usually mean a later pass of a rule; the journal shows the removals.
- An old approver staying after a changed value: do not rebuild the rule first. Recalculate this one document (`recalculate-rules.md`): an action whose own condition no longer holds is skipped without an error, and the unsigned row goes. An error in the journal from before 22.12.2026 may be about this old behaviour. Only when the action is in error again, correct the formula or tick "Пропускати дію, якщо отримувача не знайдено": while an action is in error, its earlier rows stay. A signed row stays anyway.
- The mark "Посаду цієї дії вказано ще в іншій дії правила…" means leave the position in one action only.

## Limits
One failed action does not stop the others. The number of documents with setting errors covers active rules only; a mark goes after the next successful pass or after the rule is saved.

## Undo
none

## Related
- `rule-conditions.md`
- `rule-order.md`
- `stop-rules.md`
