# Reports: speed, execution, Score

**Asks like:** де звіти про виконання задач, як порахувати хто прострочує, мій Score що це, чому я бачу оцінки відділу, пропал раздел отчеты, рейтинг сотрудников за месяц
**In short:** The web app has no separate reports section: monthly scores are in "Аналітика" -> "Здоров'я процесів", other figures in dashboards. An employee sees not only "Мій Score": by default also the scores of the company and of its departments, and the rows of their own department and those below it.
**Not this:** how the number is made up, why it fell -> `how-score-is-counted.md`; own charts -> `dashboards-and-charts.md`; logged hours -> `../tasks/time-spent.md`.

## Where
"Аналітика" -> "Здоров'я процесів": "Уся компанія", "Підрозділ", "Посада", "Мій Score".
API: `GetEventsReport`, `GetTasksReport`, `GetTaskAccessesReport`, `GetCreatedEventsReport`, `GetQualityScore`, `DownloadQualityScoreExcel`, `GetQualityScoreWeights`. Reading speed and task execution have no ready screen of their own: use a dashboard.

## Who can
The section needs "Доступ до розділу Score". In "Здоров'я процесів" positions with "Аналітика: дані всієї компанії" see everybody; a department head sees the department and those below it. An ordinary employee opens the lists of documents and tasks only for their own positions, and the common figures name no positions outside their department and those below it. The sharing setting is changed with the right "Загальні налаштування", by default only the owner.

## Before you start
Premium, or the 90-day trial on Free and Pro.

## Already filled in
"Показувати співробітникам загальні дані" (company settings) is on.

## Steps
1. Choose the level and the month.
2. "Що підніме мій Score" shows where points are lost.
3. The button "xlsx" (hint "Завантажити посади в Excel"), only where positions are listed.

## What it does not do
- The score is monthly, 0-100 per position, not a picture of today.
- Turning the sharing setting off does not take away what rights already give.

## What happens by itself and to others
- The score of the company or a department is the plain average of the positions that have a Score, for a department with those below it. Groups: "80 і вище", "60–79", "40–59", "Нижче 40", "Без Score".
- The current month is recalculated during the day when something changed and fully every night.
- Overdue counts execution tasks that have a deadline and were given by another position: a task you set yourself does not count. In the current month each is judged by the executor and deadline it has now; closed months are not recalculated.
- A task stays overdue until it is closed: for an ordinary (not group) task the day of acceptance counts, not the day of the report; closing or cancelling it late does not remove the overdue.
- Those who see the company by right and department heads can see in the details the subjects of documents and tasks that they cannot open, within their secrecy level; the rest are only counted: "… документів приховано за рівнем доступу".
- A position scoring above the company threshold gets a monthly award.

## Limits
Closed months do not follow later changes of the data. Schrift itself may recount a closed month once when it changes the calculation rules, unless awards were given for it.

## Undo
none

## Related
- working schedule used for hours: `../company/working-time-and-deadlines.md`
