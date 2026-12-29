# Contacts of a counterparty

**Asks like:** у контрагента директор, бухгалтер і юрист, додати email контактній особі, змінився email клієнта, как деактивировать контакт, хто основний контакт, "Контакт … деактивовано"
**In short:** A contact person is a separate record inside the card. Do not overwrite the e-mail with another person's: the open guest links move with it, and the new person sees the old documents.
**Not this:** the company card itself -> `change-counterparty.md`; a link to one document -> `../documents/guest-link.md`.

## Where
- "Контрагенти" -> the card -> tab "Контакти".
- API: `CreatePerson`, `UpdatePerson`, `DeletePerson`, `CreateContact`, `UpdateContact`, `DeleteContact`. A key "for AI" is refused a change of e-mail that would hand guest access to the new address, unless irreversible actions are allowed to it.

## Who can
Right "Контрагенти" with change level. Deactivating a contact who has an open guest link also needs the role "Зовнішні комунікації", even for an administrator; without it nothing changes.

## Before you start
Contacts that came from a Schrift partner are read-only, except the personal code and country.

## Already filled in
The first active person, and the first e-mail and the first phone of an owner, become the main ones by themselves.

## Steps
1. Add the person, their position and e-mail or phone.
2. To move the main mark, tick it on another record: it cannot just be unticked.
3. A person left: add the new one as a new contact and deactivate the old one.

## What it does not do
- A warning that the e-mail is already used does not stop saving: one address may be on two contacts.
- Contacts you add are visible only to your company.

## What happens by itself and to others
- **Sends a message:** changing an e-mail notifies the old and the new address about their guest links.
- Letters from the e-mails of your active contacts are not put into spam by themselves; a colleague can still mark one as spam by hand.
- A guest who fills in their details changes the name and position of their own contact; the code and country are added only where empty. Nothing changes in the card of a counterparty that exchanges through Вчасно, ПТАХ or СЕВ ОВВ.
- **Opens access:** the new address gets what was open to the guest of the old one.
- Deactivating a person closes their guest accesses at once; for a contact from a Schrift partner it blocks new messages and sending to that person instead, while documents already shared keep updating (`stop-contact.md`). A deactivated person does not receive the documents of a guest who uses the same e-mail.

## Limits
A person can be deleted only while nothing refers to them; otherwise deactivate.
- "Контакт … деактивовано" when the person is chosen as a recipient, signer or in a template: the contact is deactivated, or this person is your employee (the text does not say so). For an employee choose their position instead; otherwise press "Активувати" or choose another contact.
- "Тип … деактивовано" when adding an e-mail or phone: the type was switched off after your page was opened (the list offers only active ones), or it was sent through the API. Refresh and choose another type, or enter your own type name.

## Undo
"Активувати" returns the contact and opens no link by itself, but after it a new event addressed to the contact (a message, a signing request) turns the old link on again and sends the letter: close their access in the document to prevent it (`../documents/close-access.md`).

## Related
- `stop-contact.md`
- `what-partner-sees.md`
