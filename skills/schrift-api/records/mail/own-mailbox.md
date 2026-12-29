# Connect a mailbox to a position

**Asks like:** підключити свою пошту, підключити Gmail, отримати пошту Шрифт, мій помічник має бачити мої листи, почему нет вкладки с почтой, підключити пошту ukr.net, де взяти пароль додатка Gmail, цей email вже використовується в системі
**In short:** A mailbox is connected to a position, not to a person: its assistants and acting persons use it too. Do not connect a private mailbox.
**Not this:** the whole company -> `company-mailboxes.md`; letters do not arrive -> `receive-letters.md`.

## Where
- Click your position name at the top -> "Профіль співробітника" -> tab "Email інтеграції".
- Buttons "Підключити свій email" (your own mailbox) and "Отримати Шрифт email" (a Schrift address, no mail server needed).
- An administrator: the position card, `company-mailboxes.md`.
- API: look for the operation in the OpenAPI file.

## Who can
The tab is shown only to a position with the right "Зовнішні комунікації", and lists only positions ticked in the positions menu.

## Before you start
- For Gmail make an app password in the Google account; the ordinary account password does not work, and sign-in with Google is not offered. According to the help center, app passwords appear only after two-step verification is turned on, and the password is shown once.
- For UKR.net, according to the help center: servers imap.ukr.net and smtp.ukr.net and a separate app password from the provider.
- For your own server have the addresses and ports of both mail servers. A receive-only mailbox needs only the incoming server; for the others the outgoing server is tested on saving (not in a company with Schrift Encryption).
- "Отримати Шрифт email" is hidden in an encrypted company and when the position already has your Schrift address.

## Already filled in
The access is chosen as "Усі дії (читання, відправлення та отримання листів)", "Тільки отримання листів" or "Тільки відправлення листів".

## Steps
1. Press "Підключити свій email" and choose "Gmail" or "Інший акаунт".
2. Fill in the address, password, access and "Ім'я відправника"; tick "Видаляти листи після імпорту" only if you want the originals removed from the mailbox.
3. Tick both consent boxes and press "Підключити".

## What it does not do
- Does not bring in letters that were there before: only new ones.
- Does not offer POP3.

## What happens by itself and to others
- Colleagues who act for the position or assist it see the mailbox and can write from it.
- **Cannot be undone:** turning the company encryption on erases saved mailbox passwords (enter them again) and switches off Schrift addresses. Decrypting does not switch them on or let a new one be obtained; connected mailboxes are not read afterwards, and their outgoing mail waits until each is saved again. Saving again or connecting a new mailbox does not restore reading; ask Schrift support (`../company/encryption-add-on.md`).
- With "Видаляти листи після імпорту" the letter is removed from the outside mailbox after it is saved in Schrift.

## Limits
At most 5 own mailboxes per position, switched-off ones counted; the Schrift address is not counted. The part of a Schrift address can be changed, at least 3 characters.

"Цей email вже використовується в системі": an address can be connected only once in all of Schrift, whatever the position or company, and a switched-off mailbox still holds it. Delete it where it is connected (switching off is not enough; read "Undo" first), or connect another address.

## Undo
Switch the mailbox off or delete it.
**Cannot be undone:** "Видалити email?" removes the connection; letters waiting to be sent from that mailbox are never sent, although they can still show as sent.

## Related
- usually next: `write-letter.md`
- `mailbox-of-leaver.md`
