# Delete my own account

**Asks like:** видалити мій акаунт, хочу піти зі Шрифту, удалить учетную запись, чи зникне компанія, як відновити видалений акаунт, "Користувач є єдиним власником компанії …"
**In short:** The account is deleted for good after 14 days. The only owner of a company with other employees is refused until there is another owner or the company is closed; a company where you are alone is marked for deletion together with the account.
**Not this:** stop working in one company but keep the account -> ask its administrator to end your assignments (`../people/end-assignment.md`); removing an employee from a company -> `../people/delete-employee.md` or `../people/end-assignment.md`; closing the company -> `../company/close-or-restore-company.md`.

## Where
"Управління акаунтом користувача" (avatar menu) -> tab "Налаштування" -> "Видалення акаунта" -> "Видалити акаунт".
**A button with the same name deletes the whole company:** "Адміністрування" -> "Акаунт компанії" -> "Видалити акаунт". Somebody who found the button in the company settings has found that one: tell them not to press it.

## Who can
Every user, only their own account.

## Before you start
- **The only owner of a company with other employees cannot delete the account:** "Користувач є єдиним власником компанії …. Щоб видалити акаунт користувача, потрібно передати володіння компанії іншому співробітнику або видалити компанію". The text names every such company; nothing is changed by the refused attempt. Either give the owner role to another employee who already signs in (`../people/owner-role.md`; an administrator cannot do it for you), or close the company for everybody (`../company/close-or-restore-company.md`).
- Who counts: an employee who works in the company, also one who has marked their own account for deletion, until those 14 days end. An outside contact with guest access does not count. Another owner helps only if they work in the company and are not deleting their own account.
- If you are the only active user, download what you need first (`../company/download-company-archive.md`).

## Already filled in
none

## Steps
1. Press "Видалити акаунт". The window "Видалити акаунт?" warns that you are signed out at once, that signing in within 14 days restores the account, and that companies where you are the only employee are marked for deletion too and are not restored by signing in.
2. Enter the password (an account linked to Google confirms with Google instead; an account without a password first creates one in the tab "Авторизація").
3. Press "Видалити".

## What it does not do
- Does not hand a company over: you choose the next owner yourself.
- Does not remove the person's trace from a company: documents, signatures and the history of actions stay there. Your employee card is the company's: it archives it.
- Signing in again restores the account only, not a company that was marked for deletion together with it.

## What happens by itself and to others
- A company you own where you are the only **active** user is marked for deletion: invited people who have not accepted, employees without a current assignment and outside contacts with guest access do not count. Guests lose its documents with it.
- **Cannot be undone:** only once the 14 days are over; until then signing in brings the account back.

## Limits
API for this action: look for the operation in the OpenAPI file.

## Undo
Within 14 days just sign in again: that alone restores the account ("Відновлення акаунту виконано успішно"). A company marked for deletion is restored separately: `../company/close-or-restore-company.md`.

## Related
- needed first: `../people/owner-role.md`
- instead: `../company/close-or-restore-company.md`
