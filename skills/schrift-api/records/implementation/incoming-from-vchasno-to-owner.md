# Incoming documents from Вчасно reach the right person

**Asks like:** вхідні з Вчасно падають не тому менеджеру, щоб документ з Вчасно приходив відповідальному за клієнта, підключити Вчасно для кількох організацій, один контрагент двічі
**In short:** pick the owner of an incoming document from the counterparty and its kind from the category; connect each own organization on its own.
**Not this:** connecting the exchange -> `../exchange/vchasno-connect.md`; what arrives and when -> `../exchange/vchasno-incoming.md`.

## When it fits
A company receives documents through Вчасно and wants them to go to the manager of the counterparty, not to one inbox.

## What is there already
- Incoming documents and their owner -> `../exchange/vchasno-incoming.md`.
- The owner formulas and writing a position into a field of the counterparty -> `../automation/rule-changes-document.md`.

## Ways companies took
Seen in one company: a position field on each counterparty, filled once; the owner formula reads it; a table as a fallback where one counterparty has several managers.

## Ask first
- Who owns incoming documents of a counterparty: a fixed manager, or whoever signed last.
- Which e-mails are service addresses that must not pick the owner.
- How many own organizations exchange through Вчасно: each needs its key and tariff.
- How counterparties are created today: by hand or from the exchange; one card per code.

## Order
1. Fill the responsible position on counterparties that exchange most.
2. Set the owner formula; exclude service e-mails.
3. Map categories of Вчасно to document kinds.
4. Connect each organization; load a short period; check owners.

## Went wrong
- When counterparties are typed by hand without a code, check after the first exchange that no second card appeared -> `../partners/duplicate-code.md`.
- When a rule changes the template of an incoming document, people expect the kind from the category to be lost and add rules to restore it; it stays when the rule gives the first template and names no type, and the category's type is one of the template's types -> `../exchange/vchasno-incoming.md`.

## How to see it works
A week of incoming documents lands with the expected owners and no duplicate counterparties.

## Records
- `../exchange/vchasno-incoming.md`
- `../exchange/vchasno-connect.md`
- `../partners/duplicate-code.md`
- `../partners/add-counterparty.md`
- `../automation/rule-changes-document.md`
