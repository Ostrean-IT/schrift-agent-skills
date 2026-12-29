# Change the dates of an assignment

**Asks like:** продовжити призначення, змінити дату закінчення, призначити з майбутньої дати, продлить назначение, закінчився термін і людина втратила доступ, не змінюється дата початку
**In short:** The end can be moved while the assignment has not ended; after that, in the web app, only a new one is created (the API can reopen it -> `end-assignment.md`). A start date moved into the past is silently not applied.
**Not this:** end it today -> `end-assignment.md`; change the level -> `change-employee-access-level.md`; dates of a stand-in -> `change-or-end-substitution.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> tab "Призначення" -> "Редагувати призначення"; or the same icon in "Організаційна структура" on the position.
- API: `UpdateAssignment`; a call without the end makes the assignment endless. No bulk way in the web app.

## Who can
The same people as for assigning, see `assign-person-to-position.md`; the current staff assignment of another owner who has an account can be changed only when 14 days have passed since a new assignment was made on that position after the owner last used the system; waiting alone is not enough -> `owner-role.md`.

## Before you start
- **Does not work when:** the assignment has ended, or the employee or the position is archived: there is no edit icon.
- The start can be edited only while the assignment was not used in work with documents.
- The start is not later than the end: "Період виконання заданий невірно".
- The new period does not touch another staff (or acting) assignment of the same position.

## Already filled in
The current dates, level and roles. An empty "Кінцева дата" means no end.

## Steps
1. Press "Редагувати призначення".
2. Change "Початкова дата" or "Кінцева дата". Both hold a date **and a time**: access closes at that minute, so set the end of the working day, not only the day.
3. Press "Зберегти".

## What it does not do
- A new start is applied only if it is in the future. So a future assignment cannot be moved to start now: delete it ("Видалити призначення", possible while it was never used) and create a new one from now.
- The type is not changed: end the assignment and create another.
- An invitation is not sent when a future start comes: invite the person then.

## What happens by itself and to others
- A future assignment is marked "Ще не вступило в дію" and starts by itself.
- At the end time access closes by itself with all consequences of `end-assignment.md`.
- **Sends a message:** about a minute after saving, a person with an account gets a letter about the changed assignment, with its new end date. So a planned last day is known to them at once: talk to the person before saving.
- More letters come one day before the end and at the end.
- API keys made in the assignment get the new term.

## Limits
- Prolonging is checked against the user limit of the Free tariff.
- Shortening the last staff owner's assignment is refused: "У компанії має бути завжди хоча б одне штатне призначення активного співробітника з роллю Власник".

## Undo
Put the former end back before the assignment ends; after the end, in the web app, only a new assignment helps.

## Related
- to stop now: `end-assignment.md`
- after the end: `assign-person-to-position.md`
