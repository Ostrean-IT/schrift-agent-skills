# A rule that starts or stops sending, rejects or deletes

**Asks like:** щоб документ сам ішов на підпис, зупинити автонаправлення за умовою, правило відхилило документ, документ сам видалився, пропали документи після нового правила
**In short:** A step can start or stop auto-sending, reject a draft or delete the object. A deleting rule acts even on signed and registered documents.
**Not this:** add signers -> `rule-signers.md`; send to someone at once -> `rule-sends-and-assigns.md`; block without rejecting -> `rule-access.md`.

## Where
- A rule step, "Дії": "Запустити автонаправлення", "Зупинити автонаправлення", "Відхилити документ", "Видалити об'єкт".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації". The action then runs as the system.

## Before you start
- Rules do not run by calendar: "delete a month after" cannot be set; a rule deletes on the first pass where its condition holds, at once. For what has already gathered, filter the list, look through it for wrongly tagged documents and delete by hand.
- For rejection or deletion: check the condition on real documents first and count how many it matches. A general recalculation runs it over old documents too, and so does any later change of an old document. To try it while the rule is off -> `create-rule.md`.

## Already filled in
none

## Steps
1. Add the action to a step with a narrow condition.
2. Save; try on one document, only then recalculate -> `recalculate-rules.md`.

## What it does not do
- "Запустити автонаправлення" is one-time: once this action has started sending and it was stopped later (for example by a refusal to sign), neither a later pass nor the full update starts it again, so start it by hand. It is skipped for deleted and archived documents; on a registered one the route cannot be started or stopped and the rule journal shows an error.
- **Does not work when:** "Відхилити документ" meets a document that is registered, already rejected, in "Групове підписання", archived or deleted: it is silently left as it is.
- "Видалити об'єкт" is refused for an inter-company document and for one shared with a person of a partner company.

## What happens by itself and to others
- Rejection closes the registration task and recalls signature requests -> `../documents/reject-document.md`.
- **Cannot be undone:** deletion removes links to other objects, withdraws signature requests, closes the registration task and deletes the document in Вчасно where Вчасно allows. A document goes to the trash and can be restored without those links and requests; the trash erases it later by itself. A task object is erased at once.
- A rejection made by a rule is not lifted when the condition stops holding.
- "Зупинити автонаправлення" acts on every pass: sending started again by hand is stopped while the step applies.
- **Sends a message:** rejecting a signed, unregistered document received through СЕВ ОВВ notifies its sender.

## Limits
While the company's automation is stopped, rules wait and then run what has gathered.

## Undo
Switch off the rule first. Restore a deleted document from the trash -> `../documents/restore-or-delete-for-good.md`. A rule that still matches may act on it again.

## Related
- `../documents/delete-document.md`
- `stop-rules.md`
- `why-rule-did-not-work.md`
