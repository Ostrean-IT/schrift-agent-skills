# Sign in with the corporate account (SSO)

**Asks like:** вхід через Microsoft Azure, что такое SSO и нужно ли оно нам, підключити SSO, вход по корпоративной учётке, "Для цієї компанії потрібен вхід через SSO", всі раптом не можуть зайти через SSO, закріпити співробітників за компанією, чи можна закріпити чужий домен, вхід для продавців і водіїв без корпоративної пошти, не налаштовано SSO-авторизацію
**In short:** The company connects its identity provider (Azure or Auth0). Once it is switched on, password sign-in to the company is closed to employees at once, including the person who switched it on; only people with the hybrid flag keep it.
**Not this:** "Продовжити з Google" at sign-in is a personal way of signing in, not company SSO; two-factor requirement -> `require-two-factor.md`.

## Where
- Setup: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з сервісом SSO". The tab is shown only to those who may also see "Управління тарифом".
- Exception for one person: employee card -> "Активувати гібридну авторизацію (без SSO) для співробітника" (shown only after SSO is on).
- In the same integration, changed by the owner only: "Закріпити облікові записи за компанією".
- Employees: sign-in page -> "Single sign-on (SSO)".

## Who can
The right to change "Налаштування інтеграцій" (by default the owner and the administrator). The hybrid flag needs the right to change "Організаційна структура та Співробітники".

## Before you start
- What it gives: one corporate sign-in managed at your provider and, with the tie, employees who cannot change their sign-in e-mail or join other companies. Every employee needs an account at the provider.
- Not needed only to close access for a leaver: ending the last assignment closes the company at once without SSO -> `../people/end-assignment.md`. Not needed only for a stronger sign-in: two-factor or КЕП can be required without it -> `require-two-factor.md`.
- An application registered at your provider: you need "Провайдер SSO", "Domain URI", "Client ID", "Client Secret".
- According to the help center, in Microsoft Entra ID (Azure) these are: App registrations -> Application (client) ID = "Client ID"; Endpoints -> OpenID Connect metadata document = "Domain URI"; Client credentials -> the Value of a new client secret = "Client Secret"; Authentication -> platform Web with the redirect address https://accounts.ostrean.com/sso-callback. In Auth0 they are in Applications -> Settings.
- Make sure your own account exists at the provider, otherwise you may lose access. Give the hybrid flag to one more administrator for the case when the provider does not work.

## Already filled in
A new setting is saved switched off. Editing keeps it on or off as it was.

## Steps
1. Fill the fields and save; the provider data is checked ("Не вдалося зберегти налаштування SSO: …"); a refusal leaves the stored setting as it was. The metadata address it speaks of is the field "Domain URI". "…сервіс SSO не повернув метадані OpenID Connect за цією адресою": give the whole metadata document address, one that opens without sign-in. "…належать різним доменам або тенантам": use the address of your own tenant and the matching "Провайдер SSO".
2. Press "Увімкнути". It works at once, without a confirmation window.
3. Where someone must keep password sign-in, turn on the hybrid flag in their card.
4. Employees choose "Single sign-on (SSO)" and give the company domain name or numeric id ("Виберіть компанію"). An added employee needs no invitation: at the first sign-in the person confirms the e-mail with a 6-digit code and the Schrift account is created by itself.
5. To tie accounts, the owner ticks domains in "Закріпити домени" and saves. A domain appears there only after somebody with it has signed in through SSO; public mail domains (gmail.com, ukr.net) never appear, so people with such addresses cannot be tied. Any other domain can be ticked, a partner's too: its ownership is not checked.

## What it does not do
- SSO alone does not forbid changing the sign-in e-mail -> `../people/change-employee-email.md`.
- Disabling a person only at the provider stops new SSO sign-ins; to close Schrift sessions already open, end the assignment.
- Saving alone does not start SSO.
- It does not create employees: a person whose e-mail is in no current employee card is refused ("Обліковий запис для входу через компанію не знайдено. Зверніться до адміністратора компанії.").
- Guests and API keys are not forced to use SSO.

## What happens by itself and to others
- **Opens access:** everybody whom the provider lets in under the e-mail of an employee card enters; sessions with a password are refused ("Для цієї компанії потрібен вхід через SSO").
- A person signed in through SSO sees only this company; to reach other companies they sign in the usual way. They cannot create a new company from this sign-in.
- The tie holds only people with active access to this company, an address on a ticked domain and no hybrid flag. Anywhere in Schrift they cannot create, restore or join other companies, accept earlier invitations or change their sign-in e-mail; another company inviting them, even their own employer, gets a refusal that does not name yours. Companies they are already in and guest access stay. It lifts at once when their access here ends or the tie, the domain or SSO is switched off.

## Limits
- **Does not work when:** the client secret has expired at the provider - then nobody enters through SSO until a new one is saved. The sign-in page says "Вхід через компанію тимчасово недоступний. Спробуйте пізніше." or "Помилка автентифікації через SSO. Спробуйте пізніше", the same as when the provider itself is down: check the secret first, waiting does not help. Its term is watched only at the provider.
- "У зазначеній компанії не налаштовано SSO-авторизацію або такої компанії не існує": the domain name or number typed in "Виберіть компанію" is wrong, or SSO of that company is not saved or not switched on. Check what you typed; the administrator checks that "Увімкнути" was pressed. While SSO is off, sign in the usual way.

## Undo
"Вимкнути" in the same place: password sign-in works again, and sessions opened only through SSO are refused. It takes somebody who can still enter the company - through SSO or with the hybrid flag; if nobody can, write to Schrift support (`ask-support.md`).

## Related
- usually next: `../people/change-employee-email.md`
- instead: `require-two-factor.md`
