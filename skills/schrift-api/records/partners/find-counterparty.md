# Find a counterparty in the list

**Asks like:** де список усіх наших контрагентів, не можу знайти контрагента, как найти клиента по коду, чому його немає у списку, показати тільки тих, з ким працюємо у Шрифт
**In short:** The common list is "Контрагенти". A counterparty that seems missing is often archived, filtered out, or searched with one letter only.
**Not this:** documents with that counterparty -> `../documents/find-documents.md`; who of us talks with whom -> `what-partner-sees.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Контрагенти".
- API: `ListAgents`, `GetAgent`, `ListAgentPersons`.

## Who can
Right "Контрагенти" to read; without it the menu item is hidden.

## Before you start
none

## Already filled in
The list opens with active counterparties.

## Steps
1. Type at least two characters in "Пошук"; one character searches nothing.
2. Use the tabs: "Schrift Intercompany" (the partner works in Schrift and exchanges with you), "Доступ за посиланням" (has contacts who came by guest links), "Інші контрагенти".
3. Use the card filter for code, country, contact data, date added, validation or extra fields.
4. Not there: switch "Активні" to "Архів".
5. "Додати стовпець" adds columns, for example the full name, code, country, contact data or an extra field; how many objects you share is in the card, "Об'єктів у комунікації".

## What it does not do
- The tab "Зовнішні комунікації" in your "Профіль співробітника" is a different, shorter list: only the companies and contacts that your chosen positions have already corresponded with. Do not take it for the whole directory.

## What happens by itself and to others
Nothing: searching changes nothing.

## Limits
A code is found by its first digits, not by digits from its middle.

## Undo
none

## Related
- usually next: `change-counterparty.md`
- if there are two cards: `duplicate-code.md`
