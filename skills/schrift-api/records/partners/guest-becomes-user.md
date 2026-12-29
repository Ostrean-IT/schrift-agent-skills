# A guest continues in Schrift

**Asks like:** отримали документ за посиланням, хочу перенести до себе, что за кнопка "Імпортувати об'єкти", натиснув смітник біля гостьових посилань і все зникло, продовжити у Шрифт, міграція гостьового доступу неможлива, обмін з іншою компанією не вдався, "Перейти в Шрифт Intercompany неможливо"
**In short:** Importing moves all guest documents from that sender into one of your positions and closes the guest access. The bin icon closes access at once, with no question, to everything of that sender.
**Not this:** you are the sender and the partner moves -> `partner-in-schrift.md`; a document from Вчасно or M.E.Doc -> `../exchange/vchasno-incoming.md`, `../exchange/medoc-receive.md`.

## Where
- Guest view: "Продовжити у Шрифт".
- Inside Schrift: main menu -> "Імпортувати об'єкти" -> "Імпортувати об'єкти в компанію".
- API: look for the operation in the OpenAPI file.

## Who can
A position with the role "Зовнішні комунікації"; without one the menu button is not shown.

## Before you start
- Choose the company and position: a single suitable position is already filled in, but the import waits for your button (it starts at once only when the position was chosen before you entered that company).
- A company with overdue payment or a blocked one is not offered or is refused.

## Already filled in
none

## Steps
1. "Імпортувати об'єкти".
2. Pick the company and position.
3. Start the import; confirm your e-mail by code if asked.

If "Ваш колега вже створив компанію. Мігрувати цей документ можна лише до неї." appears, press "Надіслати запит" and wait for the invitation of that company, or stay a guest. If the request is refused with "Ви не пов'язані з жодною компанією…", there is no such company to ask: import into a company of your own or ask the sender to invite you.

## What it does not do
- It takes only what the sender shared with your e-mail.
- **Do not press "Приховати гостьові посилання, надані цією компанією"** to tidy the menu.
- **Cannot be undone:** that button does not hide, it closes your guest access.

## What happens by itself and to others
- **Cannot be undone:** the documents move into the company, the guest links close, the sender sees you as a company.

## Limits
The import is refused if the sender deactivated your contact, or if your contact with them sits under another organization and the card of the chosen one is already used in their documents (or your contact's card is already a Schrift partner). What to do by the text:
- "Перейти в Шрифт Intercompany неможливо: організація, яка надіслала посилання, деактивувала ваш контакт…": nothing to fix in your own company. Ask the sender to press "Активувати" on your contact in their card, then import again; until then work by the guest link.
- "Міграція гостьового доступу на обрану вами посаду в … неможлива, … призначило це гостьове посилання організації …": ask the sender to move your contact to the card of the organization you are importing into, then import again.
- The same beginning, but "… призначило це гостьове посилання для …" and advice to turn to your colleague: that organization already works in Schrift. Ask the colleague who moved its documents to invite you there.
- "Обмін з іншою компанією не вдався. Спробуйте пізніше або зверніться до підтримки": the companies did not connect in time and nothing was moved. Repeat in a few minutes; if it comes again, write to support (`../account/ask-support.md`).

If it fails in part, the part already moved is not rolled back.

## Undo
none. After the bin icon the link comes back only from the sender's side: they open it again, or send you a new message or signing request, which turns it on and sends a letter.

## Related
- `partner-in-schrift.md`
- `../people/set-up-new-company.md`
