# Only qualified signatures; one look of facsimile

**Asks like:** заборонити факсиміле в компанії, только КЭП для всех, зробити однакові підписи, чому зник простий підпис, гість не може підписати без ключа
**In short:** One company switch removes the picture signature for every signing row, employees and outside contacts alike: whoever has no key can no longer even approve an internal document.
**Not this:** require a key on one row only -> expand that row; which force each kind has -> `legal-force-of-signatures.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> block "Обмеження для підписів і факсиміле": "Використовувати лише КЕП/УЕП (факсиміле недоступне)".
- Same screen: "Факсиміле лише надруковане, одним шрифтом".
- API: `ListCustomerSettings`, `UpdateCustomerSettings`.

## Who can
- By default only the owner changes company settings; owner and administrator see them.

## Before you start
- List who has no КЕП/УЕП key: signers, visa and approval participants, outside contacts.

## Already filled in
- "Використовувати лише КЕП/УЕП" is off by default.

## Steps
1. Decide between the whole company and single rows. Single row of the route, not signed yet: the row icon with the hint "Натисніть, щоб вимагати КЕП/УЕП". It does nothing on an additional signature.
2. Switch the company setting on.
3. For the look only: tick the font setting and choose the font.

## What it does not do
- The key-only switch does not require **qualified** signatures: advanced ones pass. For qualified only use "Тільки КЕП" on the row, template or rule.
- The font setting does not require keys.

## What happens by itself and to others
- The simple tab disappears in signing, and a simple signature sent another way is refused; this covers signature, visa, agreement and approval rows.
- With the font setting, facsimiles that are drawn, uploaded or in another font change to the chosen font at that employee's next sign-in.

## Limits
- The row's format choices ("КЕП чи УЕП" by default, "Тільки КЕП") can be changed only before a valid signature exists on the row.

## Undo
- Switch the setting off; rows that require a key by themselves keep requiring it, and so may rows added or saved while the switch was on: check the row. A redrawn facsimile stays in the company font: each person makes their former picture again -> `own-facsimile.md`.

## Related
- usually next: `cloud-key.md` - give people keys
- usually next: `own-facsimile.md`
