# Own charts and dashboards

**Asks like:** як зробити свій дашборд, графік для керівника, чому в колеги інші цифри, цифри на графіках не змінилися, где застревают документы и кто дольше всех подписывает, нет раздела аналитика, отчет по расписанию на почту
**In short:** "Аналітика" holds ready and own dashboards. Numbers depend on who is looking, and a new dashboard is seen only by its author until it is made common.
**Not this:** monthly scores of positions -> `reports.md`.

## Where
Main menu "Аналітика" -> "Дашборди": the list with "Загальні", "Мої", "Неактивні" and "Шаблони", and the button "Створити".
Ready templates: "Здоров'я процесів" -> `reports.md`; "Сьогодні" - open tasks by risk, "Що горить", "Кому передати"; "Де гальмує підготовка документів" - who signs longest and which documents took longest, last 3 months; "Огляд документів" - number and amount for the current month, by type for 12 months; "Потік задач"; "Робота з документами по місяцях".
API: `ListAnalyticsDashboards`, `GetAnalyticsDashboard`, `CreateAnalyticsDashboard`, `UpdateAnalyticsDashboard`, `CopyAnalyticsDashboard`, `DeleteAnalyticsDashboard`.

## Who can
- See: the right "Доступ до розділу Score", which every position has by default through the role "Користувач, Score".
- Create, copy, change, delete: also "Аналітика: дані всієї компанії" (by default the owner and administrators). Only the author changes or deletes one, not the owner or an administrator; others with both rights copy it. The author is a position, not a person: whoever holds that position now can change it.
- With "Аналітика: дані всієї компанії" figures cover the whole company up to the viewer's secrecy level, and their details can show the subject and number of documents the viewer has no access to; such a row does not open the object, a task has the hint "Немає доступу до об'єкта".

## Before you start
Premium includes it; Free and Pro have a 90-day trial from the first opening by any employee. From day 30 a banner counts the days left, only for those who may open "Загальні налаштування"; after the trial the section stays under "…" with an invitation to Premium. If the section is missing (look under "…" too), someone with the right to change "Організаційна структура та Співробітники" ticks the role "Користувач, Score" in the person's assignment.

## Already filled in
A new or copied dashboard is private. The period is "Період: як у віджетах": each widget has its own until you choose one for all.

## Steps
1. Press "Створити", add a "Картка показника", a "Графік" or a table; every change is saved at once, and before the first one the dashboard exists only in your browser. To rework a template or a colleague's dashboard, "Зберегти як" makes your own copy.
2. Click a column, segment or row: the list of documents or tasks behind it opens and the other widgets are filtered; "Скинути вибір" clears it.
3. To show colleagues, press "Редагувати" (its author or a superadmin), open "Властивості" and tick the box for everybody in the company (Загальний): it is then seen by everybody in the company who has the section.

## What it does not do
- It is not sent on a schedule: no mailing of reports was found.
- Without "Аналітика: дані всієї компанії" figures count only the viewer's own positions' objects, so totals differ between colleagues.
- Templates are not changed; save a copy.
- A filter does not touch a widget without that field: it says "Не фільтрується за: …".

## What happens by itself and to others
- **Does not work when:** you expect the figures to renew themselves: a dashboard opened again within an hour shows the earlier figures. Press "Оновити" or reload the page; the newest changes may still take a few minutes to arrive.
- The period, filters and selection are in the page address: a link shows a colleague the same view of a dashboard open to them, with figures by their own rights.

## Limits
- Chosen values of common filters are not saved in the dashboard.
- A widget fails when it needs more than 4 breakdowns, 1 000 values in one, 10 000 cells or 20 seconds: narrow the period or add a filter.

## Undo
- **Cannot be undone:** deleting a dashboard after the confirmation.
- **Another way:** "Деактивувати" hides it from the lists without deleting; it stays under "Неактивні".

## Related
- access of a position: `../people/missing-section-or-button.md`
