# Change an employee's e-mail or login

**Asks like:** змінити пошту співробітника, каждый сотрудник может сам менять email для входа?, заборонити змінювати email, помилка в email, поменять логин сотрудника, email не можна змінити, нова робоча пошта, поле email неактивне, створив другий акаунт, бачу порожній кабінет, змінив пошту і не пускає через SSO, "Досягнуто добового ліміту заявок на зміну email", "Email … використовується"
**In short:** Before acceptance the e-mail is an ordinary card field; after it, it is the login, one for all of the person's companies, and the person changes it themselves unless their account is tied to the company (SSO alone does not forbid it). An administrator can replace it only in a company with SSO and only under the conditions below.
**Not this:** sending the letter again to the same address -> `resend-or-cancel-invitation.md`; giving the position to another person -> `employee-moves-to-another-position.md`.

## Where
- Before acceptance: "Адміністрування" -> "Довідники" -> "Співробітники" -> the person -> "Відомості" -> "Запрошення" -> "Email (акаунт користувача)".
- After acceptance the block is "Авторизація"; an administrator uses the pencil "Змінити email для входу" if it is there.
- The person: avatar menu -> "Управління акаунтом користувача" -> tab "Авторизація" -> "Змінити Email".
- API: `UpdateEmployee` before the account, `ChangeEmployeeLogin` after; for a person with an account `UpdateEmployee` ignores the e-mail without an error. No bulk way in the web app for logins.

## Who can
- Before acceptance: rights "Організаційна структура та Співробітники" and "Запрошення співробітника", both with change level.
- Login: an owner or an administrator, not a department administrator; an owner's login - only an owner on a staff assignment.

## Before you start
The administrator's change needs company SSO, no hybrid authorization, no other active company and an account not marked for deletion. The card names the obstacles:
- "Email не можна змінити: у компанії не увімкнено SSO"
- "Email не можна змінити: для співробітника увімкнено гібридну авторизацію"
- "Email не можна змінити: співробітник має доступ до інших компаній. Коли доступ залишиться лише до цієї компанії, зміна стане доступною"

Count the active companies first: the second is often the client's own test company. The way out is to end the assignment there, but the person then loses that company, and if the remaining company ties accounts to itself they cannot return - get a confirmation. If both companies are needed with different e-mails, these are two accounts. Turning on the account tie does not remove the second company and stops the person from changing the login themselves.

## Already filled in
The current address.

## Steps
Before acceptance: type the new address, leave the field, then press "Запросити".

By an administrator: pencil -> "Новий email для входу" -> confirm "Змінити email для входу?".

By the person, with any number of companies: "Змінити Email" (after an SSO sign-in the account first asks for its password or to create one) -> new address and current password -> open the link sent to the new address within 24 hours and enter the account password; it changes in all of them. Until then the old address stays the login. An account without a password first creates one: "Для зміни email необхідно створити пароль" (it stays even if the change does not happen).
While the change waits, the block "Змінити email" offers "Повторити запит" and "Скасувати зміну email"; each of them, like a new request, disables the earlier letters. An expired link asks to send the request again.

## What it does not do
- A changed address sends no new invitation: the button is "Запросити" again.
- Clearing the field does not cancel a sent invitation.
- Does not move the card to another person's account.
- **Does not work when:** the new address belongs to another account: when the person asks, instead of the link a letter comes there that the change is impossible; an administrator sees "Email … зайнятий" at once and no letter goes. An account already marked for deletion does not block.
- **Another way:** if that other account is the person's own second, empty one, delete it first -> `../account/delete-own-account.md`, then change the login of the main account to this address. Two accounts are not merged.

## What happens by itself and to others
- Before acceptance a different address cancels the previous invitation; a change of upper or lower case alone keeps it.
- **Sends a message:** a request by the person also sends a warning to the old address, with the new one named in it.
- A change by an administrator ends all sessions of the person and goes to "Історія змін"; the person signs in with the new address.
- In a company with SSO the employee card gets the new address too, so SSO lets the person in only if the provider gives that same address. Otherwise they lose this company (a password does not open it) but keep the others. Ways back: the person signs in to the account with the password and changes the e-mail back; the provider is given the new address; or the hybrid flag in the card allows the password. An administrator can change it back only if the person has no other active company.
- An SSO company whose people use public addresses (gmail.com) cannot prevent this: such accounts cannot be tied.

## Limits
A person whose account is tied to the company cannot change it themselves: "Ваш обліковий запис закріплено за компанією. Щоб змінити email, зверніться до адміністратора компанії". The tie is a separate option inside the SSO integration, switched on by the owner -> `../account/corporate-login.md`.

"Досягнуто добового ліміту заявок на зміну email. Спробуйте пізніше.": at most 5 requests in 24 hours, repeated and cancelled ones included.

"Email … використовується": the new address is the current login, or another account took it before the link was opened. Request again with a free address.

## Undo
Change it back the same way. A cancelled invitation does not return.

## Related
- usually next: `invite-employee.md` - after correcting the address
- instead, when a change is impossible: `invited-person-cannot-get-in.md` - a new card on the same position
