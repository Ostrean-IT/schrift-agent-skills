# Sign without being on the position

**Asks like:** підписати за директора його ключем, подписать не будучи назначенным, є КЕП а посади немає, кнопка підписати без призначення, бухгалтер підписує за ФОП
**In short:** A button on the row lets a person with the signing right put a КЕП/УЕП signature although they are not assigned to the row's position. It works with a key only, never with the picture.
**Not this:** acting or assistant who holds the position for a while -> `../people/substitute-during-absence.md`; upload a ready signature file -> `import-signature.md`.

## Where
- Signing plan -> the row -> button with the hint "Підписати документ, не маючи призначення на цю посаду".
- API: look for the operation in the OpenAPI file.

## Who can
- A holder of the right to sign documents, when the company has the setting "Дозволити підпис КЕП/УЕП та імпорт файлів КЕП/УЕП" on, they may change the row (`send-for-signing.md`) and no ordinary signing is available to them on that row.

## Before you start
- For visa, agreement, approval and signature rows.
- The button is also unavailable while the row waits for earlier stages or rules.
- The button is unavailable when the row has no organisation code and no performer: "Неможливо підписати документ від імені посади, не будучи призначеним на цю посаду, тому що в організації не вказано ідентифікаційний код".
- You need a key with the code of the row's organisation, or the personal key (without an organisation code) of the employee who holds the position now, a substitute included; in a Вчасно or ПТАХ document such a key fits only a sole proprietor whose code stands on the row. With an organisation key the personal code is not compared (`several-legal-entities.md`).

## Already filled in
none

## Steps
1. Turn on the company setting (by default the owner does it).
2. Open the row and press the button.
3. Sign with КЕП/УЕП.

## What it does not do
- Does not assign you to the position and gives no other rights of it.
- Does not offer the simple signature.

## What happens by itself and to others
- The row is signed for that position with the certificate of the key used, so whose name stands there is decided by the key: check it in the signature details.

## Limits
- The same company setting also allows importing signature files: switching it on opens both.

## Undo
- `cancel-own-signature.md`.

## Related
- usually next: `prove-signature.md`
