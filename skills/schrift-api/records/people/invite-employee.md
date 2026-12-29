# Invite an employee to the company

**Asks like:** запросити співробітника, надіслати запрошення, дать доступ в компанию, немає кнопки «Запросити», кнопка «Запросити» неактивна, как подключить сотрудника, у співробітника інший email
**In short:** Sends a letter with a link; by accepting it the person gets into the company. Only a person who holds a position right now can be invited - a future assignment is not enough.
**Not this:** the letter was sent but lost -> `resend-or-cancel-invitation.md`; the person cannot sign in -> `invited-person-cannot-get-in.md`; no card yet -> `create-employee.md`; the avatar menu item "Рекомендувати Шрифт друзям" (window "Запросити до Шрифт") does not add a colleague - its letter invites to create a new, separate company.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the person -> "Відомості" -> block "Запрошення" -> "Запросити".
- Also in the windows for adding an employee and for assigning a person without an account.
- API: `SendEmployeeInvitation`, one person per call. No bulk way in the web app, and the import from a file does not invite.

## Who can
- Right "Запрошення співробітника" with change level; without it the button is not shown.
- A department administrator: only a person whose current and future assignments are all in the departments they administer.

## Before you start
- **Does not work when:** the employee is archived or has no current assignment to an active position: there is no button, and the card says "Для надсилання запрошення співробітник повинен мати чинне призначення на посаду".
- "Запросити" cannot be pressed while "Email (акаунт користувача)" is empty or invalid, or while "Мова запрошення" is empty.
- The address is not used by another employee: "Email вже використовується співробітником "…"" or "Цей email вже використовується."
- If the card was created with an e-mail (the import too), an invitation to an address other than the card's is refused: "Запрошення не може бути відправлено на цей email … У співробітника інший email" - change the e-mail in the card first. "Співробітник уже має обліковий запис з іншим email. …": the card already has an account with another address (for example, the invitation was accepted while your page was open): no invitation is needed, the person signs in with the address in the block "Авторизація"; to replace it -> `change-employee-email.md`.
- "Цей обліковий запис не можна додати до компанії. Використайте інший email" means one thing: another company has tied this account to itself (it signs people in through its own SSO and switched on "Закріпити облікові записи за компанією"). Ordinary work in another company does not prevent an invitation. That company is not named; ask the person where they have a corporate login. Neither you nor the person can lift it - only that company can, and the person cannot change the e-mail themselves while it holds. The way that works at once: invite another, personal e-mail.

## Already filled in
- The e-mail of the card.
- "Мова запрошення": in the card - the interface language of the person who invites; when adding an employee - the company's language.

## Steps
1. Open the card, block "Запрошення".
2. Check "Email (акаунт користувача)" and "Мова запрошення".
3. **Sends a message:** press "Запросити".

## What it does not do
- Sending does not mean the letter was delivered.
- The person gets no access before accepting.
- Registering on their own when no invitation was sent, or after it expired, does not link the person to your card.
- **Another way:** while an invitation is waiting, a person who registers on their own with the same e-mail joins by themselves; in a company with SSO, signing in through SSO with the e-mail of the card is enough, without any invitation; if the card is not linked to an account yet, the first sign-in also asks for the code from the letter.

## What happens by itself and to others
- The card shows "Запрошення відправлено … і діє до …".
- The letter names the company, the inviter and the position; in an encrypted company it names neither inviter nor position.
- Until the invitation expires the person can already be chosen as a recipient.
- When the person accepts through the link, employees on positions with the role "Адміністратор" are notified; a person with only the owner role is not.
- If the person accepts while signed in with another address, the card gets the address of that account.

## Limits
- The link works for 7 days from the last sending.
- Free tariff: the limit of users is checked when a person whose card has no saved e-mail yet is invited: "Перевищений ліміт кількості користувачів …".
- A person can own at most 5 free companies, so an owner invitation can be refused: "Перевищено ліміт володіння безкоштовними компаніями (5)".

## Undo
Before acceptance - "Скасувати запрошення" (`resend-or-cancel-invitation.md`). After acceptance close access with `block-employee.md` or `end-assignment.md`.

## Related
- needs first: `assign-person-to-position.md` - without a current assignment there is no button
- instead, when the letter does not come: `invited-person-cannot-get-in.md`
