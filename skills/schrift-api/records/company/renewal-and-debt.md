# Automatic renewal, saved card, overdue payment

**Asks like:** чому все заблоковано, не можу підписати бо борг, списали гроші самі, як прибрати картку, оплатив а попередження висить
**In short:** When payment is overdue, everybody can still read but cannot create anything. Reporting a payment only hides the warning; access returns when the money is received.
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
- After it: "Оплата прострочена, і ми, на жаль, змушені обмежити використання системи. …". Sending, signing, messages, moving to the bin and deleting a file are refused; paid features close. Reading, final deletion from the bin and deleting your own message stay.
- A failed automatic charge shows "Під час автоматичного платежу сталася помилка. …": update the card or pay again.
- Paying more than about 10 days after the block starts a new period from the payment day.
- A debt a year old (the letter about the block names the date) closes the company, 14 days later it is deleted (`close-or-restore-company.md`); a warning letter comes about 10 days before closing to the recipients of invoices, not to every administrator. If the money is only late, write to Schrift support: a delay may be asked for but is not promised.

## Limits
An invoice whose term has passed cannot be paid by the card button of that invoice: pay in euro through a new card payment, or transfer.

## Undo
Access returns after the payment is registered. A removed card is added again as a new one.

## Related
- ordering: `choose-tariff-and-pay.md`
- closing: `close-or-restore-company.md`
