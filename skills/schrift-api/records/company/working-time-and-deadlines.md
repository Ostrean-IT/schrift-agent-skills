# Working schedule and deadlines counted in working time

**Asks like:** як налаштувати робочий графік, щоб терміни не йшли у вихідні, задача прострочена в неділю, поменять часы работы компании, свята не враховуються
**In short:** The company sets its working days, hours and time zone, and can have task terms counted only in working time. Terms already set do not move.
**Not this:** a person's own reminder or meeting time -> calendar; other company rules -> `general-settings.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Загальні налаштування": "Графік роботи", "Рахувати терміни задач лише в робочий час", "Термін виконання задач підписання та реєстрації документів, передачі та списання цінностей".
API: UpdateCustomerSettings.

## Who can
Changing needs the right to change "Загальні налаштування" (by default only the owner).

## Before you start
Public holidays are not part of the schedule: a holiday on a working weekday counts as a working day.

## Already filled in
Monday to Friday, 09:00-13:00 and 14:00-18:00, Kyiv time. Counting in working time is off. The common term for signing, registration and tasks to transfer or write off valuables is 48 hours (a stocktaking has its own term, 240 hours).

## Steps
1. In "Графік роботи" tick the days, set the intervals ("Додати інтервал" for a break) and "Часовий пояс".
2. Switch "Рахувати терміни задач лише в робочий час" on, if terms should skip non-working time.
3. With it on, the common term is entered in working days or working hours; hours must be shorter than a working day.
4. Press "Зберегти".

## What it does not do
- Does not move deadlines already set.
- Does not change a term given as an exact date.

## What happens by itself and to others
- On: 24 hours means one working day, and a term of "N days" falls on the N-th working day at 15:00 or at the end of that day.
- Analytics and the process health score always count working time by this schedule, even with the checkbox off.

## Limits
At least one working day and one interval. At most 10 intervals ("Додати інтервал" then disappears). They must not overlap; 00:00-24:00 can only be the single one. An end earlier than the start means a night shift.

## Undo
Restore the old values and save. Deadlines set meanwhile keep their dates.

## Related
- also: `general-settings.md`
