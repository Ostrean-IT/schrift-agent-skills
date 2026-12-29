# Letters come into Schrift

**Asks like:** щоб листи приходили прямо у Шрифт, чому не прийшов лист, письмо не пришло в Шрифт, лист від постачальника загубився, як перевірити пошту зараз
**In short:** Letters come to a mailbox that belongs to a position: either a Schrift address or the company's own mailbox connected to Schrift. Old letters of a connected mailbox are not brought in, and a missing letter is often in the Schrift spam.
**Not this:** connecting the mailbox -> `own-mailbox.md`; mailboxes for all staff -> `company-mailboxes.md`; sending -> `write-letter.md`.

## Where
- Mail section of the web app; filter "Спам" for letters marked as spam; a set of filters can be saved in "Мої фільтри".
- "Перевірити нову пошту зараз": the refresh icon in the filters panel, shown only if the position has its own connected mailbox.
- API: `ListEMails`; a received letter is also read as a document object. For connecting a mailbox: look for the operation in the OpenAPI file.

## Who can
Working with mailboxes needs the right "Зовнішні комунікації" on the position.

## Before you start
A mailbox must be connected or a Schrift address obtained (`own-mailbox.md`). In a company that ever turned encryption on, decrypting does not restore mail intake: Schrift addresses stay off, mail sent to them is deleted, and connected mailboxes are not read (`../company/encryption-add-on.md`). If a letter is missing, check in turn: the filter "Спам"; whether the mailbox shows an error; whether the letter arrived before the mailbox was connected.

## Already filled in
none

## Steps
1. Wait for the automatic check, or press the refresh icon.
2. Look in the filter "Спам"; for a wanted letter choose "Це не спам" (see `spam.md`).
3. If the mailbox shows an error, fix it in its settings.
4. If an answer did not join its chain, link the letters by hand in the tab "Зв'язки" -> `../documents/links-between-documents.md`.

## What it does not do
- Does not load letters that were in the mailbox before it was connected.
- Does not load letters from the spam folder of the outside mail server, so they are not in the Schrift "Спам" either: look for them there; if wanted letters are often lost, change the spam filter of that server.

## What happens by itself and to others
- **Opens access:** each address in a received letter that belongs to your company opens the letter to its position: the position with that mailbox, otherwise the one whose holder signs in with that e-mail, otherwise the one where such a person is acting or a referent.
- A connected mailbox is checked about every 10 minutes if the user was active within the last hour, hourly within 12 hours, every 4 hours within a week, otherwise once a day. After errors the pause grows up to a day.
- A letter from a sender who is not a colleague, person or counterparty contact can be marked as spam by itself.
- An attachment that is refused (too large, over the tariff, unsafe or of a forbidden type) does not stop the letter: it arrives without that file and with a note in the text.
- While a company is closed (for debt or marked for deletion), incoming letters are held and appear after it is reopened.
- A sender who writes to a switched-off or unknown Schrift address gets a notice that the mailbox is inactive.

## Limits
Outside mailboxes are read by IMAP, not POP3.

## Undo
none

## Related
- usually next: `letter-to-document.md` - when the letter has to become a document
- `spam.md` - when letters of a partner go to spam
