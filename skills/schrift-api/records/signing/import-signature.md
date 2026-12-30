# Import a signature made elsewhere

**Asks like:** контрагент підписав у своїй програмі і прислав p7s, загрузить чужую подпись, підключити файл підпису, немає кнопки імпорт підпису, підпис з Вчасно файлом, "імпорт готового підпису недоступний"
**In short:** A ready КЕП file is checked and recorded as a signature on a row, matched to a position or contact. Load the documents first: a signature that does not match the file is not a signature of it.
**Not this:** a scan with a wet signature -> just an attached file; signing yourself -> `sign-document.md`.

## Where
- Drag signature files into the document when creating it or into the "Деталі" block.
- Or the row button "Імпорт підпису … (файл КЕП/УЕП)".
- At any stage while the document may still be changed (stage control delays it, see below); also for your own signature made elsewhere, such as in a provider's portal.
- API: look for the operation in the OpenAPI file.

## Who can
- A holder of the right to sign documents.
- Dragging into the document needs only that right. The row button also needs the company setting "Дозволити підпис КЕП/УЕП та імпорт файлів КЕП/УЕП" (off by default), and that you may change the row (`send-for-signing.md`) or sign it yourself; it is not offered on a Вчасно counterparty row.

## Before you start
- Formats: .p7s (attached or detached), XAdES, ASiC-E, signed PDF. A trusted timestamp is required.
- A detached signature needs the exact file it signed.
- **Does not work when:** the saved document has several files and the `.p7s` are detached (the file is not inside): they are not imported - dragged, they are only added as ordinary files, and the row button refuses them. It takes a `.p7s` with the file packed inside for every file, all added together (with the row button: one per file, of one signer).
- With one file, a detached `.p7s` dragged onto the document must contain the file's full name, for example `Договір.pdf.p7s`.
- According to the help center, a ready signed PDF may fail to import onto another PDF even with the same content: load the signed PDF itself.
- With the company's stage control the button is unavailable, and dragging is refused, until the signer's stage comes; a counterparty's row is not blocked by this.
- A document with a specification in the card signature takes only a detached .p7s of the card.

## Already filled in
- The signer is proposed by the identification code in the certificate ("Оберіть посаду або контакт, відповідальний за накладання цього КЕП").

## Steps
1. Add the signed files.
2. Add the signature files or press the row button.
3. In "Імпорт КЕП" check who is chosen as signer and confirm.

## What it does not do
- A revoked certificate gives no valid signature: "Сертифікат відкликано. Імпортований підпис недійсний.".
- Without the right to sign, the signature files are attached as ordinary files and sign nothing.
- It does not sign anything on your behalf.
- It is not a reason to take the signer's key and password: do not sign with another person's key, even when they offer the password. The ready file is enough, or they sign themselves.

## What happens by itself and to others
- The row is marked signed by the chosen position or contact; a contact row may be replaced after a confirmation.
- Empty identification codes in the directories can be filled from the certificate.
- **Sends a message:** as after any signature, with automatic sending on the next rows go out at once.
- If the row was already sent, the import withdraws the signer's task.

## Limits
- The check can take up to 45 seconds; an archive up to 32 MB.
- "Підпис цього підписанта надходить через Вчасно: імпорт готового підпису недоступний.": the chosen signer has a Вчасно row. A counterparty signs in Вчасно itself. For your own signer do not drag the file: use the button "Імпорт підпису … (файл КЕП/УЕП)" on that row; it works when the row's organization is connected to Вчасно.

## Undo
- Cancel the signature on that row; who may do it and with which right -> `cancel-own-signature.md`.

## Related
- usually next: `prove-signature.md`
- usually next: `outside-signer.md` - ask the partner to sign in Schrift instead
- one file with the earlier signatures: `one-signature-file.md`
