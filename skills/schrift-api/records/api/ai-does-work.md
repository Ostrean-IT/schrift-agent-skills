# Let the AI check and prepare work

**Asks like:** щоб ШІ стежив за дедлайнами, пусть ИИ готовит поручения, щоранку звіт про прострочене, ШІ нагадує виконавцям
**In short:** An AI with a key, or Claude or ChatGPT connected without copying a key, can watch deadlines, prepare reports and draft tasks for you to check. Reading is enough to look; writing needs a separate permission.
**Not this:** connecting your own agent -> `own-ai-assistant.md`; connecting Claude or ChatGPT -> `connect-claude-chatgpt.md`.

## Where
- The task is given to the AI tool, connected as in `own-ai-assistant.md` or `connect-claude-chatgpt.md`.
- API: documents, tasks and events reading; messages and notes (`post-messages.md`).

## Who can
The AI sees what the position of its key sees; more if a role of that position has "Super Admin API" or "API лише ActAs (читання очима посад)" (`key-rights-and-visibility.md`).

## Before you start
Make the key "Для ШІ"; for checking only, also "Тільки для читання".

## Already filled in
none

## Steps
1. Control of assignments: ask it to find stalled or near-deadline ones; read-only is enough.
2. Reports: a morning briefing, a weekly report, a settings check.
3. Reminders to executors in the task feed: needs a key without "Тільки для читання".
4. Triage of incoming documents: it reads them and prepares tasks for you to check.

## What it does not do
- Schrift does not run the AI or its schedule: set the schedule in the AI tool itself.
- Without those two rights it does not see documents the position cannot see.

## What happens by itself and to others
- **Sends a message:** reminders reach the executors and are in the history under the key's name.
- Irreversible actions stay refused until the owner allows them; signing with a key is not among them; a connected application signs only with its own permission (`own-ai-assistant.md`).

## Limits
AI keys use at most 30 % of the company limits, so a heavy check can be stopped while the company has room.

## Undo
Delete the key to stop the AI (`revoke-key.md`).

## Related
- `own-ai-assistant.md`
- `../tasks/what-today.md`
