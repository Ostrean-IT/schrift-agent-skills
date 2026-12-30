# Get a document signed by a counterparty

**Asks like:** відправити договір клієнту на підпис, как подписать с человеком без Шрифта, контрагент не отримав листа, посилання не відкривається, потрібен підпис другої сторони
**In short:** Add the counterparty's contact as a signer and **send** the row: only then they get a letter with a link, and only if the contact has an e-mail. An added row alone sends nothing.
**Not this:** one link for many people -> `public-signing.md`; a signature they made elsewhere -> `import-signature.md`; a partner who uses Schrift and exchanges documents -> `../partners/partner-in-schrift.md`.

## Where
- Document -> "Процес підписання" -> add a signature row for the contact -> "Надіслати на підпис" or "Автонаправлення".
- Without a Schrift company: the free public site Шрифт.Підпис -> `schrift-pidpys.md`.
- API: look for the operation in the OpenAPI file.

## Who can
- Whoever can edit the route -> `send-for-signing.md`. Sending to a contact and giving a guest link both need the role "Зовнішні комунікації" on your position, even for an administrator.

## Before you start
- The partner, an EU one too, needs no Schrift account and, according to the help center, pays nothing: they sign in the guest page that the link opens.
- Check the contact's e-mail. Without it give the guest link to that person only; they confirm an e-mail address before they can sign.
- Do not know who will sign? When choosing the signer, open the counterparty and take "Будь-який представник" ("Заповнить свої дані під час переходу"). No letter goes: send the row, then copy the link of the counterparty and pass it on -> `../documents/guest-link.md`.
- Decide before sending whether they need a key: "Тільки КЕП" or "Вимагається КЕП/УЕП" on the row; otherwise a guest may sign with the picture.

## Already filled in
- The row does not require a key unless set.

## Steps
1. Attach the final files.
2. Add the contact's row, set the signature requirement.
3. Send it.
4. Watch the row state; a signed or refused row returns to you.
5. They got nothing? Check in this order: the route really has a row with a contact person of the counterparty (changing the template or type may not add it); the row reads "Надіслано"; earlier stages are signed; the document is not blocked; the contact's e-mail is right.
6. They open the document but cannot sign and see "Дія тимчасово недоступна. Зверніться до відправника.": check whether your own company is blocked for non-payment (`../company/renewal-and-debt.md`). The text does not tell them the reason. After the payment they sign by the same link.

## What it does not do
- A guest signs or rejects only their own task; they can also write messages and add files, but cannot withdraw the task or write to people without access.
- **Do not open the contact's personal link yourself** and give it to nobody else: it acts for the contact.

## What happens by itself and to others
- **Sends a message:** the letter with the link.
- **Opens access:** the guest sees the document of the link, with what that access shows. What they downloaded or signed stays with them.

## Limits
- If the partner cannot open links, ask for a signature file made in their system and import it.
- "Ідентифікаційний код у рядку плану вже має інший активний контрагент або організація в цій країні…": the signer's counterparty has no code in its card, so the code typed in the row would be saved there, but another active counterparty or organization already has it. Correct the code in the row, or choose as signer the contact of the counterparty that has this code.
- **Not on production yet:** this text. Today a guest of a company blocked for non-payment also cannot sign by a personal link, but the refusal reads differently.

## Undo
- Recall the row: `recall-from-signing.md`. Close the guest link: deactivate it; a new event to the contact can switch access on again.

## Related
- usually next: `prove-signature.md`
- see `mandatory-approver.md`, `send-for-signing.md`
- one file with the partner's signature: `one-signature-file.md`
