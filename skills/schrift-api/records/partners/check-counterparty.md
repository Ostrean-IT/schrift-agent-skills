# Check counterparties; refuse unchecked ones

**Asks like:** не підписувати нічого з неперевіреною компанією, як позначити контрагента перевіреним, что значит "Не валідований", перевірка контрагента до певної дати, чому немає "Валідувати"
**In short:** "Валідувати" is a mark with a term. With the function on, the web app does not let you choose an unchecked counterparty in a signing route or a sending window; anything more needs an automation rule.
**Not this:** documents with missing data -> `incomplete-counterparty-data.md`.

## Where
- "Контрагенти" -> the card -> menu "…" -> "Валідувати", "Скасувати валідацію", "Змінити дату валідації".
- The function is switched on in "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> "Використовувати функцію валідації контрагентів" (off by default, changed by the owner).
- API: validation fields of `CreateAgent` and `UpdateAgent`.

## Who can
Rights "Контрагенти" and "Валідація контрагентів", both with change level. By default only the owner has the second one.

## Before you start
No menu item: the function is off or the validation right is missing.

## Already filled in
The window starts with "Необмежений термін валідації" ticked. Untick it to set "Валідувати по"; the default date comes from the company setting, the earliest is tomorrow.

## Steps
1. Switch the function on once.
2. Check the company outside Schrift or in the registry.
3. "Валідувати" and choose the term.
4. To enforce: a rule with the condition that the counterparty's "Валідований" is "Ні" and an action such as a block, an approval or a security step: `../automation/rule-conditions.md`.

## What it does not do
- Schrift does not check the company itself.
- The mark does not stop a signing row already filled: without a rule it is sent and signed as usual, also after the term ends or "Скасувати валідацію".
- To stop a document itself, not only the choice in the window, use a rule.

## What happens by itself and to others
After the date the card shows "Не валідований" again and rules treat it so.

## Limits
Rules look at the counterparties in "Сторони" of the document: `../documents/fill-parties.md`.

## Undo
"Скасувати валідацію". A block already set by a rule: `../documents/document-is-blocked.md`.

## Related
- `change-counterparty.md`
- `../automation/create-rule.md`
