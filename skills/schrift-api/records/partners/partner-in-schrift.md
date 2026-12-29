# Work with a partner who uses Schrift

**Asks like:** наш партнер теж у Шрифт, як працювати з контрагентом напряму, партнер нажал "Продовжити у Шрифт", что такое Schrift Intercompany, чи бачить партнер наші правки, ми з шифруванням, а партнер без - що він отримає
**In short:** Each company keeps its own copy of the document and the two are synchronized. A guest who continues in Schrift takes everything you opened to that contact, not one document, and it cannot be reversed.
**Not this:** a partner without Schrift -> `../signing/outside-signer.md`; your own guest import -> `guest-becomes-user.md`.

## Where
- The partner presses "Продовжити у Шрифт" in the guest view.
- In your list the card gets "Schrift Intercompany".
- API: `ListDocumentInterCompanyProperties`, `UpdateDocumentInterCompanyProperties`; the move itself: look for the operation in the OpenAPI file.

## Who can
Positions with the role "Зовнішні комунікації", in organizations switched on for outside contact. The partner's contacts follow the same rule: you see only an active position with somebody on it, so a vacant one or one without the role is missing.

## Before you start
Look at what is open to that contact now: after the move all of it goes to one position that the partner chooses.

## Already filled in
Partner cards update when the partner changes its own.

## Steps
1. Send the document or the link as usual.
2. The partner continues in Schrift.
3. Keep addressing the partner's contacts; copies stay in step.

## What it does not do
- Staying a guest is allowed, nobody is forced to move.
- It does not show the partner your staff list.
- The partner's staff do not join the working group of your document: they get only what was opened to them.
- A link "for everyone" stays open as it was.

## What happens by itself and to others
- **Cannot be undone:** the guest's personal links close and the guest contact moves to the partner company's card in your list; the old card can be merged into it, unless the two have different codes.
- You can still close access to events your company gave; it does not take back downloads. If the partner has already made events of their own in the document, only the access where it is still possible closes: `../documents/close-access.md`.
- **Opens access:** an encrypted company's own agent decrypts the document and its files before sending: a partner without encryption gets and stores them unencrypted; for a partner with encryption they travel encrypted for the partner's agent, which decrypts them and encrypts them again with the partner's own keys. Your own copy stays encrypted.
- When a partner or its contact becomes available or stops, your positions with the role get "Контрагент доступний у Шрифт" / "Контрагент не доступний у Шрифт" or the same about "Контакт".
- If the partner's company is deleted, its card and contacts stay in your list as ordinary ones; updates and exchange stop.
- With an encrypted company changes wait in a queue while its encryption agent is offline.

## Limits
The move is refused if you deactivated that contact of the partner company (the guest keeps the link), or if the contact's card is another organization than the one they move into and that one's card is already used in your documents (or the contact's card is already a Schrift partner). A link given to an organization itself, not to a person, does not move when its card exchanges through СЕВ ОВВ, Вчасно or ПТАХ.

## Undo
none

## Related
- `what-partner-sees.md`
- `stop-contact.md`
- `../signing/order-and-stages.md`
