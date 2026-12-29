# Register, sign in, recover the password

**Asks like:** як зареєструватися, забув пароль, не могу войти в Шрифт, не приходить лист для скидання пароля, "Ми не можемо надсилати листи на адресу", заходжу через Google - який у мене пароль, треба створити компанію після реєстрації?, "Заявка вже виконана", "Заявка недійсна"
**In short:** Registering without an invitation at once creates your own new company (unless a waiting invitation to the same e-mail is accepted instead), so there is no need to create another. Changing or resetting the password does not sign out the devices where you are already signed in.
**Not this:** an employee was invited and cannot get in -> `../people/invited-person-cannot-get-in.md`; signing in with the company's account -> `corporate-login.md`; a lost phone or a stranger in the account -> `lost-phone-or-stranger-in-account.md`.

## Where
The sign-in pages of Schrift: "Створити акаунт", "Увійти", "Увійти по Email", "Продовжити з Google", "Single sign-on (SSO)".

## Who can
Anyone with an e-mail address, except some disposable (temporary) mail services.

## Before you start
If a company invited you, open the link from the invitation letter: you join that company ("Для початку роботи в … створіть акаунт").

## Already filled in
Without an invitation the new company, its department and your position get starting names that you can change later. If invitations to the same e-mail are waiting, they are accepted and you go to that company.

## Steps
- Register: "Створити акаунт", enter the e-mail, open the link from the letter (it works 30 days) and set a password of at least 6 characters on that page ("Створіть пароль"). With "Продовжити з Google" there is no letter and no password.
- Sign in: e-mail and "Пароль", or Google, or SSO. With two-factor authentication a 6-digit code from the authenticator app is asked.
- Forgot the password: "Скинути пароль" -> "Надіслати посилання" -> open the link from the letter within 1 day and set a new password; after that ask for a new link ("Посилання для скидання пароля недійсне або термін його дії минув. Запросіть нове посилання."). Look in the spam folder too.
- An account made with Google, Apple or SSO has no password: create one by "Скинути пароль", or signed in by "Встановити пароль" in the account tab "Авторизація".
- Change the password while signed in: "Авторизація" -> "Змінити пароль"; if you forgot the current one, "Відновити пароль" there sends the letter.

## What it does not do
- The reset page does not tell whether such an account exists: it says the letter is sent if the address is registered.
- Registering an e-mail that already has an account creates nothing, though the page asks to check the mail: the letter says that the account exists.
- If the e-mail was never confirmed, "Скинути пароль" sends the registration letter again: finish the registration from it.
- A new or reset password does not end sessions on other devices - end them in the device list (`lost-phone-or-stranger-in-account.md`).

## What happens by itself and to others
- The owner of a first and only company, still without documents of their own, first sees the wizard "Підпишіть свій перший документ"; "Пропустити" closes it and it does not come back.
- Saving the new password through the reset link also confirms the e-mail, removes a temporary sign-in block and restores an account marked for deletion. Opening the link alone does none of this.
- After 5 wrong attempts (passwords and codes together) sign-in is blocked for 5 minutes and a letter tells you about it.
- **Another way:** a new password set through the reset link removes the block at once.
- You stay signed in until you press "Вийти" or do not use Schrift for 180 days; a private browser window forgets the sign-in when it is closed.

## Limits
- **Does not work when:** your mailbox returned our letters: Schrift stops sending there, the reset letter included. Signed in, you see the banner "Ми не можемо надсилати листи на адресу …": repair the mailbox and press "Скинути стан". If you cannot sign in, write to support (`ask-support.md`).
- The two-factor code is not sent by letter or SMS: it is shown by the authenticator app. The code screen has "Не вдається увійти?" with a link to the Help Center.
- "Заявка вже виконана": the link was already used (a change of the sign-in e-mail, an accepted invitation). Nothing is left to do: sign in, after an e-mail change with the new address.
- "Заявка недійсна": the request to change the e-mail no longer waits, or its link is damaged. Reload the page; if the e-mail is still the old one, start the change again: "Авторизація" -> "Змінити Email" (`../people/change-employee-email.md`).

## Undo
The password can be changed again at any time.

## Related
- usually next: `two-factor-own.md`
- usually next: `../people/set-up-new-company.md`
