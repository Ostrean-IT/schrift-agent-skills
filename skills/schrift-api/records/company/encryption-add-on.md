# Buy encryption or request Enterprise

**Asks like:** як увімкнути шифрування, щоб ніхто не бачив наші документи, купил шифрование а документы не зашифрованы, як вимкнути шифрування, что будет если сломается компьютер с ключами, чи прочитає суд або техпідтримка наші документи
**In short:** Encryption is a paid add-on; paying encrypts nothing until your own agent runs and somebody starts encryption. If the keys and every copy of them are lost, the encrypted data cannot be restored. Encryption also stops mail intake, and decrypting does not bring it back.
**Not this:** installing the agent -> `install-encryption-agent.md`; checking or moving it -> `move-or-check-encryption-agent.md`; two-factor sign-in -> `../account/require-two-factor.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Безпека" -> "Шифрування - Шрифт Encryption" (the tab is shown only to those who may see "Управління тарифом"). API: look for the operation in the OpenAPI file.

## Who can
Buying and cancelling: right to change "Управління тарифом" (by default owner and administrator). Key, starting and decrypting: right to change "Загальні налаштування" (by default only the owner).

## Before you start
- A paid plan is needed: "Щоб підключити шифрування, перейдіть на платний тариф". An individual plan is changed by request only.
- **Cannot be undone:** lose the agent and every copy of its keys, and the encrypted data cannot be restored by anybody, Schrift support included. A copy is the backup file with its password, the agent's folder, or the private key and the company key saved from an older agent version (`move-or-check-encryption-agent.md`).
- Turning encryption on erases the saved passwords of connected mailboxes: they have to be entered again (`../mail/company-mailboxes.md`).
- **Cannot be undone:** turning encryption on switches off the company mailboxes of Schrift (addresses for incoming mail), and decrypting does not switch them back on; mail sent to them while they are off is deleted. After decrypting, connected mailboxes are not read either, and their outgoing mail waits until each is saved again (saving, or connecting a new mailbox, does not restore reading). Ask Schrift support before planning a decryption.
- An AI assistant connected by a key stops reading: a key "Для ШІ" is refused until decryption, a key without the mark gets only encrypted text, and an AI that writes such text back spoils the data (`../api/own-ai-assistant.md`).
- Plan a time: while data is being encrypted or decrypted nobody can work, a waiting page is shown.

## Already filled in
none

## Steps
1. Press the purchase button under the description of the service (it shows the price), then pay.
2. Create the key and install the agent.
3. "Розпочати шифрування". The button appears after the service is paid and the key exists, and works only with the agent online and no debt.

## What it does not do
- With encryption on, data is decrypted only on your side; the security tab says even the developers of Schrift have no access to it. not verified: the help center adds that the data centre and authorities with a court order cannot read it either; ask Schrift support for a written answer. What you send to a partner company without encryption is readable there.
- Paying does not encrypt anything.
- Not everything becomes encrypted: for example, numbers, amounts, dates and yes/no values of attributes stay open.
- The free-plan switch is refused while encryption is on.

## What happens by itself and to others
- Everybody in the company waits until the process ends. Neither encryption nor decryption can be cancelled halfway: it has to finish. If the browser loses the connection ("Немає зв'язку з сервером. Пробуємо знову…"), the process goes on. If the agent drops or an error happens, it stops, and the company stays closed to work until "Відновити" is pressed with the agent back online; it continues from where it stopped.
- **Sends a message:** turning encryption on sends an urgent letter to the owners and administrators; decrypting sends none.

## Limits
Enterprise is only requested ("Відправити запит" on its card, `choose-tariff-and-pay.md`).

## Undo
"Дешифрувати" (agent online, no debt) -> "Дешифрувати дані?". Only after that "Скасувати підписку" becomes available (an individual plan has no such button, ask Schrift); encryption can be connected again later. Mailboxes do not return by themselves (above).

## Related
- next: `install-encryption-agent.md`
- own server: `own-server.md`
