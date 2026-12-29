# The invited person did not get the letter or cannot get in

**Asks like:** не прийшов лист із запрошенням, не приходит письмо, посилання не працює, співробітник не може зайти, зареєструвався, але не бачить компанію, загубив доступ до акаунта, співробітника не знайдено, Доступ до даних компанії відсутній, У вас немає доступу до цієї компанії
**In short:** The block "Запрошення" in the employee's card tells whether the invitation was sent, expired, refused by mail or accepted. The common trap: the person registered on their own with another address, or when no invitation was waiting, and does not see the company.
**Not this:** the person worked before and lost access -> `block-employee.md` (blocked) or `end-assignment.md` (no position left).

## Where
"Адміністрування" -> "Довідники" -> "Співробітники" -> the person -> "Відомості". API: `SendEmployeeInvitation` sends again.

## Who can
The read right "Організаційна структура та Співробітники" shows the card; sending again needs the right "Запрошення співробітника" (change).

## Before you start
Find what the card shows:

| The card shows | Cause | What helps |
|---|---|---|
| "Для надсилання запрошення співробітник повинен мати чинне призначення на посаду" | no current assignment | `assign-person-to-position.md`, then invite |
| An e-mail, but no sending date | the card was made without an invitation (import, API, future start), or the invitation was cancelled | press "Запросити" |
| "Запрошення відправлено … і діє до …" | the letter was sent | check spam and the address letter by letter, then "Надіслати повторно" |
| "Дія запрошення закінчилася …" | more than 7 days passed | "Надіслати повторно" |
| A delivery error text instead of the date | the mail server refused the address | enter a working address and invite again |
| "Email підтверджено", block "Авторизація" | already accepted | the person signs in with this very address |
| "Співробітник заблокований" | blocked | `block-employee.md` |
| "Акаунт відзначений користувачем на видалення" | the person is deleting their account; final deletion is 14 days after they asked | signing in within these 14 days restores the account; the person decides |
| An invitation, but the person sees "Запрошення не може бути прийнято" and "З цим email вже зіставлений інший співробітник" | the account they are signed in with already belongs to another employee card of this company | sign in with another account, or use the card that has it |
| "Email підтверджено", but the person sees "Запрошення недійсне" | the card already has an account with another address | the person signs in with the address in the block "Авторизація" |
| An invitation, but at the last step the person sees "Співробітника не знайдено" | this invitation is no longer in any card: it was cancelled or replaced by a newer one | open the latest letter; if there is none, invite again |
| Anything, but the person sees the page "Доступ до даних компанії відсутній" | they are signed in with an account that was not added to the company (another address, or the invitation is not accepted), or they are blocked or have no current position | the person compares their sign-in address with the block "Авторизація" and accepts the invitation; the administrator checks "Співробітник заблокований" and the assignment |

The text "У вас немає доступу до цієї компанії" means only the first of these: the account signed in now was not added to this company.

## Already filled in
The address and the language of the last sending.

## Steps
1. Open the card and find the row in the table.
2. Correct the cause.
3. Ask the person to open the link from the **latest** letter, not the registration page of the site.

## What it does not do
- Sending again to an address with a delivery error clears the error text but does not repair the address.
- Registering without a waiting invitation does not link the account to the card (company SSO is the exception); a waiting one to the same address is accepted at the end of registration.

## What happens by itself and to others
- A cancelled, replaced or already used link opens an ordinary sign-in without an explanation.
- An expired link may still open the form, but the last step is refused.
- If the browser is signed in with another address, the window "Виберіть акаунт" appears: choosing the current account links the company to **that** account, and its address goes into the card.
- A person who already has a Schrift account does not register again: they open the link from the letter, sign in as usual and then see the new company.
- In a company with SSO an e-mail not found among the employees is refused at SSO sign-in.

## Limits
7 days from the last sending.

## Undo
If the wrong account accepted the invitation, it cannot be unlinked in the web app (only in a company with single sign-on "Власник" or "Адміністратор" can sometimes replace the sign-in e-mail -> `change-employee-email.md`): end that person's assignments, add a new card, assign the same position and invite the right e-mail. The same works for a person who lost their account, but the old card keeps their address taken, so the new card needs another one.

## Related
- needs first: `invite-employee.md`
- usually next: `resend-or-cancel-invitation.md`
- instead, when the address must change: `change-employee-email.md`
