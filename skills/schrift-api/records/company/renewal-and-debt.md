# Automatic renewal, saved card, overdue payment

**Asks like:** чому все заблоковано, не можу підписати бо борг, списали гроші самі, як прибрати картку, оплатив а попередження висить, зникли документи і видно тільки Адміністрування
**In short:** When payment is overdue, everybody can still read but cannot create anything. Coming, not on production yet: after 30 days of the block documents close for reading too, and only payment, users and the archive stay open. Reporting a payment only hides the warning; access returns when the money is received.
**Not this:** free-plan limits -> `free-tariff-limits.md`; ordering a plan -> `choose-tariff-and-pay.md`; receipts and payer -> `invoices-and-payer-details.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Нарахування та оплати". The warnings at the top of the screen have "Перейти в акаунт". API: look for the operation in the OpenAPI file.

## Who can
Paying, removing the card and reporting a payment need the right to change "Управління тарифом" (by default owner and administrator). Other employees ask them.

## Before you start
Cards work only for payment in euro. With automatic payment on, the saved card is charged at the start of each period; otherwise an invoice is issued.

## Already filled in
none

## Steps
1. Overdue, in hryvnia: pay the invoice already issued by bank transfer from the letter it came in (while the company is blocked, the tab hides "Переглянути рахунок", and the red warning has only "Перейти в акаунт"). While the payment is overdue, a new paid order by invoice is refused, also after the block, although the screen lets you choose a plan.
   Overdue, in euro: "Перейти до оплати" pays by card, or transfer.
   If the company fits the free plan and does not intend to pay: the free plan can still be taken while blocked, which cancels the overdue invoices and returns access (`free-tariff-limits.md`, `choose-tariff-and-pay.md`).
2. Remove a card: block "Дані платіжної картки" -> "Видалити" -> "Видалити карту?". It cannot be undone; automatic charging stops and invoices are issued instead.
3. Report a transfer before the block: "Повідомити про оплату" in the warning (the warning of a blocked company has no such button), fill "Сума" and "Дата оплати", press "Надіслати".

## What it does not do
"Повідомити про оплату" does not pay, confirm or postpone anything: it tells Schrift the sum and date of your transfer and hides the warning for all employees.

## What happens by itself and to others
- An invoice is to be paid within 7 days; then the warning is shown for 5 days, and on day 12 the company is limited. An individual plan may have other terms. A part payment is not enough: the receipt letter names the remainder and the date to pay it by.
- The warning: "Оплачений період використання тарифного плану завершився. …".
- **Not on production yet:** the two stages below. Today a blocked company sees "Оплата прострочена, і ми, на жаль, змушені обмежити використання системи. …": sending, signing, messages, moving to the bin and deleting a file are refused and paid features close, but reading stays until the company is closed.
- **Stage 1, the first 30 days of the block:** everybody reads and downloads by their rights, all changes are refused, also final deletion from the bin and deleting your own message: "Послуги не оплачено, тому зміни недоступні. …". The warning names the date when the work closes. A company already blocked when the stages start gets its 30 days from that day.
- **Stage 2, after it:** documents, tasks, chats and search close for reading too. The web app keeps the company profile with payment and the archive, and the employees, each for those who have the right; other people see "Доступ обмежено" with one button, "Виберіть компанію": it opens their own account, where another company can be chosen. The phone and desktop apps show one screen; payment and the archive are in the web app. Mail, calendar synchronization, the exchange with Вчасно and СЕВ ОВВ, auto rules and delayed sending pause; what has piled up is processed after the payment, and messages whose time passed long ago are sent by hand.
- In a company with encryption stage 2 does not come: stage 1 lasts until the company is closed.
- In both stages an employee can be deactivated or blocked and an invitation withdrawn, but nobody can be invited, activated, unblocked or deleted. Guests read what is open to them but cannot sign or write (`../signing/outside-signer.md`).
- A failed automatic charge shows "Під час автоматичного платежу сталася помилка. …": update the card or pay again.
- Paying more than about 10 days after the block starts a new period from the payment day.
- A debt a year old (the letter about the block names the date) closes the company, but not before its 30 days of reading end; 14 days later it is deleted (`close-or-restore-company.md`); a warning letter comes about 10 days before closing to the recipients of invoices, not to every administrator. If the money is only late, write to Schrift support: a delay may be asked for but is not promised.

## Limits
An invoice whose term has passed cannot be paid by the card button of that invoice: pay in euro through a new card payment, or transfer.

## Undo
Access returns after the payment is registered, without signing in again; it can take about a minute. A removed card is added again as a new one.

## Related
- ordering: `choose-tariff-and-pay.md`
- closing: `close-or-restore-company.md`
