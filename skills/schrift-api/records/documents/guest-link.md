# Give an outside person a guest link

**Asks like:** відправити клієнту посилання на договір, що бачить контрагент по посиланню, закрити гостьове посилання, щоб контрагенти не бачили один одного, прислать ссылку на подпись, ви вже створили документ за цим посиланням
**In short:** The link has no expiry and no password: whoever opens it first gets in as this contact. It needs no Schrift account. A deactivated link comes back when a new event is addressed to a contact with an e-mail.
**Not this:** one link for everybody -> `public-access.md`; a partner who already uses Schrift -> `../partners/partner-in-schrift.md`; add a colleague -> `open-access.md`.

## Where
- "Налаштування доступу" of the document -> row of the contact or counterparty -> "Посилання": "Скопіювати" (creates the link if there is none) or "Деактивувати"; after deactivation this menu has only "Створити та скопіювати". Or the icons in the row, with hints. Link on ("Гостьове посилання активне"): "Скопіювати посилання в буфер обміну" only copies, "Деактивувати гостьове посилання" switches off. Link off ("Гостьове посилання неактивне"): "Активувати посилання та скопіювати його в буфер обміну" switches it on and copies.
- Documents only, one contact at a time; one link opens one document.
- API: `OpenDocumentGuestAccess`, `CloseDocumentGuestAccess`.

## Who can
A position with the role "Зовнішні комунікації" (the roles "Власник" and "Адміністратор" alone do not give it) and access to the document. A key "for AI" needs irreversible actions allowed by the company owner.

## Before you start
The person must already have access to the document: add them as a recipient (`open-access.md`). If it is a counterparty as a whole ("Будь-який представник" when choosing a signer or recipient) or a contact without e-mail, no letter goes: copy the link and send it yourself.

## Already filled in
The letter with the link goes by itself when an event is addressed to a contact with an e-mail who is not connected to your company through a Schrift company of their own; then nothing more is needed.

## Steps
1. Add the contact to the document.
2. Choose "Скопіювати" or "Створити та скопіювати" in "Посилання".
3. Send the link to that one person only. Do not open it yourself: the first visit needs no code.

## What it does not do
- **Opens access:** shows the card, files to sign, signatures and only the events and files opened to them. The signing rows are shown, approvals and reviews are not. Two outside contacts in one "До відома" row or one event see each other; separate rows keep them apart.
- The guest can write to participants, add files and sign or refuse, but cannot add people.
- On another device a six-digit code goes to the contact's e-mail. It works once and for 24 hours; asking again sends the same code. For a contact without e-mail anyone with the link reads; to sign or write they first confirm an e-mail by code, and from then on another device needs a code sent there.
- "Email для цього гостьового входу вже вказано або підтверджено. …" when the guest enters an e-mail: an e-mail is already saved for this contact or confirmed in another tab. The guest reloads the page and continues with that e-mail.

## What happens by itself and to others
- Deactivating stops the link at once, also on an open page; the contact stays a participant, given signatures and signing tasks stay. To take a signing task back too, first press "Відкликати" in the row and only then deactivate: the recall is itself a new event for the contact and switches the link on again.
- **Opens access:** a deactivated link comes on again by itself, with a letter, with any later event that reaches the contact: a message to them or to "Робоча група", a signature request or its recall, a new version of a file they are to sign, access (even "Без сповіщення"). Only for that contact, not for the others, and only if they have an e-mail and no company of theirs connected to yours in Schrift. For a contact without e-mail, a counterparty as a whole and "Загальний доступ" the link stays off until you switch it on by hand.
- When the link is off, the contact or their organisation is inactive, or the document is no longer open to them, the guest sees a page saying that the link is not valid or access was closed, without the reason: check these and open access again.
- A person who signs or writes by the link of a counterparty as a whole is asked for their e-mail. An active contact of this counterparty with that e-mail is used; if there is none, they enter their data and a new contact is created. This contact then takes the place of the counterparty in the document.
- Deactivating the contact closes all their links.

## Limits
To stop it for good close the person's access (`close-access.md`), not only the link.

## Undo
"Деактивувати"; the same "Посилання" turns the same address on again. What was downloaded stays with them.

## Related
- usually first: `open-access.md`
- after: `close-access.md`
- the guest moves the documents to their own company: `../partners/guest-becomes-user.md`
- instead: `../partners/what-partner-sees.md`
