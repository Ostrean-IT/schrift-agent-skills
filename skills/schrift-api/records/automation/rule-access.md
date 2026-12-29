# A rule that opens or closes access, or blocks a document

**Asks like:** щоб бухгалтерія бачила всі рахунки, доступ відкривається не тим, правило забрало доступ, даю доступ вручну а він знову зникає, як заборонити відправляти поки не заповнено
**In short:** "Відкрити доступ" adds people to a document; "Скасувати доступ" takes away all access of the named positions to it and repeats this on every later pass while the step applies.
**Not this:** access to all documents of a journal -> `../registration/journal-readers.md`; one person by hand -> `../documents/open-access.md`, `../documents/close-access.md`.

## Where
- A rule step, "Дії" -> "Управління доступом" -> "Відкрити доступ" or "Скасувати доступ"; separately "Блокування документа".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- Name exactly whose access: a position, a person on a position, a formula, a group. A broad formula in "Скасувати доступ" can take access from many people in many documents at once.

## Already filled in
none

## Steps
1. Choose the action and the recipients. Letters can be opened the same way as documents, for example every incoming one from a given counterparty.
2. Set the step condition as narrow as possible.
3. Try on one document with the update icon, then recalculate the rest -> `recalculate-rules.md`.

## What it does not do
- "Скасувати доступ" concerns positions of your company only, not counterparties or their contacts.
- **Another way:** after "Скасувати доступ" the person can still see the document through another position, acting for someone, a public link, the journal of a registered document, or as the control position of an open task in it -> `../documents/who-has-access.md`.
- "Відкрити доступ" adds nothing for those who already have access, and does not open a document that forbids new access to outsiders.

## What happens by itself and to others
- **Opens access:** recipients of "Відкрити доступ" see the document and are notified. Access opened by the rule is taken back when the step stops applying, unless they have another ground. A person who only left a group keeps it until the action changes or a new member appears.
- **Cannot be undone:** "Скасувати доступ" also closes the owner's access to their own draft (by hand this is refused). When the step stops applying, access does not come back by itself, and access reopened by hand is closed again while it applies.
- Where one rule opens and another revokes access of the same position on the same document, both repeat on every pass and the lower one in the list wins each time -> `rule-order.md`.
- "Блокування документа" stops the route and hides action buttons -> `../documents/document-is-blocked.md`.
- **Does not work when:** the document is already registered, rejected or in "Групове підписання": a rule does not block it.

## Limits
While mandatory fields of the document are empty, rules add but do not remove their earlier results.

## Undo
Correct or switch off the rule, then reopen access by hand -> `../documents/open-access.md`. What a person already read or downloaded stays with them.

## Related
- `../documents/who-has-access.md`
- `stop-rules.md`
- `rule-conditions.md`
