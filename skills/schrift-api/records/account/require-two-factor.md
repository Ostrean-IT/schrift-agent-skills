# Require two-factor authentication or a КЕП from all employees

**Asks like:** як зобов'язати всіх увімкнути двофакторку, вход только по КЭП, щоб без ключа ніхто не заходив, чому мене викинуло з компанії, чому інтеграція перестала працювати, чому КЕП питає на кожному комп'ютері, пароль від КЕП треба вводити щоразу?, хочу спочатку спробувати вхід за КЕП
**In short:** These company switches act at once on everybody, not at the next sign-in. People without the needed protection lose the company until they set it up, and integrations by API key can stop.
**Not this:** my own two-factor -> `two-factor-own.md`; signing documents only with a qualified signature is another company setting; corporate sign-in -> `corporate-login.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> "Безпека" (the tab is shown only to those who may also see "Управління тарифом"):
- "Двофакторна автентифікація для доступу до компанії": "Обов'язкова двофакторна автентифікація для всіх працівників" or "Обов'язкова двофакторна автентифікація тільки для співробітників із роллю Власник або Адміністратор";
- "Ідентифікація за КЕП для доступу до компанії": "Обов'язкова ідентифікація за КЕП для всіх співробітників".

## Who can
The right to change "Загальні налаштування", by default only the owner (an administrator only sees them). To require two-factor you must have it on yourself ("Зміна налаштувань недоступна"). To require КЕП you first identify with your own КЕП/УЕП.

## Before you start
- Warn people and give them a date: there is no refusal for them in advance.
- Integrations stop: every API key stops under the КЕП requirement; under the two-factor requirement keys of users without two-factor are refused.
- A person's КЕП/УЕП must carry the same tax number as their employee card; an empty number in the card is filled from the certificate. With another number the person gets "Ідентифікацію не виконано. Ідентифікаційний код не збігається із зазначеним у довіднику співробітників": use the right key or correct the card. A seal key is refused, a signature key is needed.

## Already filled in
The administrators-only option is inactive while the all-employees one is ticked. "Установити часовий ліміт на строк дії КЕП" sets 24 days at once.

## Steps
1. Tick the needed checkbox.
2. Confirm in the window ("Oк").
3. For КЕП, optionally set "Ліміт" from 1 to 365 days; without it the identification has no term.

## What it does not do
- Does not set anything up for the employees.
- There is no trial for one person: the КЕП switch acts on all employees, the one who turns it on included.
- Does not require anything from guests and from Schrift support.
- The "administrators only" option counts only current own positions with the role owner or administrator, not substitutes.

## What happens by itself and to others
- **Does not work when:** the person has no two-factor or no fresh КЕП identification - the company closes for them immediately and opens again as soon as they set it up.
- КЕП identification is valid for one sign-in: every browser and app asks separately, and asks again after signing out. In a browser where the person stays signed in it is not asked again until the "Ліміт" runs out, if one is set. File, cloud and hardware keys fit. Enabling it or setting or shortening the limit applies to people already signed in: whoever has no fresh enough identification in this sign-in is asked for it again. A change of the limit is saved without further questions.

## Limits
The employee list does not show who has two-factor on. Turning it on and off is recorded in the company's action journal (API `ListAuditJournal`; a paid tariff and the right "Історія змін у розділі Адміністрування"), so before switching the requirement on ask the employees.

## Undo
Untick the checkbox and confirm: sign-in works without the requirement again.

## Related
- usually next: `two-factor-own.md` - send it to employees
- instead: `corporate-login.md` - protection by your own identity provider
