# Seal and signature with seal

**Asks like:** як поставити печатку на документ, нужна электронная печать, підписати і поставити печатку разом, не приймає ключ печатки, печатка через Дію
**In short:** A seal is a separate row signed with the organisation's seal certificate. It always needs КЕП/УЕП: the picture and cloud keys do not work for it.
**Not this:** your personal signature -> `sign-document.md`; which of the company's legal entities signs -> `several-legal-entities.md`.

## Where
- Document -> "Процес підписання" -> add a row "Печатка".
- API: look for the operation in the OpenAPI file.

## Who can
- The person the "Печатка" row is assigned to, with the right to sign documents. Adding the row follows the rules of the signing plan (`send-for-signing.md`).

## Before you start
- You need the key file or token of the organisation's seal; its organisation code must match the organisation of the row. Note that "КЕП/УЕП завжди вимагається для печаток".
- The key type is checked: a signature key on a seal row, or a seal key on a signature row, is refused ("Зчитаний ключ містить КЕП/УЕП типу печатка. Використовуйте ключ, що містить КЕП/УЕП типу підпис" and the reverse).

## Already filled in
- "Зберегти ключ   на цьому пристрої (браузері)" is ticked for a key file; a saved signature and seal pair is offered together next time.

## Steps
1. Add the "Печатка" row and send it like any signing row.
2. On the signing panel read the seal key.
3. To put signature and seal in one go: start from your **signature** row while you also have a seal row ready to sign; with key files the panel then asks for both keys.

## What it does not do
- A seal is not a picture on the page by itself; page marks are `../files/stamps-on-pdf.md`.
- A seal row cannot be handed to "whoever signs first" as an alternative row.
- It does not replace the personal signature where both rows exist.

## What happens by itself and to others
- A signed seal counts for registration like a signature: "Щоб зареєструвати цей документ, додайте принаймні один Підпис або Печатку".

## Limits
- Cloud keys do not support seals; a key file or a token does (`hardware-token.md`).

## Undo
- "Скасувати підпис" on that row: `cancel-own-signature.md`.

## Related
- usually next: `several-legal-entities.md` - more than one organisation
- usually next: `prove-signature.md`
- signature and seal in one file: `one-signature-file.md`
