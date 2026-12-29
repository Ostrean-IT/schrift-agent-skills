# Add an employee by hand

**Asks like:** додати співробітника, завести нового працівника, как добавить сотрудника, новий співробітник без пошти, створити картку людини, не активна кнопка «Додати та запросити»
**In short:** Creates the person's card; in the same window you can put them on a position and send the invitation. The costly mistake: a card alone gives nothing - without a current assignment the person cannot be invited, and without an invitation they normally cannot get in.
**Not this:** many people at once -> `import-employees.md`; the person already has a card and only needs a letter -> `invite-employee.md`; the card exists and needs a position -> `assign-person-to-position.md`; a former employee returns -> restore the archived card (`delete-employee.md`): a new card cannot take the e-mail of a card with an account.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> button "Співробітник".
- "Адміністрування" -> "Довідники" -> "Організаційна структура" -> "Створити" -> "Співробітника" (this button is not shown to a department administrator).
- API: `CreateEmployee` creates the card only, with no assignment, and its invitation field sends nothing; the full chain is `CreateEmployee` -> `CreateAssignment` -> `SendEmployeeInvitation`.
- Many at once: `import-employees.md`.

## Who can
- Right "Організаційна структура та Співробітники" with change level; with read only, the button is absent.
- Inviting from the same window also needs the right "Запрошення співробітника" (change); without it the whole request is refused and neither the employee nor the assignment is created.
- A department administrator can put the person only on positions of the departments they administer.
- Rights are counted for the positions the author has chosen in the session.

## Before you start
- The button "Співробітник" is hidden while the list shows "Архів".
- Surname and first name are required.
- In the window, an identification code equal to an active employee's blocks saving: "Серед активних співробітників знайдено співробітника з таким самим ідентифікаційним кодом та ім'ям …, тому зберегти дані неможливо"; equal to an archived employee's it is only a warning.
- An e-mail used by another employee who has an account or a live invitation (an archived one too) is refused: "Email вже використовується співробітником "…"".

## Already filled in
- Country = the company's country; gender not set; no position.
- If a position is added: type "Штатне призначення" (another type if the position already has a staff holder), start now, no end date, level "Конфіденційний" (the middle one: secret documents are not seen), all roles of the position ticked, signing ones too.
- Invitation language = the company's language.

## Steps
1. Open "Додати нового співробітника", fill in "Прізвище" and "Ім'я".
2. Press "Перейти до призначення на посаду" and choose the position.
3. In "Надіслати запрошення для доступу до компанії" enter the e-mail and check "Мова запрошення".
4. **Sends a message:** press "Додати та запросити".

Without a position: "Додати без призначення", then confirm "Додати без призначення на посаду?".

## What it does not do
- A person added without a position cannot be invited until they get one.
- "Додати без запрошення" sends no invitation, and the e-mail typed for it is then not saved: invite later -> `invite-employee.md`.
- **Does not work when:** the start date is tomorrow or later: the invitation section is hidden, and the invitation is not sent by itself when that day comes.
- With a start later the same day the section is still shown, but the request is refused because the assignment is not current yet: start it now, or add the person without the e-mail.

## What happens by itself and to others
- The short name is built from the first name and the surname.
- After the invitation is sent: "Запрошення успішно відправлено".
- With an assignment, everything in `assign-person-to-position.md` applies.
- Removing the chosen position in the window also clears the e-mail.

## Limits
Free tariff: employees with a current assignment who have an account or a live invitation are counted; over the limit the whole request is refused: "Перевищений ліміт кількості користувачів …". A card without an invitation is not counted.

## Undo
A card with no assignments and no use can be deleted (an unused assignment can be deleted first); otherwise it can only be archived: `delete-employee.md`.

## Related
- needs first: `create-position.md` - the position must exist and be active
- usually next: `invite-employee.md` - if the letter was not sent at once
