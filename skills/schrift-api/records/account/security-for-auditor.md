# Is our data safe: what to tell an auditor or partner

**Asks like:** чи безпечно тут тримати договори, що відповісти аудитору, може техпідтримка бачити наші документи, где хранятся данные, є сертифікат ISO?, хто заходив у нашу компанію, чи відповідаєте GDPR
**In short:** Without the paid Schrift Encryption, authorized Schrift support staff can enter the company and see its data, in administrator mode also change it. Into an encrypted company support cannot enter.
**Not this:** protecting your own account -> `two-factor-own.md`; requiring protection from employees -> `require-two-factor.md`; setting up encryption -> `../company/encryption-add-on.md`.

## Where
- Certificates and data protection statements: the Help Center ("Хелп-Центр" in the avatar menu).
- Company protections: "Адміністрування" -> "Акаунт компанії" -> "Безпека" and "Інтеграції".

## Who can
Anyone may read the Help Center; the tab "Безпека" is changed with the right to change "Загальні налаштування" (by default only the owner), SSO in "Інтеграції" with "Налаштування інтеграцій" (by default owner and administrator).

## Before you start
Find out what exactly is asked: certificates, where the data is, who can read it, or how access inside the company is limited.

## Already filled in
none

## Steps
1. Who outside can read: support can enter a company without encryption; an entry is made with a stated reason. While support works in the company, its actions are signed as "Техпідтримка Шрифт".
2. What support cannot do: delete the company, create, restore or download backups, download the document archive or files as ZIP, switch encryption ("Недоступно для техпідтримки").
3. Who inside can read: access to documents is given by participation, roles and journals.
4. Sign-in protection: two-factor, КЕП identification, SSO.
5. not verified: the help center says the data is on servers in Germany, encrypted with AES-256, copied to several separate servers, sent over TLS 1.2 or higher, and that the service complies with GDPR; for a written confirmation ask Schrift support (`ask-support.md`).
6. not verified: the help center links ISO/IEC 27001:2022 certificates, check the date on the file or ask support: https://g.ostrean.com/?c=GdllQXmBFkuNgH-xmvNBnw&tab=files&
7. Who did what: on a paid tariff the owner and administrators see "Історія підключень" (people, devices, places) and "Історія змін" in the "Адміністрування" menu ("Історія змін" is also a tab of the company account). Wrong passwords and codes, sign-in blocks, two-factor and password changes of employees are in the company's action journal, read through the API (paid tariff, right to see "Історія змін у розділі Адміністрування").

## What it does not do
- Support entries are not shown in the company's connection history; do not promise that the company gets a notice when support enters.
- An administrator cannot hand an employee card already linked to an account over to another account.
- **Another way:** in a company with SSO an owner or administrator can change the person's sign-in e-mail (an owner's only another owner; not for a person allowed to sign in without SSO or active in another company); it ends their sessions and stays in the history (`../people/change-employee-email.md`).

## What happens by itself and to others
Company settings changed by support are written to "Історія змін" under its own signature. In a company with Schrift Encryption support does not enter at all; this also holds while encryption is being switched on or off.

## Limits
Schrift Encryption is a paid addition. The weak point that stays on your side is the user's device and account.

## Undo
none

## Related
- usually next: `../company/encryption-add-on.md`
- usually next: `require-two-factor.md`
- usually next: `ask-support.md`
