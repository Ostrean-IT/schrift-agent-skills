# Start for free; a demo company

**Asks like:** як почати безкоштовно, хочу спробувати Шрифт без грошей, як створити ще одну компанію, где взять тестовую компанию, моя тестова компанія зникла, потренуватися і нічого не зламати, чи можна вести особисті папери одній людині
**In short:** A new company can be created from the company list; a demo company with sample data is offered there too. The demo is deleted after about a month and cannot be restored; the days left are named only inside the demo itself ("Тестова компанія буде активною ще днів: …").
**Not this:** filling a new company with people and structure -> `../people/set-up-new-company.md`; what the free tariff limits -> `free-tariff-limits.md`.

## Where
Company list in the main menu at the top (not the avatar menu) -> "Створити компанію" or "Створити тестову компанію". The demo also: avatar menu -> "Гід використання Шрифт" -> "Створити компанію із тестовими даними". API: look for the operation in the OpenAPI file.

## Who can
Any user signed in with an ordinary account. With a sign-in through the company's single sign-on the two buttons are not shown. An account that a company has tied to itself cannot create another company.

## Before you start
- Registering without a pending invitation creates a first company by itself, named "Компанія". Look at the company list before creating one more.
- A person who was invited accepts the invitation instead of creating a company.
- Do real work in a real company, never in the demo.
- One person can use a free company alone, for private documents and tasks.

## Already filled in
The demo company comes with sample data. The language of the new demo is that of the company you are in.

## Steps
1. Open the company list.
2. "Створити компанію" opens the account site, where the company is filled in. "Створити тестову компанію" builds the demo and opens it in a new tab.

## What it does not do
- A demo company does not become a real one and cannot be paid for.
- A new company does not take over people, documents or settings of another one.

## What happens by itself and to others
- **Cannot be undone:** a demo company is closed about 30 days after creation and deleted the next day. No letter is sent and it cannot be restored.
- A free company that nobody has been online in gets a warning after a year, is closed about two and a half months later and deleted 14 days after that.
- A company with an unpaid tariff is eventually closed too: `renewal-and-debt.md`.

## Limits
One person can own at most 5 free companies; the next one is refused with "Перевищено ліміт володіння безкоштовними компаніями (5)".

## Undo
A company created by mistake is closed by its owner: `close-or-restore-company.md`.

## Related
- next: `../people/set-up-new-company.md`
- limits: `free-tariff-limits.md`
- paid plan: `choose-tariff-and-pay.md`
