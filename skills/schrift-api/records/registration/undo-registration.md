# Undo a registration

**Asks like:** зареєстрував з неправильним номером, отменить регистрацию документа, виправити дату реєстрації, де кнопка "Скасувати реєстрацію", як перереєструвати
**In short:** Number and date cannot be edited in place: undo the registration and register again. Neither way recalls a letter that was already sent.
**Not this:** take back a registration task not yet done -> `refuse-registration.md`.

## Where
- Way 1: document menu "Скасувати реєстрацію". Only while the company setting "Дозволити встановлення будь-якої дати та номера реєстрації документа" is on.
- Way 2, no setting needed: tab "Події" -> the registration action -> "Видалити подію", by the position that registered.
- API: `DeregisterDocument` (way 1). `CancelDocumentRegistration` is another action: it takes back the task.

## Who can
- Way 1: the owner of the document and whoever may assign tasks to that owner.
- Way 2: the position that registered.

## Before you start
- **Another way:** only a signature is missing: send it with "Надіслати документ" (it stands under "Додаткові підписи") or load a ready one with "Імпортувати підпис", without undoing the number. Rows can be added to the main route without undoing only after editing is opened and the signed content is changed: this takes the document out of "Зареєстровано", and all sign again (`../documents/edit-signed-or-registered.md`).
- The setting is off by default and also allows any registration date and number -> `../company/general-settings.md`.
- Way 2 is refused when a mailing task started by the registration is already done, when others see the document and the company time limit (24 hours by default) has passed (a position that may change "Загальні налаштування", by default only the owner of the company, is not limited), or for a signed document exchanged with a partner.
- Way 1 applies only to a registered document.

## Already filled in
none

## Steps
1. Press the action and confirm.
2. Register again with "Зареєструвати". No new registration task appears by itself: where a secretary or another position registers, only the owner can do it until the task is sent again with "Надіслати" in the block "Реєстрація" -> `who-registers.md`.

## What it does not do
- Way 1 does not recall the mailing that has started: recipients keep letters and tasks, tell them.
- Way 2 removes the mailing it started, but not letters already sent.
- Signatures stay: number and date are not signed. The exception is a number written into the file, or into the subject when the card is signed too: correcting it there breaks them.

## What happens by itself and to others
- The document returns to "Реєстрація" and can be edited if signatures do not forbid it.
- Way 2 gives the document a draft number again.
- The history keeps the trace; the correction is not invisible.

## Limits
Do not delete the document to hide a number: its number becomes free for another one.

## Undo
Register again; the previous number is taken only if it is still free.

## Related
- `register-document.md`
- `../documents/edit-signed-or-registered.md` - change the content without undoing the number
