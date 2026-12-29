# Manage rules and templates from a program

**Asks like:** змінювати правила автоматизації з нашої програми, щоб ШІ налаштував шаблони, удалить правило через API, программно вести шаблоны
**In short:** A program can maintain rules, templates, properties and settings. Switching off or deleting a rule can remove open results it made at the next automation pass, and a delete is permanent.
**Not this:** the same on screen -> `../automation/create-rule.md`, `../automation/create-template.md`.

## Where
- API: `CreateAutoRule`, `UpdateAutoRule`, `DeleteAutoRule`, `CreateAutoRuleStep`, `CreateAutoRuleStepPlanItem`, `PlanAutoRuleProcessing`, `CreateTemplate`, `CopyTemplate`, `UpdateTemplate`, `DeleteTemplate`, `CreateEMailTemplate`, `UpdateCustomerSettings` and the related ones.

## Who can
The key's position needs the same rights as on screen.

## Before you start
Read the current rule or template; a rule's results on open documents are what a change can affect.

## Already filled in
A new rule is created switched off and without steps.

## Steps
1. Create the rule, then its steps, then the actions of each step.
2. Switch it on with `UpdateAutoRule`.
3. To stop a rule, switch it off rather than delete it: it can then be switched on again. Replacing it by a copy (`CopyAutoRule`) has its own order -> `../automation/rule-conditions.md`.

## What it does not do
- A new route, file or document text of a template does not reach documents already created; its fields, their conditions, a removed table type and the text of "Інструкція щодо створення документа" do -> `../automation/create-template.md`.
- The type of a template cannot change while documents of it exist.

## What happens by itself and to others
- **Cannot be undone:** `DeleteAutoRule`, step and action deletes, `DeleteTemplate` and deleting a property remove them for good.
- After a rule is switched off or deleted, the next pass over a document can remove what the rule made there and no other rule takes over (signing rows without a valid signature, sending rows, events, tasks). No pass, no removal: while no document rule is active the results stay, also after recalculating a chosen rule; they go at the next pass once a rule is active again. Results of a rule fired by an appointment stay too. Count them first.
- **Does not work when:** the key is "Для ШІ" and the owner has not allowed irreversible actions: it is refused (422) these deletes, `UpdateAutoRule` (switching on and off too), `PlanAutoRuleProcessing`, `ProcessDocumentAutoRules` and switching a property on or off. It is **not** refused adding or changing steps and actions, even of a switched-on rule: they act from the next pass.

## Limits
Company limits apply (`limits.md`).

## Undo
A switched-off rule can be switched on again; a deleted one has to be built again.

## Related
- `../automation/rule-order.md`
- `own-ai-assistant.md`
