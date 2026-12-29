# Save a usual selection and open it in one click

**Asks like:** зберегти фільтр, щоб кожен раз не налаштовувати, мої фільтри, сохранить выборку, фільтр задач або пошти, фильтр сам поменялся
**In short:** "Мої фільтри" keeps your conditions for you only, but while a saved filter is open every change of a condition is written into it at once, with no save button and no undo.
**Not this:** one-off search -> `find-documents.md`; grouping the whole company sees -> `tags.md`; a file for accounting -> `export-list.md`.

## Where
- "Документи" -> the field of conditions -> "Мої фільтри"; also in the left panel. The same in "Задачі"; in "Пошта" the block is inside the filter window. No bulk way and no common company filter here.
- API: look for the operation in the OpenAPI file.

## Who can
Everyone whose role allows actions, for themselves; a read-only role cannot save or change a filter.

## Before you start
Set the conditions first. If a saved filter is open, leave it: "Скинути фільтри" or a click on a group of conditions in the left column of the window.

## Already filled in
A name with a number is proposed.

## Steps
1. Choose the conditions.
2. Press "+" ("Зберегти як новий фільтр") beside "Мої фільтри" and give the name.
3. To rename or delete it, open it and use "Перейменувати" or "Видалити".

## What it does not do
- The text of the search line is not saved.
- It is not visible to colleagues. To give a selection to a colleague, send the page address: they see the rows they have access to and can save their own. A relative period goes into the address as fixed dates, so tomorrow the link still shows today's dates.

## What happens by itself and to others
- "Today", this week, month and year, and "Без змін понад 3 місяці" (6, 12), are counted again every time you open it; another chosen day or range, and dates in the amount, validity and own fields, stay as set.
- **Does not work when:** you want to keep the current period, for example 1-31 December chosen in December: a range equal to today or to the whole current week, month or year is saved as "this month" and in January shows January. Save it after the period has ended, or keep the page address: there the dates are fixed.
- Changes of an open saved filter are saved by themselves; the "back" arrow does not stop it.
- Documents, tasks and letters keep separate lists of filters.

## Limits
Empty conditions are not saved.

## Undo
There is no undo for a changed filter: set the conditions back by hand or make a new one. A deleted filter is made again.

## Related
- usually first: `find-documents.md`
- usually next: `export-list.md`
