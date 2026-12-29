# Which mark to ask for: signature, approval, visa, confirmation, review

**Asks like:** чим віза відрізняється від погодження, підпис чи затвердження, какой тип подписи выбрать для юриста, нема пункту віза, где рецензия
**In short:** The row kind says what is asked. A document becomes signed only with at least one signature, and only when every row of the route is finished: an open approval or visa holds its registration too. Approval, visa and confirmation are internal consents, review is for agreeing the text first.
**Not this:** only inform or give work -> `inform-or-execute-row.md`; a qualified key or simple signature -> `signature-policy.md`.

## Where
Web app: "Процес підписання" -> "Додати", or the kind field of a row. API: SendType in CreateDocumentPlanItem and UpdateDocumentPlanItem.

## Who can
Whoever can edit the route -> `send-for-signing.md`. Which kinds exist for the company is changed by the right "Загальні налаштування" (by default only the owner).

## Before you start
A kind missing from the menu is switched off: "Додаткові типи підписів та розсилки документа" in the company account, general settings, then "Зберегти". "Віза", "Затвердження" and "Рев'ю" are off in a new company.

## Already filled in
none

## Steps
Choose by purpose:
- "Підпис" - the official signature of an authorised person, the one the other side receives.
- "Погодження" - a check by responsible people, usually several in parallel, before the signature.
- "Віза" - an internal mark on one side of the matter (technical terms, figures).
- "Затвердження" - a manager's decision that it is ready or allowed.
- "Рев'ю" - agreeing the text before the final round -> `agree-text-first.md`.

## What it does not do
- An approval, visa or confirmation does not replace a signature: with approvals alone your own document does not become signed.
- Another company on the platform gets only the signature and seal rows of the route, not your approval, visa or confirmation rows.
- Unless the row or the company requires a key, "Погодити" is not a key signature. When one is needed from a person who already approved: add a signature outside the stages, the approval stays; a key cannot be required on such a row, so agree on it with the person -> `add-signer.md`. Deleting the approval row erases the approval.

## What happens by itself and to others
Changing the kind of a row already sent takes the task back from that signer; "Автонаправлення" stays on, so with it on the row goes out again by itself at once, and with it off send it again.

## Limits
The kind of a working automation rule's row is changed only with "Особливі права в документах"; a protected row keeps its kind until a person with that right opens the lock.

## Undo
Change the kind back and send again. A given signature stays in its row: cancel it first -> `cancel-own-signature.md`.

## Related
- company seal: `seal.md`
- where settings are: `signature-policy.md`
