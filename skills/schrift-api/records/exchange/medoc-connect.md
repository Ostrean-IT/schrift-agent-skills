# Connect M.E.Doc through ПТАХ

**Asks like:** підключити M.E.Doc до Шрифту, как обмениваться с Медком, агент ПТАХ не на зв'язку, ключ агента загубили, чому не можна обрати контрагента для ПТАХ
**In short:** A free integration that needs an agent on your computer next to API.ПТАХ. Never run M.E.Doc and API.ПТАХ for one ЄДРПОУ at once: documents get lost.
**Not this:** send one document -> `medoc-send.md`; Вчасно -> `vchasno-connect.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "ПТАХ" -> "Підключити". The tab is shown only with the right to view "Управління тарифом" (by default the owner and administrators).
- API: look for the operation in the OpenAPI file.

## Who can
Organizations: the change right "Налаштування інтеграцій" (by default the owner and administrators). Creating or revoking the agent key: both the change right "Загальні налаштування", which by default only the owner has, not an administrator, and the right "Зовнішні комунікації", which the owner role alone does not give. The card is shown only to those who may view "Загальні налаштування".

## Before you start
- Only a Ukrainian organization with ЄДРПОУ; not for an encrypted company.
- The agent's computer, according to the help center: Windows 10 or later, API.ПТАХ licensed for your ЄДРПОУ, Docker Desktop, the company seal key with its password, outbound HTTPS only. M.E.Doc is not needed on your side.
- Keep only one of M.E.Doc and API.ПТАХ receiving for the code.
- **Another way:** to keep a tax program for tax documents, according to the help center, set the split reception in the M.E.Doc cabinet setting.ezvit.com.ua: API.ПТАХ receives, the tax (СЕА) rows stay with the tax program; it applies about 15 minutes after saving. In API.ПТАХ itself switch on synchronization with the ПТАХ platform, or nothing arrives.

## Already filled in
Automatic synchronization is on. "Лише читання: не підтверджувати отримання вхідних документів" is off.

## Steps
1. "Створити ключ" and copy it at once: it is shown only once.
2. Add the organization, "Посада для прийому вхідних документів" and "Підписант за замовчуванням": the agent does not accept a company that is not added here.
3. Install the agent on the computer with API.ПТАХ (the commands are from the help center): unpack the package into a permanent folder, run `docker compose pull` and `docker compose up -d`, open its settings page, enter the key, then the company's ЄДРПОУ, seal key and password.
4. Check "На зв'язку" for the agent.
5. To choose counterparties, switch on their outside contact: `../partners/who-may-contact-outsiders.md`.

## What it does not do
The read-only mode is offered only for an already added organization whose agent supports it; its incoming documents are then signed or refused in the other system.

## What happens by itself and to others
- While the agent is offline nothing is lost: incoming documents wait in ПТАХ, outgoing ones and answers wait in a queue. According to the help center Docker Desktop starts only after somebody logs in to Windows: log in after a restart.
- "Відкликати ключ" disconnects the agent and stops the exchange.
- "Автоматично синхронізувати стан документів між Шрифтом та ПТАХ" off: incoming documents wait and are not brought into Schrift (delivery receipts still come); switching it on brings the waiting ones.
- "Видалити" of an organization stops the exchange for it: sendings still in the queue are cancelled, and incoming documents not yet brought into Schrift are lost for it: load them first.

## Limits
"Агент ПТАХ цієї організації не підтримує режим «Лише читання». Оновіть агент.": update the agent.

## Undo
A revoked key is not restored: create a new one (the same rights as for the first key) and give it to the agent. A deleted organization is added again.

## Related
- `medoc-receive.md`
- `medoc-send.md`
