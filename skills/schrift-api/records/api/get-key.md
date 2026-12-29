# Switch on the API and get a key

**Asks like:** підключити нашу CRM або 1С, створити API ключ, как подключить ERP к Шрифт, ключ видали, а не працює, немає кнопки створення ключа, чи є API на безкоштовному тарифі, ключ для підрядника, де документація API
**In short:** A key lets a program act as one position, with all its rights; whoever holds the key can use it. It is shown only once, by being copied to the clipboard.
**Not this:** an AI assistant -> `own-ai-assistant.md`; what the key sees -> `key-rights-and-visibility.md`.

## Where
- Company switch: "Акаунт компанії" -> "Інтеграції" -> "Використання зовнішніх API" (on by default). The tab is shown only to those who may also see "Управління тарифом".
- Your key: click your position name at the top -> "Профіль співробітника" -> "Мої посади" -> "Створення API ключа".
- API: `GetCurrentAssignment` shows whom a key acts for; for creating keys look for the operation in the OpenAPI file.
- For the programmer: all operations, models and error codes are at `https://api-docs.ostrean.com`, in English, with an OpenAPI file to download; it can be imported into Postman.

## Who can
- A key is made by the employee for their own assignment; an administrator cannot make one for somebody else.
- The switch is changed by those who manage company integrations ("Налаштування інтеграцій").

## Before you start
- **Does not work when:** the position is not ticked in the positions menu, the company option is off, or the role cannot change "Об'єкти - Дії": then you cannot make a key. The tariff is not an obstacle: the standard ones include the external API, Free too; but while a company is blocked for non-payment its keys are refused (422).
- A program meant to outlive people needs a separate position with its own role (not "Власник" or "Адміністратор") and a technical employee with a user seat and an e-mail address your company controls, who makes the key. History then names the integration, not a person.

## Already filled in
"Тільки для читання" and "Для ШІ" are both off and cannot be changed later.

## Steps
1. Press "Створення API ключа", fill "Назва ключа".
2. Set the marks, press "Згенерувати та скопіювати".
3. Paste the key at once into a safe place; it cannot be shown again, so a lost one is replaced by a new one.
4. Give the programmer the address `https://<company address>/api/v1/External`, the header `X-Api-Key` and the limits (`limits.md`). Hand the key over privately; a contractor needs only the key, not a login and password.
5. Make a separate key for each program: history shows them apart and one can be deleted without stopping the rest.

## What it does not do
- **Opens access:** the key is not tied to a program or person: it works from anywhere for whoever holds it.
- A key of one company does not work at another company's address, such as a test company.

## What happens by itself and to others
- The key stops when the assignment ends or is deleted. To stop it surely, delete it.
- Records made with a key are shown in history with the key's name.
- Switching "Використання зовнішніх API" off stops every key of the company except those of the encryption and ПТАХ agents, until it is switched on again ("Дозволити"); an agent's key keeps working.

## Limits
A request fails with 401 for an unknown, deleted, expired or switched-off key (and another company's address), 403 for missing position rights, or when the company now requires two-factor or КЕП from everybody (`../account/require-two-factor.md`), 422 for a tariff or key mark restriction. The 401 answer has no text and is the same for every reason: check the key, its assignment, the switch and the address one by one. Ask for the error text before naming a cause. A blocked employee's keys are refused while blocked.

## Undo
Delete the key (`revoke-key.md`).

## Related
- usually next: `create-objects.md`
- `key-rights-and-visibility.md`
