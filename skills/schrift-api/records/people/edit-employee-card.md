# Change an employee's card, or your own profile

**Asks like:** змінити прізвище співробітника, помилка в імені, как исправить ФИО сотрудника, не можу змінити своє ім'я, поміняти фото, поставити статус «Не турбувати»
**In short:** An administrator changes the card fields, and each saves itself when you leave it. A person changes their own photo, language, status and interface in their profile and account, not their name.
**Not this:** e-mail or login -> `change-employee-email.md`; position, access level or dates -> `assign-person-to-position.md`, `change-employee-access-level.md`, `assignment-dates.md`.

## Where
- Card: "Адміністрування" -> "Довідники" -> "Співробітники" -> the person -> tab "Відомості"; contacts on the tab "Контакти". The same card opens from "Організаційна структура".
- Own profile: click the position name at the top -> status, or "Профіль співробітника" with the tabs "Особисті дані", "Email інтеграції", "Мої посади", "Зовнішні комунікації", "Підпис", "Налаштування оформлення", "Email сповіщення".
- API: `UpdateEmployee`; many cards in one request: `ImportDictionaries`. For own profile settings, look for the operation in the OpenAPI file.

## Who can
- Card: right "Організаційна структура та Співробітники" with change level; with read only the data is visible but not editable.
- A department administrator: only if all current and future assignments of the person are in their departments, or the person has none; otherwise "Доступ заборонено: це поза підрозділами, які ви адмініструєте".
- Own profile: the person; the tabs "Email інтеграції" and "Зовнішні комунікації" are absent unless the person has the right to change "Зовнішні комунікації" (by default only the role with the same name gives it; the role must be switched on for the person, not only added to the position).

## Before you start
An identification code equal to an active employee's blocks saving; equal to an archived one it is only a warning.

## Already filled in
The current data.

## Steps
1. Open the card, tab "Відомості".
2. Change the field and click outside it - it is saved.

## What it does not do
- An emptied surname or first name is not saved: the former value returns.
- The card shows the photo but has no button to change it; a person with an account changes it in their own account -> `../account/own-profile-and-look.md`.
- Does not change login, rights or assignments.
- "Не турбувати" is only a mark for colleagues: events, e-mails and push notifications keep coming.

## What happens by itself and to others
- Each change goes to "Історія змін" of the card; the person gets no letter.
- The status "Скоро повернуся" appears by itself after 5 minutes without input.
- After a new surname only new actions show it: events and signatures made before keep the name of that moment. A qualified signature (КЕП) takes the surname from its certificate, so a new certificate is needed, according to the help center.

## Limits
Surname, first name, international name and e-mail take up to 100 characters each on the screen.

## Undo
Type the former value again; "Історія змін" shows it.

## Related
- instead, when the address changes: `change-employee-email.md`
- instead, when the duties change: `employee-moves-to-another-position.md`
