# Nothing is signed or sent on without a certain person

**Asks like:** не можу видалити рядок, стоїть замок, щоб без юриста не підписували, щоб ніхто не прибрав погодження головбуха, не давать подписать без согласования, чи можна зробити обов'язковим, чому директор підписав раніше юриста
**In short:** A lock keeps a row from being removed or replaced but does not hold the document until that person signs. To hold it use the company's stage control, or a blocking rule.
**Not this:** only order the rows -> `order-and-stages.md`; a blocked document -> `../documents/document-is-blocked.md`.

## Where
Lock: the lock icon on a row in the document, template or rule. Stage control: company account, "Контроль етапів підписання та правил автоматизації в документі" -> "Увімкнути контроль етапів та правил". Blocking: an automation rule. API: IsProtected in UpdateDocumentPlanItem.

## Who can
Lock in a document: a position with "Особливі права в документах" (by default owner and administrator); they can also open the lock (needed before changing the signer or the kind) or delete the locked row. A locked row put by an automation rule is not deleted by anybody, this right included, while rules work in the document. In templates and rules: who edits them. Stage control: the right to change "Загальні налаштування", by default only the company owner.

## Before you start
Stage control is off in a new company.

## Already filled in
none

## Steps
1. Put the mandatory person in an earlier stage.
2. Switch on stage control.
3. Lock the row in the template or rule.

## What it does not do
- The lock does not stop others from signing first, nor stop sending, refusing or recalling.
- **Does not work when:** stage control and "Автонаправлення" are both off: the order of stages then only shows, and anyone who may send rows can send a later one first.
- Without the right above, a locked row cannot be deleted (nor, in web, moved to another stage), and its signer, kind and signature requirements cannot be changed; its subject, comment and deadline still can (not in a row a rule put); the web greys priority in every locked row.
- Without the right the API ignores a change of the lock with no error: read the row again.

## What happens by itself and to others
- With stage control a later stage is not sent or signed until the earlier ones are done.
- With stage control the system also recalls rows already sent that now stand after an unfinished one (company automation must be running).

## Limits
A document counts as signed, and can be registered, only when every row of the route is finished, approvals, visas, reviews and "До виконання" tasks in it included, and there is a signature. A "До виконання" row is finished with any outcome of its task, cancellation too -> `inform-or-execute-row.md`. So an open approval holds the registration, but not the signatures of others; if its row is deleted, nothing waits for that person any more (the lock prevents this).

## Undo
A position with the right opens the lock, then changes the row; the company owner can switch the control off.

## Related
- every document of a kind: `../automation/template-route.md`
