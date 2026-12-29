# How Score is counted and its weights

**Asks like:** як рахується Score, одна прострочена задача, а оцінка впала, плитка Активність порожня на початку місяця, як змінити ваги показників, почему прошлый месяц не пересчитался, за что сняли баллы
**In short:** Score is a monthly 0-100 figure of a position made of five weighted indicators. An indicator without data does not lower it: its weight passes to the others.
**Not this:** where to see the scores and who sees whose -> `reports.md`.

## Where
- "Аналітика" -> "Здоров'я процесів": the tiles of the indicators; "Задано" is the weight set, "Фактично" the weight really used.
- Weights: the button "Налаштувати ваги" on the same screen, or "Ваги показників «Здоров'я процесів»" in the company settings.

API: `GetQualityScore`, `GetQualityScoreWeights`.

## Who can
Weights: the right "Загальні налаштування", change level; by default only the owner has it.

## Before you start
none

## Already filled in
Weights: incoming tasks on time 30, signing speed 20, reading speed 15, activity 15, documents without idle time 20.

## Steps
1. Open the month and the position and look which tile is low.
2. Compare it with the scale:
   - "Виконання вхідних задач у строк", by the share of overdue tasks: none - 100, up to 5 % - 60, up to 15 % - 30, more - 0. One overdue task of two or more gives at least 30; one of one gives 0.
   - "Швидкість підписання документів", average working hours from task to signature: up to 4 - 100, up to 12 - 60, more - 0.
   - "Швидкість прочитання", average working hours to read: up to 4 - 100, up to 8 - 40, more - 0.
   - "Активність", compared with the company average, by tasks where the position has a key role and by events it created: above half - 100, above a tenth - 60, less - 0.
   - "Рух документів без простою", average working hours when no step of a document runs, charged to the document's owner: up to 4 - 100, up to 12 - 60, more - 0.
3. To change weights enter whole numbers that give 100 together; 0 switches an indicator off.

## What it does not do
- **Does not work when:** it is the 1st to the 7th of the current month: activity, on-time tasks and reading are not counted yet, and their weight goes to signing and idle time. "Рахується з 8-го числа місяця" is not a fault.
- A single signature within 4 hours or a single short idle time gives no index, and neither does fast reading of five events or fewer: the tile then has no data. A single slow signature does count: 60 or 0.
- Tasks without a deadline and tasks you set yourself do not count -> `reports.md`.
- Pauses under 15 minutes and deleted or rejected documents are not idle time.

## What happens by itself and to others
- An overdue task counts in every month it stays in work, so one left open lowers the figure month after month.
- A position with no data at all has no Score.
- New weights change everybody's current month at once.

## Limits
New weights act from the current month; closed months and awards already given do not change.

## Undo
Set the former weights again.

## Related
- an old overdue task lowers the current month: `../tasks/cancel-or-refuse-task.md`
- working hours used in the scale: `../company/working-time-and-deadlines.md`
