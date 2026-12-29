# Number documents in your own format

**Asks like:** щоб номер був як 12-ВХ/2026, нумерация с января с единицы, продовжити паперовий журнал з номера 154, скільки нулів у номері
**In short:** The registration number format is set in each journal; the company setting "Кількість розрядів" sets the leading zeros, of registration numbers too. Turning on a yearly reset restarts from 1 that same day.
**Not this:** hold one number -> `reserve-number.md`.

## Where
- "Адміністрування" -> "Журнали реєстрації" -> journal -> tab "Формат нумерації": elements (number, journal index, department code), separators, periodic reset.
- "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> "Правила нумерації об'єктів системи": "Кількість розрядів" and prefixes.
- API: `UpdateJournalNumeration`.

## Who can
Journal format: whoever may change journals -> `journals.md`. Company settings -> `../company/general-settings.md`.

## Before you start
Decide on the reset before the last registration of the old year or after the first of the new one.

## Already filled in
A new journal: department code "-" journal index "/" number.

## Steps
1. Set the elements and check the example number (the preview reserves nothing).
2. To continue a paper journal, register the first document with the next number typed by hand (the journal must allow manual numbers): the next ones continue from it.

## What it does not do
- Without a reset numbers do not start over by date.
- A gap is not filled by itself.
- The next number is the largest one in the series plus one.

## What happens by itself and to others
- After a periodic reset is turned on, the next document gets 1 the same day, not in January. Turning the reset off again continues the old count for later documents, but numbers already given stay.
- Changing the journal's index can start the numbering from 1 again: the next number is looked for among numbers with the same index. To keep the count, type the next number by hand in the first document after the change (if the journal allows manual numbers). Returning the old index continues the old series; documents already registered keep their numbers.
- "Кількість розрядів" changes the leading zeros shown in every number, already registered documents included.
- A quarterly, monthly or daily reset does not include the year: next year numbers continue from the same period of this year.
- An incoming document made by hand needs the sender, the sender's number and its date; one with an external identifier, from a partner company or made by automation is created without them.
- A company setting can show the sender's number and date of incoming documents instead -> `../company/general-settings.md`.

## Limits
A taken number is refused.

## Undo
Change the format back for later documents; numbers already given keep their parts, only the leading zeros follow "Кількість розрядів".

## Related
- `journals.md`
- `register-document.md`
