# Can Schrift run on our own server

**Asks like:** чи можна поставити Шрифт на свій сервер, хочемо щоб дані були тільки у нас, можно установить на собственный сервер, чи є коробкова версія
**In short:** Ordinarily Schrift works as an online service. not verified: installation on the client's own server is offered only by a separate agreement under Enterprise - nothing in the product shows it, ask Schrift with the request below. The product has no self-service download for it.
**Not this:** the encryption agent, which does run on your computer but is only the key holder, not Schrift -> `install-encryption-agent.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Тарифний план" -> Enterprise card -> "Відправити запит". API: look for the operation in the OpenAPI file.

## Who can
Those who may change "Управління тарифом" (by default owner and administrator).

## Before you start
Say what is really needed. If the worry is that somebody else can read the data, encryption keeps the keys with you and needs no own server (`encryption-add-on.md`).

## Already filled in
none

## Steps
1. Press "Відправити запит" (a company with an individual plan has it on that plan's card); the window "Запит на тариф Enterprise" opens.
2. Fill "Кількість співробітників" and write that installation on your own server is needed.
3. Press "Надіслати запит". Schrift contacts you about terms.

## What it does not do
Sending the request changes nothing in the company and orders nothing.

## What happens by itself and to others
**Sends a message:** the request goes to Schrift.

## Limits
Price and terms are agreed individually; the card shows "Зв'яжіться з нами". Technical requirements of an own installation are not verified.

## Undo
none. A sent request has no cancel button; tell the person who answers.

## Related
- instead: `encryption-add-on.md`
- plans: `choose-tariff-and-pay.md`
