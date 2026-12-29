# Move, update or check the encryption agent

**Asks like:** агент шифрування недоступний, червоне попередження про агента, перенести агент на інший комп'ютер, заменить ключ агента, комп'ютер з агентом згорів або вкрали - дані пропали?, ключі шифрування могли витекти
**In short:** The security tab shows whether the agent is online. When moving it, take the keys with you: a new empty installation cannot read data already encrypted.
**Not this:** first installation -> `install-encryption-agent.md`; switching encryption off -> `encryption-add-on.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Безпека" -> "Дані авторизації агента шифрування"; on the agent computer its own page, "Стан агента". API: look for the operation in the OpenAPI file.

## Who can
Changing the key needs the right to change "Загальні налаштування" (by default only the owner).

## Before you start
- Have a backup of the keys or a copy of the agent's folder.
- While the agent is off, employees who already have their keys still open encrypted documents, but what the agent does waits: keys for new employees, positions and guests, previews of newly uploaded files, encrypted mail, search by new text and copying to partner companies. The agent does this work itself when it is back. Encryption and decryption cannot run.

## Already filled in
none

## Steps
1. Check: the tab shows "Агент шифрування підключений до сервера та готовий до роботи", or "Агент шифрування недоступний з …" with the time. Then see that the computer is on, has internet and the agent runs; the reason is shown on the agent page. The agent also cannot connect while the company is blocked for non-payment (its page then shows only that there is no connection); the page does show when the access key has expired.
2. Move: stop the old agent (according to the help center, the start command with `down` instead of `up -d`), copy its whole folder to the new computer, correct the folder path in settings.env if it changed, start it there. It connects by itself: the folder holds the keys and the access key, so then delete the old one or keep it safe.
   The old computer is lost: if it was stolen, first press "Видалити ключ" (step 3), so that the stolen agent cannot connect. Simplest: install with a copy of the old folder and start it. Without a copy, install into an empty folder and, if the data is encrypted, on "Відновити ключі шифрування" enter an access key (a lost one is replaced as in step 3) with either the backup file and its password, or the private key and the company key saved from an older agent version. The folder on a stolen computer held the keys: afterwards replace them (step 4).
3. Replace the access key: "Видалити ключ" (no confirmation, the agent stays disconnected until it gets the new one), create a new one, then on the agent page "Змінити API-ключ" -> "Видалити ключ і перезапустити" and connect with the new key.
4. Replace the encryption keys themselves (a suspected leak): only while the data is not encrypted. Decrypt (`encryption-add-on.md`), on the agent page "Змінити API-ключ" -> "Видалити ключ і перезапустити", then "Замінити ключі шифрування" with the access key and the confirmation. Old copies of the keys no longer fit; make new ones.
5. Update: nothing to do if the update service was installed; an older installation needs the new install files from the help article.

## What it does not do
- **Cannot be undone:** with the computer and every copy of the keys lost, nobody, Schrift support included, can restore the keys: the data can never be decrypted back, and new employees, positions and guests get no access to it (those who already have their keys keep opening documents).
- Removing the access key does not delete the encrypted data or the encryption keys.

## What happens by itself and to others
When the agent is unreachable, the encrypted company sees the warning "Агент шифрування недоступний. Перевірте налаштування агента там, де його встановлено".

## Limits
Only one installation works at a time; a second one is told that another agent is online. "Дешифрувати" is unavailable while the agent is offline.

## Undo
Start the old computer again if the move failed and stop the new one. A deleted key is replaced by a new one.

## Related
- also: `install-encryption-agent.md`
- also: `encryption-add-on.md`
