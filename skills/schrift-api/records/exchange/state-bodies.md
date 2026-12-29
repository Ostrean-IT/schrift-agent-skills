# Exchange with state bodies (СЕВ ОВВ)

**Asks like:** відправити лист у міністерство, как подключить СЭВ ОВВ, розсилка через Дію не виконується, як надіслати в держорган, прийшов документ від держоргану, "Не вдалося перевірити параметри підключення до СЕВ ОВВ"
**In short:** State exchange goes through Дія: connect your organization, then add a separate sending row in the document. Connecting alone sends nothing, and the document needs exactly one CAdES signature.
**Not this:** ordinary counterparty by Вчасно or M.E.Doc -> `vchasno-send.md`, `medoc-send.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з СЕВ ОВВ". The tab is shown only with the right to view "Управління тарифом" (by default the owner and administrators).
- In the document's route: the row under "Розсилка через Дія (СЕВ ОВВ):".
- API: look for the operation in the OpenAPI file.

## Who can
Connecting: the change right "Налаштування інтеграцій" (by default the owner and administrators); the card is there for a company with a Ukrainian organization. The sending row: "Об'єкти - Дії" to add it, "Зовнішні комунікації" to launch it by hand (the owner and administrator roles alone do not give the second).

## Before you start
- Confirmation from ДП «Дія» is needed to activate. According to the help center, join on its portal with the connection type for integration; the ID and password come from there, and after saving the status must be "Активний".
- Only an organization with a ЄДРПОУ in its card can be chosen.
- Have the organization's ЄДРПОУ, "СЕВ ОВВ ID" and "Пароль" (not shown after saving).

## Already filled in
none

## Steps
1. Connect and choose "Посада для прийому вхідних документів".
2. Sign the document: one "Підпис" by a signer of the connected organization, CAdES format.
3. Add the state sending row and choose the recipient from the СЕВ ОВВ contacts.
4. Follow the events: sent, received, registered or rejected.

## What it does not do
A counterparty signing row or a guest link is not a state exchange.

## What happens by itself and to others
- **Sends a message:** the document goes to the state body. Registering the document launches a state sending row that is waiting and whose earlier stages are done, with no separate "send" step.
- Incoming documents are not brought at once: about every 10 minutes if somebody of the company was active in Schrift in the last hour, every 12 hours if within 14 days, otherwise once a day.
- An incoming document goes to the receiving position; its sender is created as a counterparty if missing; a repeated message makes no second document.
- **Cannot be undone:** refusing a signed state document sends a notification that undoing in Schrift does not take back.

## Limits
"Розсилка СЕВ ОВВ не зможе виконатись": there is no signature, more than one signature or seal, not CAdES, or the signer's organization has no connection.

"Не вдалося перевірити параметри підключення до СЕВ ОВВ" on saving a connection: the state service refused the ID and password or did not answer in time; the text is the same. Nothing was saved. Check "СЕВ ОВВ ID" and "Пароль"; if they are right, save again later.

At most 3 connections in a company. One ЄДРПОУ or "СЕВ ОВВ ID" can be connected only once in the whole of Schrift, so one already connected in another company is refused; both refusals show only a general error.

## Undo
A sent state message cannot be recalled in Schrift. Deleting the connection ("Дію не можна скасувати") stops the exchange, not messages already sent; the organization can be connected anew with its ID and password. That is also how the password is changed: in a saved connection only the receiving position can be edited.

## Related
- `../documents/reject-document.md`
- `../partners/add-counterparty.md`
