# A rule that sends a document through СЕВ ОВВ

**Asks like:** щоб документи в міністерство відправлялись самі, автоматична відправка через СЕВ ОВВ, правило не відправило держоргану, помилка відправки СЕВ ОВВ
**In short:** A "Направити документ" action with a СЕВ ОВВ send type sends the document to a state body without anyone pressing send. A message that has left cannot be recalled by switching the rule off.
**Not this:** connecting and sending by hand -> `../exchange/state-bodies.md`; partners in Вчасно -> `../exchange/vchasno-send.md`.

## Where
- A rule step, "Дії" -> "Направити документ" -> a send type of СЕВ ОВВ (offered only when the company has СЕВ ОВВ).
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- The organization of the document owner needs an identification code and a СЕВ ОВВ connection: a message sent by a rule goes from that organization, not from whoever caused it.
- The recipient organization needs an identification code and must use СЕВ ОВВ.
- Signature requirements: exactly one "Підпис" in the required format, by a signer from a connected organization; approvals and visas may be added.

## Already filled in
none

## Steps
1. Add the action, choose the send type and the recipient.
2. Make the step condition require the signature, so nothing leaves unsigned.
3. Check on one document.

## What it does not do
- An action without a stage sends once: neither an ordinary nor a full recalculation sends the same message again, and after the recipient in the action is changed the new one gets nothing for documents already sent. A new action, also in a copied rule, does send again.
- It does not connect the company to СЕВ ОВВ.

## What happens by itself and to others
- **Sends a message:** the state body receives the document.
- **Cannot be undone:** recalculating a new rule or action sends every old document that matches, not only new ones -> `recalculate-rules.md`.
- **Does not work when:** the owner's organization has no code or connection: nothing is sent and the rule journal shows "Повідомлення СЕВ ОВВ не надіслано: в організації власника документа немає ідентифікаційного коду або підключення до СЕВ ОВВ."; the step tries again on the next pass.
- If a code of the sender or recipient was missing at sending, add it and send the document again.

## Limits
While the company's automation is stopped, rules and outgoing СЕВ ОВВ messages wait.

## Undo
**Cannot be undone:** switching off the rule affects only later documents; what was delivered stays with the recipient.

## Related
- `../exchange/state-bodies.md`
- `rule-signers.md`
- `why-rule-did-not-work.md`
