# Mass letters and unsubscribing

**Asks like:** зробити масову розсилку клієнтам, відписатися від листів Шрифт, как разослать письмо всем контрагентам, чому адресат не отримує розсилку
**In short:** A company cannot launch its own marketing campaign to outside addresses: campaigns are run by the Schrift platform. To reach many people, send an ordinary letter to several recipients or connect your own mail service.
**Not this:** scheduled sending of documents inside a company -> `../automation/scheduled-mailing.md`; blocking unwanted senders -> `spam.md`.

## Where
- Your choice about news from Schrift: the accounts profile, "Email-повідомлення про новини та оновлення Шрифт", checkbox "Згодний отримувати повідомлення про новини та оновлення Шрифт".
- The unsubscribe link of such a letter: the page "Відписатися від листів Шрифт?".
- API: for mailing rules and unsubscribe lists look for the operation in the OpenAPI file.

## Who can
Anyone changes their own choice about Schrift news.

## Before you start
The link in a campaign letter works for an address without a Schrift account too: open it and press "Відписатися". In other letters of Schrift the link unsubscribes as soon as it is opened; if that fails, the page says "Ви не можете відписатися від електронних листів Шрифт, тому що не є користувачем Шрифт".

## Already filled in
none

## Steps
1. To stop news from Schrift, clear the checkbox or press "Відписатися" on the page.
2. To write to many people, put them into the recipients of one letter (`write-letter.md`) or send from your own mail service.

## What it does not do
- Unsubscribing does not stop letters that people send you by hand.
- A hand-sent letter has no unsubscribe link and still goes to an address that unsubscribed or bounced.

## What happens by itself and to others
An unsubscribed address gets no more campaign letters. An address whose letters bounced is left out of mailings.

## Limits
Attachments of one letter up to 100 MB.

## Undo
Ticking the checkbox again changes your choice in the profile. Campaign letters do not return after that if the unsubscription was made by a letter link: it is kept separately and no screen removes it.

## Related
- `write-letter.md`
- `../communications/email-notifications.md`
