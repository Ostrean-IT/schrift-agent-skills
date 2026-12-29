# Connect Вчасно

**Asks like:** підключити Вчасно, как получать документы из Вчасно в Шрифт, вхідні з Вчасно не приходять, ключ API Вчасно не приймається, неправильний ключ інтеграції, "Для цієї організації не додано ключ інтеграції", "Вчасно відмовив в інтеграції для організації", вимкнути інтеграцію
**In short:** One connection per your organization with a ЄДРПОУ code. Automatic synchronization is off in a new connection: without it incoming documents and statuses do not come by themselves.
**Not this:** send a document -> `vchasno-send.md`; fetch old ones -> `vchasno-incoming.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з Вчасно" -> "Підключити". The card is there only if the company has a Ukrainian organization. The tab is shown only with the right to view "Управління тарифом" (by default the owner and administrators).
- API: look for the operation in the OpenAPI file.

## Who can
The change right "Налаштування інтеграцій" (by default the owner and administrators).

## Before you start
- Fill the organization's ЄДРПОУ code.
- On the Вчасно side the paid API option must be on; get the API key there.
- Keep automatic synchronization of the same Вчасно account in one system only.

## Already filled in
"Автоматично синхронізувати стан документів між Шрифтом та Вчасно" is unticked.

## Steps
1. Choose the organization and paste the "Ключ API".
2. Choose "Посада для прийому вхідних документів" and "Підписант за замовчуванням".
3. Save: the key is checked with Вчасно.
4. Before the synchronization set "Типи документів Вчасно" under "Додатково": tick "Обмінюємось" and give the "Тип у Шрифті"; empty means all.
5. Old documents not needed: run "Не оновлювати документи, що знаходяться у Вчасно на поточний момент" for each organization and wait until it ends (what it does: `vchasno-incoming.md`).
6. Only then tick the synchronization and read the window "Увімкнути автооновлення?".

## What it does not do
"Вимкнути" stops the polling and the offer to send, but a manual load, refreshing one document and sending documents already linked still work. Neither it nor deleting the settings removes documents already in Вчасно: counterparties can still sign them there, so recall those that must not be signed first (`vchasno-recall.md`).

## What happens by itself and to others
- Synchronization switches itself off after Вчасно refuses the key on two passes in a row, for example an unpaid tariff or an expired key; integration managers are notified. Temporary unavailability does not switch it off.
- If access of your company is closed, the exchange pauses.

## Limits
- **Does not work when:** some types are ticked and the document has another type or none: it is neither received nor sent. Skipped ones are not remembered: tick their type, then load them by period.
- "Вказано неправильний ключ API Вчасно…": copy the key again.
- "Для цієї організації не додано ключ інтеграції з «Вчасно». …": this organization has no saved connection (never connected, or its settings were deleted). Connect it.
- While connecting: "Інтеграцію з Вчасно не налаштовано. Додайте API-токен у налаштуваннях." - Вчасно did not accept the key, copy it again; "Термін дії токена Вчасно закінчився…" - the key expired, get a new one in Вчасно; "Доступ до Вчасно обмежено…" - the key lacks access, check its rights in Вчасно.
- While sending or loading: "Вчасно відмовив в інтеграції для організації …" ends with the reason Вчасно gave, for example an unpaid API tariff: settle that in Вчасно, the key itself may be fine. If the reason is the key or its term, get a new key in Вчасно and press "Змінити API ключ". "Помилка інтеграції з Вчасно для організації … API-токен невірний або інтеграція не налаштована…": no key, or it is wrong or expired; use "Змінити API ключ".
- Limits on the Вчасно side, the key is fine: "Перевищено дозволений обсяг документів для завантаження…" - check the tariff in the Вчасно account; "Перевищено ліміт запитів…" - repeat later.
- "Не вдалося змінити ключ API" gives no reason: open "Типи документів Вчасно" and read the text after "Відповідь Вчасно".
- "Типи документів Вчасно не збережено: кожна відмічена категорія потребує одного типу для отриманих документів, а тип Шрифта може належати лише одній категорії.": give every ticked category one "Тип у Шрифті", and keep each type, also under "Також надсилати типи", in one category only. The form marks the row: "Виберіть тип для отриманих документів" or "Цей тип уже вибрано для іншої категорії".

## Undo
"Змінити API ключ", "Вимкнути" / "Увімкнути", or delete the settings ("Видалити налаштування інтеграції?"): deleted settings do not come back, but the organization can be connected anew with its key.

## Related
- `vchasno-incoming.md`
- `../partners/who-may-contact-outsiders.md`
