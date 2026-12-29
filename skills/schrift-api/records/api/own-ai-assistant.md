# Connect your own AI agent by a key

**Asks like:** свой ИИ-агент в Шрифте, чи треба платити за місце для ШІ, хай ШІ почистить дублі контрагентів, щоб штучний інтелект не видалив зайвого, дати ШІ тільки читання
**In short:** An AI agent works through a key marked "Для ШІ" with exactly the rights of your position. Claude and ChatGPT can be connected without copying a key (`connect-claude-chatgpt.md`). A key that can write and has no such mark is held back from nothing irreversible, and the mark cannot be added later.
**Not this:** Claude or ChatGPT by a connector, signing by the AI -> `connect-claude-chatgpt.md`; what the AI does for you -> `ai-does-work.md`; general integration -> `get-key.md`.

## Where
- "Профіль співробітника" -> "Мої посади" -> "Створення API ключа", mark "Для ШІ".
- Owner's permission per key: "Акаунт компанії" -> "Інтеграції" -> "API ключі для ШІ" -> "Дозволити ШІ незворотні дії".

## Who can
You make a key for your own assignment; the company owner allows irreversible actions (if all owners are away for 7 days, anyone who may change "Загальні налаштування").

## Before you start
- With a hand-made key the AI tool must send web requests with the key header; an ordinary chat window cannot.
- Claude and ChatGPT connect without a key by the connector (`connect-claude-chatgpt.md`).
- No separate employee or position is needed: you make the key on your own position, and the AI takes no place in the tariff.
- The company must have the external API switched on -> `get-key.md`.
- Schrift does not supply the AI: you need your own, with its own subscription.
- **Opens access:** everything the AI reads goes to the AI provider.
- **Does not work when:** the company is encrypted: a key "Для ШІ" is refused everything, reading too, although the creation window does not say so; after decryption the same key works again. A key without the mark is not a way round: it gets the texts encrypted and the AI cannot read them.

## Already filled in
"Для ШІ" and "Тільки для читання" are off.

## Steps
1. Create the key with "Для ШІ", at first also with "Тільки для читання".
2. Copy it into the AI's secret settings, not into the chat.
3. Start with: show me before any change and wait for confirmation. For an agent in Claude Code, Codex, Cursor or GitHub Copilot in VS Code there is a ready skill on GitHub, "schrift-agent-skills"; the help center article about connecting an AI has the link.

## What it does not do
- The mark does not narrow what the AI can read.
- It does not block everything. **Signing is not blocked for a key:** the position's right to sign decides (Claude and ChatGPT sign only with their own permission). Nor are adding or changing steps and actions of a rule (even a switched-on one), creating an employee, position, department or role, or removing a document's files or links. The company's rules still act on what the AI changes.
- **Another way:** adding and changing counterparties, tags and other directory records one at a time is open too, except changing a position and, for a contact who has guest access to documents, a new e-mail or switching the contact off; deleting, merging and the batch import are refused. So an AI can correct a list, but not delete or merge duplicates until the owner allows it.

## What happens by itself and to others
- Until allowed, deletes, merging records, import, running rules and changing a rule itself, assignment and position changes, handing over a position's documents and tasks or opening them to another, closing its access, invitations, role permissions, sending e-mail, exchange through Вчасно or ПТАХ, guest access and other actions that would reach outside people or lose data are refused (422).
- Once the owner allows irreversible actions, the whole list opens for that key at once, within the rights of the position, from the next request. The owner can switch this off again.
- **Cannot be undone:** what the AI has deleted for good, merged or sent while it was allowed.
- What the AI did is in "Історія змін" under your name, with the key's name and the mark "Для ШІ" in the column "API-ключ".
- A key of an owner or administrator position gives the AI those rights.

## Limits
AI keys use at most 30 % of the company limits (`limits.md`).

## Undo
"Видалити ключ" stops it (`revoke-key.md`). The marks of a key cannot be changed: delete it and make another.

## Related
- `key-rights-and-visibility.md`
- `connect-claude-chatgpt.md`
- `ai-does-work.md`
