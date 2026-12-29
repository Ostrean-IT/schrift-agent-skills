# Invoices, receipts and payer details

**Asks like:** де взяти рахунок для бухгалтерії, змінити платника на рахунку, кому приходять рахунки, нужен акт выполненных работ, рахунок прийшов не тій людині, "Виберіть хоча б одну посаду, яка може отримувати вхідні від Шрифту"
**In short:** Invoices, history, the payer's details and the list of recipients are on the payments tab. Changing the payment currency to hryvnia removes card payment.
**Not this:** the plan itself -> `choose-tariff-and-pay.md`; automatic charges and debt -> `renewal-and-debt.md`; the company's name in Schrift -> `company-profile-and-address.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Нарахування та оплати". API: GetCustomerInvoiceRecipients, UpdateCustomerInvoiceRecipients, GetCustomerBillingSealedDocuments, UpdateCustomerBillingSealedDocuments.

## Who can
Seeing needs the right to see "Управління тарифом", changing payer details the right to change it (by default owner and administrator). Recipients and documents with the Schrift seal need the right to change "Загальні налаштування" (by default only the owner).

## Before you start
Enter the payer before ordering. An unpaid invoice that is not yet overdue is reissued by itself only when the change switches the payment currency; otherwise it keeps the old payer details.

## Already filled in
"Платіжна інформація" shows what was entered earlier, or "Не додано".

## Steps
1. Unpaid invoice: "Переглянути рахунок". Older ones: "Історія оплат та замовлень".
2. Payer: "Платіжна інформація" -> "Додати" or "Змінити": "Платник", "Адреса", "Місто", "Країна".
3. Recipients: "Розсилка рахунків / квитанцій"; saved at once, at least one must remain. While no valid recipient is set, the letters go to the company owners.
4. Invoices in hryvnia as incoming documents in Schrift: "Отримувати рахунки з печаткою в Шрифті" and the positions in "Посади з доступом до рахунків і актів". Acts: "Отримувати акти в Шрифті", "Щомісяця" (at first) or "Щокварталу"; "Планувати свій підпис акта" is on, and "Посада, що підписує акт з нашого боку" gets the act to sign. "Власник документа у вашій компанії" is optional. Press "Зберегти", also to switch off.

## What it does not do
- Documents in Schrift do not replace the e-mails: those keep coming. Receipts do not come as documents in Schrift: they are sent by e-mail, and the receipt of a paid invoice opens from its row in "Історія оплат та замовлень".
- A currency change does not recalculate past data.
- Acts are made only for paid hryvnia invoices, and only if switched on: for a period longer than a month - one for each ended month or quarter (the company setting), otherwise one when the period ends.

## What happens by itself and to others
- Switching to hryvnia: confirm "Перейти на валюту …?"; after that only bank transfer by invoice.
- **Sends a message:** on a currency switch an unpaid invoice that is not overdue is cancelled and the new one goes to the invoice recipients.
- Invoices that Schrift issues by itself, and all acts, are sent only from 07:00 to 19:00 Kyiv time, whatever the country; an invoice you order yourself and receipts are not delayed.
- **Sends a message:** the recipients also get the warnings about closing the company.

## Limits
A position can receive sealed documents only if it is active, has an employee, may communicate with other companies and its organization allows it. This holds for all three fields: the positions with access, the one that signs the act and the document owner. If any of them stopped fitting, "Зберегти" answers "Виберіть хоча б одну посаду, яка може отримувати вхідні від Шрифту", even when the positions with access are fine: replace the unfit one in each field (the optional owner can be cleared) or restore its conditions.

## Undo
Enter the old values again. Invoices already issued stay in the history.

## Related
- also: `renewal-and-debt.md`
- also: `choose-tariff-and-pay.md`
