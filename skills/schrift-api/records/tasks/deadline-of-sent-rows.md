# A deadline counted for every sent row

**Asks like:** як задати термін підписання один раз, термін за замовчуванням 48 годин, змінив термін у рядку а в підписанта стара дата, срок подписания в шаблоне, срок считается в выходные
**In short:** Days set on a row, a rule or the company default give each sent task its date. Changing the date of an already sent signing row does not move the signer's task.
**Not this:** the deadline of an ordinary task -> `move-deadline.md`; late signer and recall -> `../signing/signing-deadline.md`.

## Where
"Термін підписання" in the expanded row; "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування": the default "Термін виконання задач підписання та реєстрації документів, передачі та списання цінностей" and "Рахувати терміни задач лише в робочий час".
API: the plan row operations of the document.

## Who can
Row: those who may edit the document's route. Company settings: the right "Загальні налаштування", change level; by default only the owner has it.

## Before you start
none

## Already filled in
The default is 48 hours; counting in working time is off.

## Steps
1. Set days or a date in the row (or in the rule row) before sending.
2. If the row is already sent: recall it, set the date, send again.

## What it does not do
- A signing deadline by itself sends the signer no message.
- A signing row of a document template has no deadline field: the company default applies.
- Changing the default does not move deadlines already issued.

## What happens by itself and to others
The task gets its date at sending. With "Рахувати терміни задач лише в робочий час" off, a row launched by its send button gets N times 24 hours from that moment, while automatic sending with a term of one day or more sets the N-th day at 17:00 Kyiv time in winter and 18:00 in summer. With it on, days are counted by the company working schedule.

## Limits
Holidays are not counted as non-working.

## Undo
Recall the row and send it again with another date -> `../signing/recall-from-signing.md`.

## Related
- working schedule: `../company/working-time-and-deadlines.md`
