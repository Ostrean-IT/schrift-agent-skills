# Sign a document

**Asks like:** як підписати документ, подписать договор, кнопка «Підписати» пропала, чому не можу підписати, поставить подпись задним числом, "Цей співробітник уже підписав документ від імені цієї посади"
**In short:** The person whose signature row it is opens the signing panel and signs with a simple e-signature (the facsimile picture) or with a КЕП/УЕП key; the row's requirements decide which of the two is offered. The costly mistake is taking the picture for a qualified signature.
**Not this:** send it to others to sign -> `send-for-signing.md`; many documents at once -> `sign-many.md`; say no -> `refuse-to-sign.md`; which signature has which force -> `legal-force-of-signatures.md`.

## Where
- Open the document; the button "Підписати" is on your signature row (also visa, agreement and approval rows) and among the document's actions.
- Signing panel tabs: "Простий е-підпис" and "КЕП / УЕП (Сертифікат)".
- API: look for the operation in the OpenAPI file (a signature made with a key file is sent as a ready file).

## Who can
- The performer of the row, holding the right to sign documents: the role "Користувач, усі права" has it, "Користувач, усі права крім підпису" does not. The administrator role does not let you sign another person's row; signing for a position you are not assigned to is `sign-off-position.md`.

## Before you start
- **Does not work when:** (no button) the document is blocked or open read-only, your stage waits for earlier stages (the company's stage control -> `mandatory-approver.md`) or for rules, or the document is registered: then only an additional signature can be given -> `add-signer.md`.
- A picture, a key file or a cloud key needs nothing installed; a token needs an extra program -> `hardware-token.md`.
- Key files: .jks, .zs2, .sk, .pk8, .pfx, .dat; the issuer is found automatically.
- The document owner can sign their own row before sending it.
- With more than one file the sign button stays unavailable until you open every file ("Підписання стане доступним, коли ви переглянете всі файли"). Mass signing does not ask this.
- The simple tab is hidden when the row requires КЕП/УЕП or the company uses only КЕП/УЕП (`signature-policy.md`).
- КЕП/УЕП is unavailable when a signed file is over 50 MB (for a guest, files over 15 MB in total), two files have the same name, or fields of a Word file are not filled in and saved.

## Already filled in
- "Дата підпису" on the simple tab is today. It can be moved back, not forward: no earlier than your start on the position, or 3 months when that date is unknown.
- When you use a key file, "Зберегти ключ   на цьому пристрої (браузері)" is **already ticked**: untick it on a computer that other people use (`cloud-key.md`).

## Steps
1. Press "Підписати" and read the files.
2. Choose the tab. Simple: check the facsimile and the date. КЕП/УЕП: a key file, "Апаратний носій" or a cloud key, and the password.
3. Optionally "Додати коментар" (up to 500 characters) and watchers.
4. Confirm.

## What it does not do
- A simple signature creates no signature file and has no verification protocol.
- The key file and its password are not sent to Schrift: signing is done on your device, and a saved key stays in this browser.
- Signing your row does not sign the other rows of the document.

## What happens by itself and to others
- A key file once read stays ready with its password in this tab, so the next documents need no password; refresh the page before leaving the computer to others.
- Your signing task closes and the row is marked signed. When all required signatures are in, the document becomes signed and the registration step can start.
- **Opens access:** watchers added in the panel get access to the signing event.
- **Sends a message:** with automatic sending on, the next rows go out right after your signature, to a counterparty or partner too.
- If the main files were replaced while you were reading, the signature is refused: open the files again and sign.

## Limits
- A group-signing row has no single "Термін підписання": it has "Загальний термін збирання підписів" and "Термін підписання дочірніх документів" (`group-signing.md`).
- "Цей співробітник уже підписав документ від імені цієї посади. Один співробітник може підписати за посаду лише один раз.": you already have a valid signature, visa or approval for this position here, given as its holder or as acting (seals do not count). A second row of the position is for its other holder: that person signs it; if the row is extra, whoever runs the route removes it or names another signer.
- "Картка документа ще не сформована": the card is among what you sign and its text is still being prepared. Repeat in a few seconds.

## Undo
- "Скасувати підпис" has its own rights and conditions: `cancel-own-signature.md`.
- Editing the files after signing breaks signatures: `signatures-after-change.md`.

## Related
- usually next: `prove-signature.md` - when evidence is needed
- usually next: `own-facsimile.md` - to change the picture
- stuck row: `row-states-and-errors.md`
