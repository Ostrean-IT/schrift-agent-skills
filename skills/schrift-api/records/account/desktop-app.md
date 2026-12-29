# Install and update the desktop app

**Asks like:** є програма Шрифт для комп'ютера чи для Linux?, скачать Шрифт на Mac или Windows, як оновити застосунок, "Необхідне оновлення" - не можу працювати, де темна тема, як увійти в застосунок на комп'ютері під своїм акаунтом
**In short:** Schrift has an application for Windows and macOS, installed from the store or by an installer; everything also works in the browser. It looks for updates itself, and a version that is too old stops working until it is updated.
**Not this:** the phone app -> `work-from-phone.md`; registration, a lost password, codes -> `register-and-sign-in.md`; the encryption agent -> `../company/install-encryption-agent.md`; notifications -> `../communications/push-and-live-signals.md`.

## Where
- In the web app on a computer with Windows or macOS: avatar menu -> "Завантажити Шрифт для …". It opens a choice: the store of your system and "Завантажити інсталятор".
- Always the latest installer: https://download.ostrean.com/schrift/windows/Schrift-Setup.exe and https://download.ostrean.com/schrift/macos/Schrift.dmg.
- Stores: https://apps.microsoft.com/detail/9NP223LJ67VV and https://apps.apple.com/app/id1631372246.

## Who can
Every user with an account.

## Before you start
According to the help center:
- Windows 10 or 11 (64-bit), or macOS 12 or newer. There is no application for Linux: use the browser.
- Take the installer when the store is closed by the company's rules, on Windows Server or without an Apple account.

## Already filled in
none

## Steps
1. Install from the store or run the installer.
2. Sign in with the same account and in the same way as in the browser. The window "Увійти до Шрифт" offers:
   - e-mail and password, then "Увійти по Email";
   - "Вхід через Google": on Windows the choice of the account opens in the browser;
   - "Single sign-on (SSO)", if the company uses it: in "Виберіть компанію" type the company's domain name or numeric id (the company administrator knows them), then sign in with the corporate account; if "Підтвердіть email" appears, type the 6-digit code from the letter.
3. not verified (steps 3-5: the app's code is not here): update in the line "Доступна нова версія" press the button offered: "Оновити застосунок", "Відкрити магазин" or "Завантажити інсталятор". According to the help center an app from the Mac App Store is updated only there.
4. If it says "Перед оновленням завершіть дзвінок і закрийте редактори та діалогові вікна.", finish them and press again.
5. The installed version, according to the help center, is shown in the settings of the app, in the section about Schrift.

## What it does not do
- not verified: there is no button that checks for updates: the app looks at start, every hour and after a break of more than 15 minutes, according to the help center.
- The browser version has no dark theme. According to the help center, in the app it is switched by the icon in the header of its settings, and the phone app follows the phone.

## What happens by itself and to others
- "Скинути пароль" and "Створити акаунт" in the sign-in window open the browser; after that return to the app and sign in.
- If you signed in by e-mail or Google and open a company that requires SSO, the app offers to sign in through SSO as well. After a sign-in through SSO alone only that company is available (`corporate-login.md`).
- not verified: "Нагадати пізніше" hides the offer of an update for 12 hours, or until the app is restarted or a newer version comes out, according to the help center.
- The offer to install the app, closed once in the browser, returns after 30 days.
- Unsent message text is kept (`unsaved-text.md`).

## Limits
- **Does not work when:** the version is older than the lowest supported one - "Необхідне оновлення" covers the app until you update. According to the help center a call already going on is not cut, but a new one cannot be started. The browser version works meanwhile.
- "Не вдалося відкрити сторінку оновлення. Спробуйте ще раз.": check the internet or use the other button. In a closed network, according to the help center, the administrator has to allow download.ostrean.com or the store.

## Undo
Uninstall the app as any other program: nothing in Schrift is deleted by that.

## Related
- sign-in problems: `register-and-sign-in.md`
- company SSO: `corporate-login.md`
- instead: `work-from-phone.md`
- after a loss of the computer: `lost-phone-or-stranger-in-account.md`
