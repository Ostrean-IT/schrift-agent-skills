# Connect Claude or ChatGPT without a key

**Asks like:** чи можна підключити ChatGPT або Claude до Шрифту, як додати конектор, чому Claude не додає файл, хай ШІ підпише документ за мене, звідки в моєму профілі ключ з назвою Claude
**In short:** You add the address of Schrift in Claude or ChatGPT and allow access for one of your positions; no key is copied. It only reads until you tick more, and anybody who uses that Claude or ChatGPT account sees Schrift with your rights.
**Not this:** your own agent or another AI by a key, what AI keys are refused -> `own-ai-assistant.md`; what to ask it to do -> `ai-does-work.md`.

## Where
- In Claude or ChatGPT; the address of the connector is `https://mcp.ostrean.com/mcp`.
- Then on the Schrift page "Підключити … до «Шрифту»?".

## Who can
You connect it to your own position. In a Team or Enterprise plan of Claude an owner of the organization adds the connector first (in Enterprise also a member whose role allows it); in a ChatGPT workspace an administrator or owner, in Enterprise and Edu also a member they allowed.

## Before you start
- A position that is not ticked in the positions menu cannot be chosen ("API-ключі доступні після вибору цієї посади в меню посад"). Tick it and connect again. If the role of the position cannot change "Об'єкти - Дії", it cannot connect either; the page then only says "Не вдалося підключити застосунок. Спробуйте ще раз."
- You need your own subscription of Claude or ChatGPT; the AI takes no place in the Schrift tariff.
- **Opens access:** what the AI reads goes to its provider, and everyone who uses the same Claude or ChatGPT account gets your position's view of Schrift. Do not connect a shared account.

## Already filled in
Both permissions, to change and to sign, are off.

## Steps
1. Claude, own plan: Customize -> Connectors -> "+ Add" -> "Add custom connector", paste the address, "Continue", "Add", "Connect"; the free plan allows one such connector. Team or Enterprise: the owner does it in Organization settings -> Connectors -> "Add" -> "Custom" -> "Web"; then each member finds it in their own connectors and presses "Connect". These screens belong to Claude and may change.
2. ChatGPT, web version only: chatgpt.com/plugins -> "+" -> "Add custom MCP server", give a name, paste the address, sign-in OAuth, "Create as a plugin", then install it. In a new chat type @ and choose it. OpenAI names the plans Business, Enterprise and Edu for this; on another plan look whether the button is there. These screens belong to ChatGPT and may change.
3. On the Schrift page give the company address, sign in, choose the position.
4. To let it write, tick "Дозволити створювати й змінювати документи, створювати задачі й надсилати повідомлення від імені цієї посади"; to let it sign, also "Дозволити підписувати від мого імені". Press "Дозволити".
5. Check in a new chat: ask what you have to do this week.
6. For Claude to attach files: Settings -> Capabilities, switch on "Use the internet while making files" and add `mcp.ostrean.com` to "Allowed websites" (in Team and Enterprise the administrator does it). ChatGPT cannot attach files from a chat.

## What it does not do
- It does not put "КЕП" or a seal, endorse, agree or approve, open guest access, send through exchange services, or delete documents, tasks and messages. Delete a wrong task or message yourself in Schrift.
- **Another way:** an agent with its own key is not held to this list, only to the rights of the position and the limits for AI keys (`own-ai-assistant.md`).
- It reads files up to 10 MB; in ChatGPT a document other than PDF up to 1 MB.

## What happens by itself and to others
- With the permission it creates tasks and draft documents, changes a document's card, deletes its files and links, changes and starts the route, opens and closes access for employees, registers, sends messages and sets reminders on tasks. It shows a preview first; the confirming button belongs to Claude or ChatGPT, and if you switched it off there, most writes go without a question.
- **Cannot be undone:** it signs with a simple electronic signature, up to 20 documents at once, after showing them and waiting for your yes, and cannot revoke a signature. Group signing, documents of exchange services and of other companies are signed only by you in Schrift.
- **Opens access:** a file it attaches is by default seen by the document's working group, including people added later; ask for "only for me" to keep an additional file to your position. A main file is seen by everyone with access to the document.
- Schrift makes a key "Для ШІ" named after the application, for example "Claude (claude.ai)"; without the permission to write it is also "Тільки для читання". If you connected nothing and see such a key, delete it.

## Limits
- "Посилання для підключення вже не діє": start again in the application. "API-ключі вимкнено у Вашій компанії або вони недоступні у Вашому тарифі": ask the company administrator.
- At most 100 writes an hour; the limits of AI keys apply (`limits.md`).
- An encrypted company cannot use it (`own-ai-assistant.md`).

## Undo
Delete the key named after the application (`revoke-key.md`), then remove the connector there. Removing only the connector leaves the key, and signing out of Schrift does not disconnect it. To change the position or the permissions, delete the key and connect again.

## Related
- `own-ai-assistant.md`
- `../signing/cancel-own-signature.md`
