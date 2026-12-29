# Turn on two-factor authentication for myself

**Asks like:** як увімкнути двофакторку, підключити Google Authenticator, двухфакторная аутентификация, поміняв телефон - як увійти, де взяти код, не питати код щоразу на моєму ноутбуці, загубив телефон і код відновлення
**In short:** Besides the password, sign-in asks for a 6-digit code from an authenticator app on your phone. Save the recovery code at once: without it and without the old phone only Schrift support can help.
**Not this:** requiring it from all employees -> `require-two-factor.md`; signing documents with a qualified signature is a different thing.

## Where
"Управління акаунтом користувача" (avatar menu) -> tab "Авторизація" -> "Двофакторна аутентифікація" -> "Увімкнути".

## Who can
Every user for their own account only.

## Before you start
Install an authenticator app on a phone or tablet (Google Authenticator, Microsoft Authenticator, Twilio Authy, LastPass Authenticator).

## Already filled in
none

## Steps
1. Press "Увімкнути". The window "Налаштувати двофакторну автентифікацію" opens.
2. Scan the QR code with the app.
3. Enter the 6-digit code from the app and press "Підтвердити код".
4. Save the recovery code ("Збережіть код для резервного пристрою"): "Копіювати код", "Роздрукувати" or "Завантажити .txt". It cannot be shown again later. To use it after losing the phone: enter it in an authenticator app on another phone (adding by a key), and the app gives codes again.

A new phone while the old app still works: "Вимкнути" with a code from the old one, then "Увімкнути" again, scan with the new phone and save the recovery code shown then. If your company requires two-factor authentication, turn it on again at once.

## What it does not do
- The code does not come by letter or SMS: it is shown only in the app.
- It does not protect a device that is already listed in "Дозволені пристрої": no code is asked there.

## What happens by itself and to others
- Turning it on ends your other sessions.
- On the code screen at sign-in there is "Зберегти цей пристрій": then this device is added to "Дозволені пристрої" and the code is not asked there until it is signed out - by "Вийти" on it or from another device -, deleted from that list, or two-factor is switched off.

## Limits
- **Another way:** the app and the recovery code are lost - a device where "Зберегти цей пристрій" was chosen and which was not signed out since still lets you in without a code. Do not sign it out and write to Schrift support (`ask-support.md`): switching two-factor off or moving it to a new phone needs a code there too. A company administrator cannot switch it off for you.
- If your company requires two-factor authentication and you have not turned it on, you cannot open that company until you do.

## Undo
"Вимкнути" in the same place; the window "Вимкнути двофакторну автентифікацію?" asks for a code from the app. Switching off also clears the list of trusted devices. If a company requires two-factor authentication, you lose access to it after switching off.

## Related
- usually next: `lost-phone-or-stranger-in-account.md` - trusted devices and sessions
- instead, for the whole company: `require-two-factor.md`
