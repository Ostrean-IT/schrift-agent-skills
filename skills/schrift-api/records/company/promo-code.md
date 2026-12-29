# Use a promo code

**Asks like:** де ввести промокод, знижка не застосувалася, ввести купон на тариф, як прибрати промокод, пропала скидка
**In short:** A code is entered while ordering or added to an unpaid invoice. "Застосувати" on the order page only recalculates the sum; placing the order (card payment or invoice) with another code replaces the company's current code, even if you never pay.
**Not this:** choosing the plan -> `choose-tariff-and-pay.md`.

## Where
Order page: field "Промокод" -> "Застосувати". For an unpaid invoice: "Акаунт компанії" -> "Нарахування та оплати" -> "Застосувати промокод". API: look for the operation in the OpenAPI file.

## Who can
The right to change "Управління тарифом" (by default owner and administrator).

## Before you start
Note which code is applied now (shown with "Застосовано промокод …"): an order with a new one replaces it, and only one works at a time.

## Already filled in
The company's active code, if there is one.

## Steps
1. Type the code and press "Застосувати"; letter case does not matter.
2. Check the sum before paying.

## What it does not do
Clearing the field and applying only removes the discount from this calculation; it does not switch the company's code off, and an order placed with the empty field still gets that code.

## What happens by itself and to others
- On an unpaid invoice the invoice is cancelled and a new one with the code is issued.
- **Sends a message:** the new invoice goes to the invoice recipients.
- An expired code is switched off by itself.

## Limits
A refused code gives one of: "Промокод не знайдено", "Промокод не активний", "Термін дії промокоду закінчився", "Промокод діє лише під час першого переходу на платний тариф". A code cannot be added to an unpaid invoice once its term has passed or while the company is blocked. A demo company cannot pay, so no codes there.

## Undo
The web app has no button to drop the company's code: it is replaced by an order with another code or ends by itself when its term is over; otherwise ask support. A replaced code comes back only if it is entered again while it can still be applied.

## Related
- also: `choose-tariff-and-pay.md`
- also: `invoices-and-payer-details.md`
