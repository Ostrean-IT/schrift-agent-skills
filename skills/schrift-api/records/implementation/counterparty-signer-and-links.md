# The right signer of a counterparty, and counterparties linked to each other

**Asks like:** підписант контрагента підставляється не той, у контрагента два підписанти - потрібен один, связать дочернюю компанию с головной, правило спрацювало на документ без контрагента
**In short:** pick one signing contact by a condition that ties the contact to the party, plus "main" or "has e-mail", and keep one result; link two counterparties by a field that refers to the counterparty list; any "field is empty" condition also needs "the party exists".
**Not this:** contacts themselves -> `../partners/counterparty-contacts.md`; outside signers in a route -> `../signing/outside-signer.md`.

## When it fits
Documents with counterparties are signed on their side, or one counterparty must be tied to another (group, branch, guarantor).

## What is there already
- Contacts of a counterparty -> `../partners/counterparty-contacts.md`.
- Signers chosen by a rule -> `../automation/rule-signers.md`.
- A field of a counterparty that holds another counterparty -> `../directories/own-fields.md`.

## Ways companies took
Seen in one company: the signing row takes the contact whose counterparty equals the party's counterparty, the main one or the one with an e-mail, with one result kept.

## Ask first
- Who signs on the counterparty's side, and is that person marked among its contacts.
- Is the link between counterparties for people to see, or for rules to use.

## Order
1. Mark the main contact with an e-mail on active counterparties.
2. Add the signing condition and keep one result.
3. Add "the number of counterparties is more than 0" next to every "party field is empty" condition.

## Went wrong
- When the main contact of a counterparty is not the one who signs, the default row goes to the wrong person; a search of contacts by conditions gives one row for the whole document only with one result kept -> `../automation/rule-signers.md`.
- When a condition "party field is empty" meets a document with no counterparty, it is true and the rule acts where nobody expected -> `../automation/rule-conditions.md`.

## How to see it works
Test documents for three counterparties each get exactly one outside signer; a document without counterparty is left alone.

## Records
- `../partners/counterparty-contacts.md`
- `../automation/rule-signers.md`
- `../automation/rule-conditions.md`
- `../signing/outside-signer.md`
