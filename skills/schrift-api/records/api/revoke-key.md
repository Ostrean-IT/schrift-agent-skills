# Switch off a key

**Asks like:** відключити ключ, підрядник пішов, ключ міг витекти, отозвать API ключ, як зупинити інтеграцію або ШІ, вийшов зі Шрифту, а ШІ далі працює
**In short:** Delete the key: it stops at once, at the latest within about ten minutes, and cannot be restored; its webhooks (notices to your site or program) go with it, so a new key alone does not bring them back. A leaked key works for its holder until deleted.
**Not this:** stop only AI irreversible actions -> `own-ai-assistant.md`; stop all keys of the company -> `get-key.md`.

## Where
- Your own key: "Профіль співробітника" -> "Мої посади", the position ticked in the positions menu -> "API ключі" -> "Видалити ключ".
- Any AI key of the company: "Акаунт компанії" -> "Інтеграції" -> "API ключі для ШІ" -> "Видалити ключ".
- API: look for the operation in the OpenAPI file.

## Who can
- The employee deletes keys of their own assignments.
- The company owner deletes any AI key; if all owners have been away for 7 days, anyone who may change "Загальні налаштування".
- For another person's ordinary key: end the assignment, or switch the company option off, which stops every key of the company except those of the encryption and ПТАХ agents until it is on again.

## Before you start
Find what the program did: history shows the key's name. Make the replacement key only when the old one is gone or about to be.

## Already filled in
none

## Steps
1. Press "Видалити ключ" and confirm "Видалити ключ?".
2. If the key may have leaked, check history and webhooks, then make a new key and create the webhooks again with it (`webhooks.md`).

## What it does not do
- Does not undo what was done with the key.
- Does not remove the person's other keys or their rights.
- Changing the password or ending the person's sessions does not stop a key; neither does signing out of Schrift.
- **Does not work when:** you only remove the connector in Claude or ChatGPT: the key in Schrift can stay (not verified, from the help center). Delete the key named after the application here.

## What happens by itself and to others
- **Cannot be undone:** the key is refused with 401; its webhooks are removed together with their delivery log.
- The key's owner is not told when somebody else deletes their AI key.
- Ending the assignment stops its keys; blocking the employee refuses them while the block lasts, but their webhooks may be switched off for good (`webhooks.md`).

## Limits
none

## Undo
None: create a new key and give it to the program.

## Related
- `get-key.md`
- `../people/end-assignment.md`
