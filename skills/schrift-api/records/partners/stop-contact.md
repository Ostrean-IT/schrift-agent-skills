# Stop contact with a company or a person

**Asks like:** припинити будь-яке спілкування з контрагентом, заблокувати партнера, как закрыть документ от клиента, відкликати доступ контактній особі, чи побачить він документи
**In short:** Three different things: close one document, block a Schrift partner for your position, or deactivate the counterparty for the whole company. None takes back what they downloaded or signed.
**Not this:** only take back an unsigned request -> `../signing/recall-from-signing.md`; spam by e-mail -> `../communications/incoming-feed.md`.

## Where
- One document: "Налаштування доступу" -> close the link or the access: `../documents/guest-link.md`, `../documents/close-access.md`.
- Block, per position: your "Профіль співробітника" -> "Зовнішні комунікації" -> "Заблокувати" / "Розблокувати" on the company or contact; the same action is in the window where recipients are chosen.
- Whole company: "Адміністрування" -> "Довідники" -> "Організаційна структура" -> organization -> "Зовнішні комунікації", or the card in "Контрагенти": `archive-or-delete-counterparty.md`.
- API: `CloseDocumentGuestAccess`, `UpdateAgent`, `UpdatePerson`.

## Who can
Blocking: the role "Зовнішні комунікації" on that position. Deactivating: right "Контрагенти"; while guest links are open, the role too, otherwise it is refused. A key "for AI" is refused both this and opening guest access unless the owner allowed irreversible actions: the person does it in the program.

## Before you start
Close a public link "for everyone" separately: nothing below closes it.

## Already filled in
"Заблокувати" and "Деактивувати" in these lists ask first, but one "do not ask again" silences both: the next deactivation happens at once.

## Steps
1. One document: deactivate the link, then close the access.
2. A Schrift partner, your own contact only: "Заблокувати".
3. Everything, for everyone: deactivate or archive the counterparty.

## What it does not do
- A block is for your position only; colleagues still communicate. It works both ways: neither you nor the blocked contact can write to the other. The partner is told it is blocked. Your note on a blocked contact says they can still be written to by e-mail, in the guest view.
- Signatures already given stay.
- Neither a block nor deactivation stops a document already shared with a Schrift partner: later changes of its card, main files and signing rows still reach their copy. **Close the access in the document as well**: `../documents/close-access.md`.
- A block closes no guest link: only deactivation does.
- Deactivating does not stop their documents arriving by Вчасно, ПТАХ or СЕВ ОВВ: a new active card appears for them.
- Deactivating the contact closes all their guest links in every document at once, and no new event opens them while the contact stays inactive.
- A link only deactivated, with the contact still active, comes back with the next event addressed to the contact.

## What happens by itself and to others
- Deactivating closes the guest accesses of the company and its persons; for a Schrift partner it also stops new messages and sending from the whole company.

## Limits
Unsigned rows already sent stay in the route and wait: neither a block nor deactivation cancels them. Recall them yourself (`../signing/recall-from-signing.md`). A guest whose contact is deactivated cannot open the link to sign; a block leaves the link open.

"Одержувач не має такого доступу" on closing a partner's access: it is already closed. Refresh the document.

## Undo
"Розблокувати" or "Активувати"; neither opens a closed link by itself, but after "Активувати" a new event addressed to the contact turns the old link on again.

## Related
- `counterparty-contacts.md`
- `../documents/public-access.md`
