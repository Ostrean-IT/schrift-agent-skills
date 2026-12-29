# Agree the text before the final signing

**Asks like:** спочатку обговорити текст а потім підписувати, щоб дрібні правки не злітали погодження, этап рецензирования договора, что такое рев'ю, після зміни файлу все злетіло
**In short:** "Рев'ю" is a first round for agreeing the text, placed before the main signatures. A change of the file breaks review marks too, but the review row keeps the old one as history and offers to mark again.
**Not this:** the final consent -> `kinds-of-mark.md`; what a change does to signatures -> `signatures-after-change.md`.

## Where
Web app: "Процес підписання" -> "Додати" -> "Рев'ю"; also a template and an automation rule. API: a plan row, look for the operation in the OpenAPI file.

## Who can
Switching the kind on: the right "Загальні налаштування" (by default only the company owner), block "Додаткові типи підписів та розсилки документа". Adding the row: as any route row -> `send-for-signing.md`.

## Before you start
"Рев'ю" is off in a new company.

## Already filled in
none

## Steps
1. Add review rows for those who check the text.
2. Send them; agree the text and the files.
3. Then send the signature rows.

## What it does not do
- A review mark is not a signature and does not replace one.
- **Does not work when:** you send rows by hand without stage control - the review then does not hold the signatures.
- A review mark broken by a change does not hold the signatures, even with "Автонаправлення" on.
- Editing files that are not for signing breaks nothing.

## What happens by itself and to others
- Review rows stand in their own part before the main one; "Автонаправлення" sends them first.
- After a change of the signed files the broken mark stays as history: the row still reads "Підписаний", with the hint "У документі відбулися зміни, що впливають на стан підписів" and the compare icon, not "Підпис недійсний". So "Підписаний" on a review row does not prove that the person saw the last version: look for the hint.
- A broken review is not asked again by itself, even with "Автонаправлення" on: send the row with its button.

## Limits
One person may have one review row and one main signature row.

## Undo
"Відкликати" an unsigned review -> `recall-from-signing.md`; delete a row that is not needed.

## Related
- final stage order: `order-and-stages.md`
