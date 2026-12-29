# Incoming documents from Вчасно

**Asks like:** прийшов документ у Вчасно, а в Шрифт його немає, завантажити з Вчасно за минулий місяць, не той співробітник отримав вхідні, как обновить статус документа из Вчасно, видалив вхідний з Вчасно, а він знову з'явився
**In short:** With synchronization on, new documents arrive by themselves to the position set in the connection. The button that says not to update current ones marks them as processed in Вчасно itself.
**Not this:** set up the connection -> `vchasno-connect.md`; documents from M.E.Doc -> `medoc-receive.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> the Вчасно card -> "Додатково": "Завантажити документи за період з Вчасно", "Оновити документ Вчасно в Шрифт", "Синхронізувати з Вчасно документи, не оброблені в Шрифт".
- One document: the button "Оновити інформацію про документ".
- API: look for the operation in the OpenAPI file.

## Who can
Loading: "Налаштування інтеграцій". Refreshing one document: the right "Зовнішні комунікації" (the owner and administrator roles alone do not give it).

## Before you start
For one document take its "id документа у Вчасно".

## Already filled in
The incoming document gets the counterparty by ЄДРПОУ (created if missing), sender number and date, main file, type and signing rows; it goes to the connection's position.

## Steps
1. Wait a few minutes: polling is about once a minute, at most about 20 documents a minute.
2. Missing: load by period; the load runs in the background, one at a time ("Запущено процес синхронізації документів з Вчасно").
3. A long history: load it in parts, the oldest first, so that numbers follow the dates; "Отримати з Вчасно список типів документів" fills the types beforehand.
4. One document: refresh it by id.

## What it does not do
- **Do not press "Не оновлювати документи, що знаходяться у Вчасно на поточний момент"** to silence old ones without meaning it.
- **Cannot be undone:** that button marks them processed in Вчасно itself.
- **Another way:** needed ones can still be loaded later by period. Documents already linked keep updating, and according to the help center a skipped one may still arrive if it changes later.
- A signer without an e-mail is not put in the signing rows.

## What happens by itself and to others
- A document already received by another of your organizations is shared, not doubled.
- A deleted one that arrives again is created anew: deleting it in Schrift does not remove it from Вчасно.
- A document whose owner in Вчасно is your own organization arrives as outgoing.
- A problem notifies integration managers: "Документ із Вчасно не вдалося обробити".
- A rule "Змінити документ" that gives an incoming document its first template and names no type keeps the type from the category when it is one of the template's types; otherwise, and when a template is replaced or chosen by hand, the template's type applies.

## Limits
The signer position can be chosen by a rule on the Вчасно signer e-mail: `../automation/rule-changes-document.md`.

## Undo
none

## Related
- `vchasno-recall.md`
- `../partners/add-counterparty.md`
