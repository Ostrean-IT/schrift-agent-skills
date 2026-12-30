# Close the company or restore it

**Asks like:** як видалити компанію, закрити акаунт компанії, удалить фирму из Шрифта, компанія зникла зі списку, як відновити видалену компанію, "Компанію вимкнено", "Компанію не можна відновити"
**In short:** An owner marks the company for deletion; it closes for everybody at once and is deleted for good 14 days later. The 14 days are only for restoring, not for finishing work.
**Not this:** deleting your own login -> `../account/delete-own-account.md`; a button with the same name "Видалити акаунт" there deletes a person, here it deletes the whole company. Stop working with one counterparty -> `../partners/stop-contact.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію" -> "Видалення акаунта" -> "Видалити акаунт". Restoring: the company list, button "Відновити".
API: look for the operation in the OpenAPI file.

## Who can
Only a current owner of the company. Others with the right to change "Загальні налаштування" see the button but get "Позначити компанію для видалення може лише її власник."

## Before you start
- **Cannot be undone:** 14 days after closing, documents, files, mail and everything else of the company are deleted.
- Take the documents out first (`download-company-archive.md`): after the confirmation nobody can open the company. The archive holds only main document files and signature files: no tasks, chats, cards or additional files. In a company with encryption the encrypted files are not in it at all.
- Warn the staff and partners yourself.

## Already filled in
none

## Steps
1. Press "Видалити акаунт".
2. The window says the account will be deleted for good in 14 days. It does not say that access closes now. Press "Видалити".
3. You land in the company list.

## What it does not do
It does not delete people's own accounts or their other companies.

## What happens by itself and to others
- Nobody can open the company. Links with counterparties in Schrift are switched off; the ПТАХ connection is switched off. Webhooks of integrations are switched off and their undelivered events cancelled. Incoming mail is held; the exchange with Вчасно and СЕВ ОВВ and the calendar synchronization with Microsoft pause.
- **Sends a message:** the recipients of invoices get a letter with the date until which the owner can restore.
- Schrift also closes companies by itself: a demo about 30 days old (no restore); a free company nobody has worked in: warning on day 365, closed on day 441, deleted on day 455 (to keep it, sign in and work in it before the date in the letter); a company whose debt is a year old: warning on day 355, closed on day 365 (not before its 30 days of reading end), deleted 14 days later; a company whose only active user is its owner, when that owner deletes their own account (outside contacts with guest access do not keep it).
- **"Компанію вимкнено"** - the refusal to everybody, the owner too, who tries to work in a closed company, also from an old tab. First see whether the company list shows "Буде видалена остаточно" with a date: then it was marked for deletion, and an owner restores it (Undo). No such mark - Schrift closed the access or the encryption keys of the company are being replaced: ask in the company whether that is running and wait for it, otherwise write to support (`../account/ask-support.md`). An overdue payment alone gives another state: the company opens, first only for reading, after 30 days only for payment, users and the archive (`renewal-and-debt.md`).
- **Not on production yet:** the closing of reading after 30 days. Today a company with an overdue payment can be read until it is closed.

## Limits
Restoring is possible within 14 days. It is refused to an owner whose account another company has tied to itself. **"Компанію не можна відновити: у ній не залишиться власника, який може увійти":** restoring ends the assignments of all tied people, and no other owner with a current staff assignment would remain. The company stays marked and the 14 days go on. Ask the company that tied the accounts to release at least one owner - the hybrid flag in that person's card or the domain unticked in "Закріпити домени" (`../account/corporate-login.md`) - and press "Відновити" again before the date. In the company list other people see "Скасувати видалення може власник компанії".

## Undo
An owner presses "Відновити" next to the company (shown with "Буде видалена остаточно" and a date). Counterparty links come back unless changed meanwhile. Held mail appears; Вчасно, СЕВ ОВВ and calendar synchronization go on by themselves and catch up. The ПТАХ connection stays off until switched on again. Webhooks cannot be resumed: create them anew (`../api/webhooks.md`). Users whom another company has tied to itself get their assignments here ended. A company closed for debt is closed again unless the debt is paid, and one closed because nobody worked in it - unless somebody works in it.

## Related
- first: `download-company-archive.md`
- debt: `renewal-and-debt.md`
