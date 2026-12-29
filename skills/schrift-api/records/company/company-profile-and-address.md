# Change the company name, logo, language or web address

**Asks like:** як змінити назву компанії, поменять логотип, змінити мову компанії, листи приходять не тією мовою, хочу свою адресу сайту компанії
**In short:** All of this is on the company information tab. The costly mistake is changing the company language casually: it also renames standard directory entries, resets the names of system roles and changes the language of letters that counterparties receive.
**Not this:** the language of your own interface -> `../account/own-profile-and-look.md`; company-wide work rules -> `general-settings.md`; who pays and the payer's name on invoices -> `invoices-and-payer-details.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію". The company number "ID компанії", "Дата реєстрації", "Власники", "Адміністратори" and the number of users are shown there too.
API: GetCustomerProfile reads the profile; UpdateCustomerLocale changes the language only (a key "for AI" is refused until irreversible actions are allowed to it).

## Who can
The page is open to those who may see "Загальні налаштування" (by default owner and administrator). Changing name, logo, country and web address needs the right to change them (by default only the owner; others see the fields greyed). The language is changed only by an employee with the owner role, even if somebody else holds that right.

## Before you start
A web address of your own needs a paid plan. On the free one the field is read-only with the hint "Персоналізація доменного імені доступна на тарифі".

## Already filled in
The current values. The language and country were set when the company was created.

## Steps
1. Name: edit the field; it is saved at once. Logo: upload or delete.
2. "Мова компанії": pick from the list. A message confirms that letters, invoices and receipts now go out in the new language.
3. "Країна компанії": pick from the list.
4. "Доменне ім'я": type 3-63 Latin letters, digits or "-", then confirm "Зберегти доменне ім'я?". The page reloads. A taken name gives "Таке ім'я вже зайняте. Спробуйте інше."

## What it does not do
- The language does not change anybody's interface language.
- The country does not change currency or tariff: it is only the default country for identification codes of organizations and persons and for new signing rows.
- In an encrypted company a language change renames no directory entries.

## What happens by itself and to others
- New language: invoices, receipts and system letters, including those to counterparties, go out in it, except the letter with a guest link: its language follows the country in the guest's contact, and the company language is used only when no country is set. Journals, templates, tags, contact types, locations, calendars, registration journals and other standard entries that still carry their original name are renamed; entries you renamed stay as they are.
- **Cannot be undone:** except in an encrypted company, the names and descriptions of the system roles, and the names of the system position, system employee, support employees and public access contact, are reset to the standard ones even if you changed them; the change history does not keep your text.
- New web address: links saved with the two previous addresses keep working, older addresses stop.

## Limits
The web address can be changed at most once an hour.

## Undo
Set the previous value again. After switching the language back, only entries that still carry a standard name are renamed back; your own names of system roles and other system records do not return.

## Related
- also: `general-settings.md`
- paid plan for the address: `choose-tariff-and-pay.md`
