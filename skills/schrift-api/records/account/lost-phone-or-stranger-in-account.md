# A phone is lost or a stranger is in the account

**Asks like:** загубили телефон з робочим Шрифтом, украли телефон у сотрудника, хтось зайшов у мій акаунт, як вийти на всіх пристроях, бачу незнайомий пристрій, прийшов лист про вхід з нового пристрою
**In short:** The company can close its own data at once by blocking the employee; only the person can end their sessions and change the password. A new password alone leaves the other devices signed in.
**Not this:** only a forgotten password -> `register-and-sign-in.md`; the person leaves the company -> `../people/employee-leaves.md`.

## Where
1. For the company administrator: `../people/block-employee.md`.
2. For the person: "Управління акаунтом користувача" (avatar menu) -> tab "Пристрої", then tab "Авторизація".

## Who can
- Blocking: those with the right to change "Організаційна структура та Співробітники" (by default owner and administrator; a department administrator only for people of their departments).
- Sessions, password, trusted devices: only the account owner (changing the e-mail of an employee who signs in through company SSO also ends all their sessions).

## Before you start
If the loss is urgent, block first: it does not need the person. Blocking is possible only for an employee who has accepted the invitation and has a current assignment, and nobody can block themselves.

## Already filled in
none

## Steps
1. Administrator: press "Заблокувати" in the employee card. It closes this company at once.
2. Person: first change the password ("Авторизація" -> "Змінити пароль"; if the current one no longer works, "Скинути пароль" on the sign-in page) - otherwise whoever knows it can sign in again.
3. In "Пристрої" find "Пристрої, на яких зараз виконаний вхід в акаунт" and press "Вийти з пристрою", or "Вийти на всіх пристроях крім поточного".
4. In "Авторизація" delete the lost device from "Дозволені пристрої" - on such a device no two-factor code is asked.
5. Look at "Історія підключень" (date, action, IP address): it is in the tab "Пристрої" (a button above the lists and an icon on each device), not in "Авторизація".
6. After a stranger in the account, check what they could leave behind: in "Профіль співробітника" -> "Мої посади" delete unknown keys under "API ключі" ("Видалити ключ") and end unknown substitutes (`../people/change-or-end-substitution.md`).
7. When all is safe, unblock the employee.

## What it does not do
- Blocking does not sign the person out of their personal account and does not touch their other companies.
- Ending a session does not erase files already saved on the phone.
- Changing the password does not sign out other devices.
- Neither a new password nor ending sessions deletes API keys: a key keeps working until it is deleted.

## What happens by itself and to others
After "Вийти з пристрою" the device leaves the list of current devices; "Пристрої, на яких ви раніше входили в акаунт" keeps it. A logged-out phone no longer gets push notifications.

**Sends a message:** the person gets an e-mail about a sign-in from a new device, a request to reset the password, a changed password, two-factor switched on or off, a block after wrong attempts, an account marked for deletion and suspicious activity on a device (Schrift has then signed that device out). An unexpected letter of this kind is the sign to act.

## Limits
If the lost phone held the authenticator app: set the app up on another phone with the saved recovery code (`two-factor-own.md`). Without that code, a computer where the person chose "Зберегти цей пристрій" still lets them in without a code, as long as nobody signed it out, on it or from another device: do steps 2-4 from it. Two-factor itself is then reset only by Schrift support (`ask-support.md`). The company administrator cannot switch the code off for one person.

## Undo
The person simply signs in again; "Розблокувати" returns access to the company.

## Related
- needed first: `../people/block-employee.md`
- usually next: `two-factor-own.md`
