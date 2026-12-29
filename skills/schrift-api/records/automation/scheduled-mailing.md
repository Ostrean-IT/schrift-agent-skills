# Mass mailing by schedule and unsubscribing

**Asks like:** зробити розсилку всім клієнтам, отправлять письма контрагентам по расписанию, як відписатися від листів Шрифт, чому контакт не отримує розсилку
**In short:** A company cannot run its own scheduled mass mailing in Schrift: the campaigns send Schrift's own news. Unsubscribing stops mailings only; a letter a person sends by hand still reaches the address.
**Not this:** an internal document sent to a group of employees -> `../communications/recipient-groups.md`; the text of one letter -> `letter-template.md`.

## Where
- No mailing screen in a client company: the tab "Правила розсилки" is Schrift's own.
- Unsubscribing: the link in the mailing letter, then "Відписатися"; or the account setting "Згодний отримувати повідомлення про новини та оновлення Шрифт".
- API: `ListTemplateEMailItems`, `GetTemplateEMailItem`, `CreateTemplateEMailItem`, `UpdateTemplateEMailItem`, `DeleteTemplateEMailItem`. A rule made this way sends nothing: letters go only after a campaign is started, and only Schrift has campaigns.

## Who can
Anyone may unsubscribe their own address. Running a mailing is not available to client companies.

## Before you start
For a company's own announcement decide the way: letters by hand, or an integration that sends from your own mail service.

## Already filled in
none

## Steps
1. To stop Schrift's news: open the link in the letter and press "Відписатися", or switch off the account setting.
2. To write to several contacts yourself: an ordinary letter from an e-mail template, with the contacts in "Прихована копія"; in "Одержувачі" or "Копія" each of them sees the addresses of the others.

## What it does not do
- Automation rules are not a replacement: they have no action that sends a letter to counterparties, and they do not run by calendar.
- Unsubscribing does not stop letters written by hand or notifications about your work (those -> `../communications/email-notifications.md`).
- A letter sent by hand from your own address has no unsubscribe link and still goes to an unsubscribed or disabled address.

## What happens by itself and to others
- An address that unsubscribed, or that mail servers keep rejecting, gets no more mailings.
- **Cannot be undone:** a letter that has been sent cannot be recalled from the recipient.

## Limits
none

## Undo
A switch-off made in the account setting is undone by switching it on.
**Cannot be undone:** "Відписатися" in a letter. It puts the address on the sender's unsubscribe list and switches the account setting off; switching it on again does not take the address off the list, and Schrift has no screen for that.

## Related
- `letter-template.md`
