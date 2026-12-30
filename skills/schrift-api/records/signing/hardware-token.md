# Sign with a token, smart card or ID card

**Asks like:** підписати токеном, не бачить токен, какая программа нужна для подписи флешкой, Fortify не відповідає, браузер не видит ключ, підписати ID-карткою
**In short:** A hardware key is the only kind that needs something installed: a Ukrainian token - the browser extension and the signature library, a European token, smart card or ID card - the program Fortify. Then the key is read with its PIN on the tab "Апаратний носій".
**Not this:** a key file -> `sign-document.md`; a key in the phone -> `cloud-key.md`; the organisation's seal on a token -> `seal.md` too.

## Where
- "Підписати" -> "КЕП / УЕП (Сертифікат)" -> "Апаратний носій"; the menu "..." switches between Ukrainian and European keys.
- Fortify also works in the guest page of a partner.
- API: look for the operation in the OpenAPI file (a signature made with a key is sent as a ready file).

## Who can
The same person who may sign the row -> `sign-document.md`. Installing programs may need the computer's administrator.

## Before you start
- Ukrainian token: install both parts by the links in the signing window - "Для роботи з апаратними ключами встановіть розширення для браузера" and "Для роботи з апаратними ключами встановіть бібліотеку підпису (десктопний застосунок)". Then refresh the page; after the library close the browser fully and open it again.
- European key: install and start Fortify.
- Know the PIN. The product cannot recover it.

## Already filled in
none

## Steps
1. Ukrainian token: plug it in, choose "Тип носія", press "Зчитати носій", choose "Підключений носій" (its "Серійний №" helps to tell two apart), enter the PIN, press "Зчитати ключ".
2. European key: on the first connection compare the code with the one in the Fortify window and press Approve there; insert the token, enter the PIN and choose the certificate.
3. Sign.
4. Next document: enter the PIN again, even if the token stays plugged in. To enter it once for several documents, tick them in the list and sign together -> `sign-many.md`.

## What it does not do
- **Does not work when:** the token is found but the type is wrong ("Носій не підключено, або вказано неправильний тип носія"), or the program was installed without restarting the browser.
- A token is not read in the mobile app -> `sign-from-phone.md`.
- For a European key only certificates for a signature or a seal are listed; one meant for signing in to sites is not.
- **Another way:** with no token at hand or no right to install programs, a personal signature can be made with a cloud key -> `cloud-key.md`, or elsewhere and loaded as a file -> `import-signature.md`. If the row says "Тільки КЕП", a key file does not pass.

## What happens by itself and to others
The private key and PIN are not sent to Schrift: it gets the signature and the certificate. The result on the row is the same as with any certificate key.

## Limits
- After a page refresh, or if the token was unplugged, read the key again.

What to do by message:
- "Апаратні носії ключа не знайдено. Підключіть та виберіть відповідний тип носія." - plug in, choose the type, read again.
- "Помилка апаратного носія. Реконнектніть (перепідключіть) токен та спробуйте знову." - unplug and plug in again.
- "Fortify не відповідає" - choose the case shown: "Fortify не встановлено", "Fortify встановлено, але не запущено" (start it), "Fortify запущено" (the browser does not trust it yet).
- The browser does not trust Fortify: "Відкрити сторінку перевірки" and accept the warning - this lasts only for a while. For good: on Windows reinstall Fortify as administrator and restart the browser; on Mac set its certificate to always trusted in Keychain.
- The browser blocked the connection: in the site settings allow access to the local network, then refresh the page.

## Undo
A signature given by mistake -> `cancel-own-signature.md`.

## Related
- usually next: `prove-signature.md`
- `european-partner.md` - which algorithm and format to agree
