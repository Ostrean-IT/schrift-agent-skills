# Limits of the free tariff

**Asks like:** що входить у безкоштовний тариф, перевищений ліміт подій, не можу запросити ще людину, не завантажується файл, чи безкоштовно назавжди, скільки контрагентів можна додати, закінчилося місце на платному тарифі
**In short:** The free tariff limits users, events per month and storage. "Events" are not documents but every message, send, signature and other history record of all employees together.
**Not this:** work blocked for an unpaid invoice -> `renewal-and-debt.md`; a demo company -> `start-free-or-demo.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Тарифний план". The cards show the current numbers and the use so far. API: look for the operation in the OpenAPI file.

## Who can
Seeing the tab needs the right to see "Управління тарифом" (by default owner and administrator).

## Before you start
The standard free plan is 5 users, 500 events a month and 5 GB; check the card, Schrift can change these numbers.

## Already filled in
none

## Steps
1. Open the tab and compare the use with the limits.
2. Either free room (below) or move to a paid plan: `choose-tariff-and-pay.md`.

## What it does not do
- The free tariff has no end date: the event count starts anew every month.
- The number of counterparties is not limited on any tariff.
- Reading is not limited by these counts: documents stay open.
- Paid features are not in the free plan, among them: access by a link for anyone, connection history ("Історія підключень") and change history ("Історія змін"), analytics reports, search inside file contents, department administrators, a second own organization, own web address, AI tag suggestions, encryption.

## What happens by itself and to others
- Fewer than 100 events left: a warning "Вами використовується безкоштовний тарифний план. Ліміт кількості подій закінчується."
- At the event limit, actions that create records are refused for the whole company ("Перевищений ліміт кількості створених подій …") until the counting period ends (the calendar month, or the billing period while one runs) or a paid plan. The action is not saved.
- Users: employees with an account and a current assignment, plus invited people whose invitation has not expired. One too many gives "Перевищений ліміт кількості користувачів …". End an assignment or withdraw an invitation.
- Storage counts every copy of a file separately, also the same file added to several documents.
- An upload that does not fit is refused with "Файл не завантажено: він не вміщується в обсяг тарифу …". Files already there stay readable, and files Schrift saves by itself (incoming mail, exchange, copies) are not refused. On Pro and Premium an upload over the included storage is not refused: every extra block (normally 50 GB) is added to the invoice.

## Limits
Analytics has one trial of 90 days per company. In the web app, analytics reports stay closed on the free and Pro plans even during the trial.

## Undo
none. Limits are not a change.

## Related
- upgrade: `choose-tariff-and-pay.md`
- end assignments: `../people/end-assignment.md`
