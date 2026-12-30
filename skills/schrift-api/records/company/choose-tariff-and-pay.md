# Choose a tariff and pay

**Asks like:** як купити платний тариф, оплатити карткою, виставити рахунок на юрособу, перейти на безкоштовний, сколько это стоит
**In short:** Choosing a paid plan and ordering switches it at once and starts the payment term, before any money arrives (in a blocked company the plan starts only when the card payment goes through). An unpaid order limits the whole company about 12 days later, even if the previous plan was paid.
**Not this:** automatic charges, overdue payment -> `renewal-and-debt.md`; finding an invoice or changing the payer -> `invoices-and-payer-details.md`; encryption -> `encryption-add-on.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Тарифний план". API: look for the operation in the OpenAPI file.

## Who can
The right to see "Управління тарифом" opens the tab; ordering needs the right to change it (by default owner and administrator).

## Before you start
- Pro and Premium have no limit of employees and events and include 100 GB (Pro) or 300 GB (Premium) of storage; Enterprise storage has no limit. The card shows the current numbers.
- Prices are on the plan cards and in "Повний опис тарифу"; the sum to pay is shown before confirming. When Schrift changes the prices or limits of a plan, a company already on it keeps its own until it changes the plan.
- An unpaid invoice whose term has not passed stops a change (an overdue one is cancelled by a card payment or the free plan): "У вас є несплачений рахунок. Будь ласка, оплатіть його спочатку."
- Once the payment is overdue, "Банківський переказ" cannot order a new invoice: pay the one already issued (`renewal-and-debt.md`). A card payment in euro and the free plan still work, also the whole time while the company is blocked, in the web app.

## Already filled in
The period is shown ("Період, який оплачується") and cannot be picked: normally a month or the rest of the paid period. The price per user counts employees with active assignments in the previous billing period. The unused part of the previous paid plan is credited.

## Steps
1. On the plan card press "Вибрати".
2. Optionally add "Шифрування" or a "Промокод".
3. Pay: "Платіжна карта" (only for payment in euro) or "Банківський переказ" (an invoice is sent by email; in hryvnia this is the only way). Put the invoice number into the transfer.

## What it does not do
Ordering is not paying: a transfer counts when the money arrives. "Повідомити про оплату" only reports the transfer to Schrift and hides the warning.

## What happens by itself and to others
- **Sends a message:** the invoice and a letter about the changed plan go to the invoice recipients, or to the owners if none are chosen.
- "Вибрати" on the free card asks "Перейти до Шрифт Free?"; "Перейти" applies at once and the paid features close at once. It is refused while encryption is on, with more than one own organization, department administrators, too many users or events (last 30 days), files over the free storage, or an unexpired unpaid invoice.
- Enterprise: "Відправити запит" opens "Запит на тариф Enterprise"; sending it changes nothing, Schrift contacts you.

## Limits
An individually agreed plan cannot be changed on screen: send a request. If it has an end date, the company then passes by itself to the next agreed plan or the standard one set by Schrift; with more employees than that plan allows it is blocked instead, with the same restrictions as for a debt (`renewal-and-debt.md`).

## Undo
There is no cancel button for an order. Another plan cannot be chosen while its invoice is unpaid and its term has not passed; contact support.

## Related
- next: `renewal-and-debt.md`
- discount: `promo-code.md`
- free limits: `free-tariff-limits.md`
