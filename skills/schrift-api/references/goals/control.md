# Tasks, control and analytics

Goals about tasks and deadlines, meetings, analytics and Score, automation rules and the audit trail. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Giving and closing tasks

### "Give a task to a colleague"
**Goal behind it:** a job with a clear executor, owner and deadline.
- **Task** - executor, owner (accepts the result), subject; optional description, files, deadline, tags, access, "Високий пріоритет" (high priority); status "Чернетка" (draft) holds it back.
  - How to switch it on: "Створити" (create) -> "Задача" (task) -> "Створити"; any employee; a copy of a task also works.
  - Source: -42, -4, 905401367
- **From the phone** - required "Тема" (subject) and "Виконавець" (executor); owner defaults to the creator.
  - How to switch it on: mobile app, "Задачі" -> "Створити задачу".
  - Source: -30
- **Through a confirmer** - when "Вільна постановка задач" (free task assignment, on by default) is off and the author may not assign to this person, the task is created "На підтвердженні" (awaiting confirmation) with a confirming position.
  - How to switch it on: choose that status by hand in the creation window.
  - Source: -42, api-glossary
- Practice: [P12 An assignment with control of execution](../best-practices.md#assignments-and-control)

### "A to-do list for myself"
**Goal behind it:** my own work in the same place.
- **Own task** - I am executor and owner, no deadline needed, reminders set the dates; closed directly with "Закрити задачу" (close task).
  - How to switch it on: create a task for yourself.
  - Source: -4, -41
- **"Обрані" (starred)** - a star only I see; starred tasks are shown above the list.
  - Source: 905401367

### "Turn a document into assignments"
**Goal behind it:** what a document requires gets an executor and a deadline.
- **Distribution "До виконання" (for execution)** - creates a task with subject, deadline, assigner and executor; listed in the document block "Розсилка документа".
  - How to switch it on: row type "До виконання" in the document distribution.
  - Source: -28, -4
- **Before or after registration** - "До виконання" in "Процес підписання" (signing process) blocks registration until done; in "Розсилка та резолюції" it starts at registration.
  - How to switch it on: document plan; also templates and rules.
  - Source: -26
- **Stages** - the next stage starts when the previous one's tasks are done or cancelled.
  - How to switch it on: drag rows or field "Черговість" (order) in the distribution; protected rows need "Особливі права в документах" (special rights in documents).
  - Source: -28
- **Linked task** - from tab "Задачі" of the document; the document counts as fully processed when all linked tasks are done.
  - How to switch it on: tab "Задачі" -> "+ Пов'язана задача" (linked task).
  - Source: -14, -42, -27
- **By a rule** - action "Створити задачу" (create task) with executor and owner; formula "Реєстраційний номер" (registration number) puts the number into a distribution task.
  - How to switch it on: automation rule.
  - Source: 899539613
- Practice: [P12 An assignment with control of execution](../best-practices.md#assignments-and-control), [P27 Meeting minutes with follow-up assignments](../best-practices.md#assignments-meetings-and-recurring-work)

### "The director puts resolutions on incoming mail"
**Goal behind it:** a manager decides who does what with an incoming document.
- **"До розгляду" (for consideration) and "Резолюція" (resolution)** - the row makes a task; the resolution closes it and sends the document on "До виконання", "До відома" (for information) or "До розгляду".
  - How to switch it on: distribution row "До розгляду", for example at registration.
  - Source: -28, -24
- **Draft resolution** - a referent prepares it, the manager confirms in one click.
  - Source: -28
- Practice: [P7 A manager's resolution on an incoming document](../best-practices.md#incoming-documents)

### "Who accepts the result, and when is a task closed"
**Goal behind it:** trust style or a mandatory check.
- **Direct close by the executor** - final comment and file; the owner is notified and can "Відновити роботу" (resume work).
  - How to switch it on: "Закрити задачу"; only while subordination is off. The help's "налаштування субординації" (subordination settings, also "підтримка субординації посад") is this group: "Вільна постановка задач" (free task assignment) and free communication are its parts (product owner, 17.12.2026).
  - Source: -41
- **Two-step close** - "Відзвітувати про виконання" (report completion) -> "На розгляді" (under review) -> owner "Прийняти результат" (accept) or "Відхилити" (reject); mandatory with subordination.
  - Source: -41, -4
- Practice: [P12 An assignment with control of execution](../best-practices.md#assignments-and-control)

### "The executor needs more time"
**Goal behind it:** deadlines move openly.
- **"Запитати перенесення терміну" (request a deadline change)** - new date and a mandatory reason; the owner accepts, rejects or "Встановити інший" (sets another).
  - How to switch it on: task card, by the executor.
  - Source: -41
- Practice: [P12 An assignment with control of execution](../best-practices.md#assignments-and-control)

### "Hand a task to someone else (vacation, overload)"
**Goal behind it:** the work goes on with a realistic deadline.
- **Change of executor** - "Зміна виконавця та терміну" (change of executor and deadline) suggests a new date.
  - How to switch it on: task field "Виконавець" -> "Підтвердити"; right "Об'єкти - Дії" (objects - actions); with subordination also the owner or a position that may assign to the owner.
  - Source: -41, -42
- Practice: [P22 Replacement of an absent employee](../best-practices.md#hr-documents-absences-and-personal-files)

## Staying on top: today, reminders, boards

### "Reminders about unsigned documents / late tasks"
**Goal behind it:** people sign and complete tasks on time.
- **Signing deadline per signature** - each signature gets a deadline (date/time or number of days from the actual send, fractions allowed).
  - How to switch it on: web app, document "Процес підписання" (signing process) -> "Додаткові налаштування підпису" (additional signature settings); changeable by the document owner and those with the right to change it.
  - Source: -26
- **Auto-recall when time runs out** - checkbox "Відкликати з підписання після завершення терміну" (recall from signing after the deadline) withdraws the unsigned request.
  - How to switch it on: same place, tick the checkbox.
  - Source: -26
- **Company default deadline and working-hours counting** - default deadline for sign/visa/approval/approve tasks (the help gives 2 days) and checkbox "Рахувати терміни задач лише в робочий час" (count deadlines in working time only).
  - How to switch it on: "Акаунт компанії" (company account) settings; who can open it: the owner, an administrator or a custom role with that right.
  - Source: -15
- **Overdue marking and "Запитати стан виконання" (ask for status)** - an overdue task is marked "Прострочена" in red and the executor gets an automatic notification; the owner of a task in "В роботі" can ask the executor for status.
  - How to switch it on: overdue marking is automatic per the help; status request is done from the task as its owner.
  - Source: -41
- **Personal reminders on a task** - puts the task into the "На сьогодні" (for today) list at a chosen day/time; employees or contacts can be added to a reminder with or without notification.
  - How to switch it on: web app, task -> reminders; details in the "Деталі" tab.
  - Source: -43
- **Daily email about today's tasks** - every day at the time the employee chooses, an email with the number of control tasks due by the end of today, overdue ones included - so while a task stays overdue, the email reminds of it again every day. Each employee switches it on for themselves; it goes only to someone active in the company within the last day.
  - How to switch it on: employee profile, email notifications, "Контрольні задачі на сьогодні".
  - Source: -4, -12
- **Score and dashboards** - who is late and where documents stall, per position and department (see "Seeing what is going on without digging through folders").
  - How to switch it on: main menu "Аналітика".
  - Source: score, -1509480748
- **Your own AI checks and reminds** - an AI assistant working with an API key marked "Для ШІ" can look for stalled or near-deadline assignments ("Контроль доручень") and tell people.
  - How to switch it on: employee profile, tab "Мої посади" -> "Створення API ключа" -> mark "Для ШІ" ("Тільки для читання" is enough for checking).
  - Source: -1904621295
- **The deadline reminds by itself** - when a signing or other task with a deadline reaches it, the executor gets a notification in Schrift; a task without a deadline gets none. So the first step is a signing deadline on each row (or in the template).
- **The deadline set once, in days, in the template or route row** - a plan or template row keeps its deadline as a number of days; when the row is sent - by the "Надіслати" (send) button or by auto-sending ("автонаправлення") - the task gets its date by itself, nobody sets it by hand each time. A row sent by the button gets exactly N × 24 hours; auto-sending counts to 15:00 UTC of the N-th day; with working-time counting on, both count N working days. A date instead of days makes the deadline the same either way.
  - How to switch it on: the deadline field of the plan or template row; auto-sending of the row.
  - Source: -15 ("Рядки плану і шаблону", "Надсилання рядка вручну й автонаправленням")
- **A nudge to the signer** - there is no separate built-in recurring mailing to signers. Send the signer a message in the document: it reaches them as a new event; a mobile push and an e-mail while it is unread come as the signer's own settings allow (push may be off, e-mail every 1 or 4 hours or off - [Too many or too few notifications](notifications.md#too-many-or-too-few-notifications)), so do not promise a channel or a time. The daily email about today's tasks above counts every overdue task too - the only built-in repeat after the deadline; offer it, do not drop it.
  - How to switch it on: document, write a message to the signer.
- Practice: [P13 Escalation of overdue work](../best-practices.md#assignments-and-control)

### "What do I have to do today"
**Goal behind it:** nothing that needs me is forgotten.
- **"Контрольні" (control tasks)** - tasks with an active reminder, or in work where I hold a key role; a counter next to "Задачі".
  - How to switch it on: "Задачі" -> "Контрольні"; on the phone the same switch in "Задачі".
  - Source: -4, -30
- **"На сьогодні" (for today) and plan by day** - due or reminded today; date filter in "Всі задачі" (all tasks) with a count per day and "Термін не встановлений" (no deadline).
  - How to switch it on: "Задачі", date button above the feed.
  - Source: -4
- **In the calendar** - tasks with a deadline and reminders with an exact time appear in the Calendar grid.
  - How to switch it on: automatic.
  - Source: -41

### "Remind me to do something at the right moment"
**Goal behind it:** a check, a call or a letter happens on the planned day.
- **"Нагадування" (reminder)** - any number per task, for me or a colleague; on the day the task comes into focus and into "На сьогодні"; moving its date puts non-urgent work aside without losing it.
  - How to switch it on: on the task (the button is not named in the help); all reminders of a task are in tab "Деталі" (details).
  - Source: -43, 905401367
- **On a document or chat** - a reminder there creates a personal child task "До виконання" or joins the existing one.
  - Source: -42, -4

### "Prepare for a talk with a colleague"
**Goal behind it:** see everything open with this person.
- **Person in a reminder** - add an employee or contact, with or without notification; then pick the person in the key-role filter above the feed.
  - Source: -43, -4
- **My outgoing tasks with this person** - "ФІЛЬТРИ" (filters): "Напрямок" (direction) "Вихідні" (outgoing), "Статус" "В роботі", "Виконавці" (executors).
  - How to switch it on: "Задачі" -> "ФІЛЬТРИ".
  - Source: copy-of

### "See at a glance at which stage every task is"
**Goal behind it:** spot stuck work and overloaded people.
- **"Канбан-дошка" (Kanban board)** - columns "Чернетка", "На підтвердженні", "У роботі", "Виконана" (done) with counts and sub-columns for custom statuses; filters by direction, type, tags, "Мої фільтри" (my filters).
  - How to switch it on: "Задачі" -> left panel "Канбан-дошка"; web only.
  - Source: -1759596962
- **Drag a card** - changes the status of "Виконання" (execution) tasks; if an action is needed its window opens.
  - Source: -1759596962
- **Export to Excel** - the task list goes to xlsx.
  - How to switch it on: xlsx button on the top panel.
  - Source: -1759596962

### "A big project split into many tasks"
**Goal behind it:** see what is in progress, done or overdue in one project.
- **Tags as projects or epics** - there is no separate "epic" object; filter by tags in the list and on the board.
  - How to switch it on: agree on tags, add them; block "Теги" (tags) in the left panel.
  - Source: 905401367, -35
- **Saved views and links** - "Зберегти як новий фільтр" (save as new filter); "Пов'язана задача" (linked task) and graph "Зв'язки" (links).
  - Source: 905401367, -4

### "Seeing what is going on without digging through folders"
**Goal behind it:** manager control and overview.
- **Analytics dashboards** - templates "Здоров'я процесів", "Де гальмує підготовка документів", "Огляд документів", "Сьогодні", "Потік задач", "Робота з документами по місяцях"; per-document diagnostics (steps, participants, event log).
  - How to switch it on: main menu "Аналітика"; included in Premium, Free/Pro get a 90-day trial from the first opening by any employee; creating dashboards needs the right to change the Score report.
  - Source: -1509480748
- **Score / process health** - 0-100 per position per month, health of company or department; owner, admin and positions with company Analytics rights see everything, a department head sees their department, an employee sees "Мій Score".
  - How to switch it on: "Аналітика" -> "Здоров'я процесів"; company setting "Показувати співробітникам загальні дані"; indicator weights in the company account.
  - Source: score, -15
- **"Контрольні" filter in Tasks** - tasks with a valid reminder, or in "В роботі"/"На підтвердженні" where you hold a key role; key-role avatars above the feed.
  - How to switch it on: web app, "Задачі", filter "Контрольні".
  - Source: -4
- **Search and filters** - saved filters ("Мої фільтри") by direction, type, status, attributes.
  - How to switch it on: web app, data search panel.
  - Source: copy-of
- **AI "Контроль доручень" (assignment control)** - your own AI assistant spots stalled or near-deadline assignments.
  - How to switch it on: an API key marked "Для ШІ", read-only ("Тільки для читання") is enough; created in the employee profile, tab "Мої посади" -> "Створення API ключа".
  - Source: -1904621295

## Calendar and meetings

### "Schedule a meeting and see when everyone is free"
**Goal behind it:** one slot that suits colleagues and outside people.
- **Calendar event** - any number of participants, including external contacts; busy/free timeline; "Місце проведення" (venue), "Опис" (agenda), files; others see a private meeting only as "Зайнято" (busy).
  - How to switch it on: "Календар" -> click a slot in the grid.
  - Source: 184613143
- **One card per meeting** - tabs "Події" (history and chat), "Файли", "Задачі" (tasks), "Зв'язки" (linked documents).
  - Source: 184613143
- Practice: [P27 Meeting minutes with follow-up assignments](../best-practices.md#assignments-meetings-and-recurring-work)

### "A weekly meeting that repeats"
**Goal behind it:** a regular slot that does not drift.
- **Recurring event** - keeps local time after the summer/winter time change.
  - How to switch it on: block "повторення" (recurrence) in the event form.
  - Source: 184613143
- Practice: [P28 Recurring assignments](../best-practices.md#assignments-meetings-and-recurring-work)

### "Separate calendars: per position, project, payments"
**Goal behind it:** see the right plan and share only part of it.
- **Calendars** - one per position automatically; additional ones (project, "Платіжний календар" (payment calendar)) with colours and show/hide.
  - How to switch it on: "+" in block "Календарі" (calendars); any employee.
  - Source: 184613143
- **Share one calendar** - with users, positions, departments, work groups.
  - How to switch it on: "Календарі" -> hover the calendar -> "Відкрити доступ" (open access).
  - Source: 184613143

### "Not enter meetings twice - Microsoft Teams"
**Goal behind it:** one schedule in both systems.
- **Teams calendar sync** - both ways (default) or one way; new events can get a Teams link; earlier events are not moved.
  - How to switch it on: "Календар" -> "Зовнішні календарі" (external calendars) -> "Підключити новий акаунт" -> "Додати календар"; tariff not described in the help. If Microsoft asks for an administrator's consent, the client's IT must grant the Microsoft 365 administrator consent (product owner, 17.12.2026).
  - Source: 184613143

## Analytics and Score

### "Where documents and tasks get stuck"
**Goal behind it:** see delays, the slowest steps, what is overdue now.
- **Dashboards** - "Сьогодні" (today) shows open tasks by risk; a click on a bar opens the documents behind it; periods from a month to all time.
  - How to switch it on: main menu -> "Аналітика"; Premium, Free/Pro 90-day trial; without the Score report right only "Здоров'я процесів" opens.
  - Source: -1509480748
- **Why this document took so long** - time with executors, approval, signing, idle; steps and event log.
  - How to switch it on: click a row in a dashboard table.
  - Source: -1509480748

### "My own report or chart for the management"
**Goal behind it:** the numbers our company looks at.
- **Own dashboard** - "+ Картка показника" (KPI card), "+ Графік" (chart), "+ Таблиця" (table); "Загальний" (shared) shows it to colleagues.
  - How to switch it on: "Аналітика" -> "Дашборди" -> "+ Створити"; right to change the Score report.
  - Source: -1509480748

### "How on time does each person work"
**Goal behind it:** a fair measure for motivation and coaching.
- **Score** - 0-100 per position per month: tasks on time, signing speed, reading speed, activity, documents without idle; "Хто і де втрачає бали" (who loses points), "Що підніме мій Score" (what raises my Score).
  - How to switch it on: "Аналітика" -> "Здоров'я процесів"; Premium or trial.
  - Source: score, schrift
- **Weights** - sum 100%, 0 switches an indicator off; from the current month on.
  - How to switch it on: "Налаштування компанії" (company settings) -> "Ваги показників «Здоров'я процесів»"; an administrator with that right.
  - Source: score, -15

### "Deadlines count in working days only"
**Goal behind it:** a 2-day deadline set on Friday evening does not fall on Sunday.
- **"Рахувати терміни задач лише в робочий час"** (count deadlines in working time only) - with "Графік роботи" (work schedule; default Mon-Fri 09-13, 14-18); holidays are not counted yet; analytics always uses the schedule.
  - How to switch it on: "Загальні налаштування" (general settings), under "Термін"; the owner, an administrator or a custom role with that right.
  - Source: -15, -1509480748

### "Our own AI watches deadlines and reports"
**Goal behind it:** routine checks without a person spending time.
- **Read-only AI routines** - morning briefing, "Контроль доручень" (assignment control), a weekly report, a settings audit.
  - How to switch it on: API key "Для ШІ" with "Тільки для читання" (read only); the schedule is set in the AI itself.
  - Source: -1904621295
- **AI writes to executors** - into the task feed that the deadline is near or passed; its actions are in "Історія змін" (change history).
  - How to switch it on: a key without "Тільки для читання".
  - Source: -1904621295
- Practice: [P13 Escalation of overdue work](../best-practices.md#assignments-and-control)

## Automation rules

### "Signers, routes and access appear by themselves"
**Goal behind it:** the document's data decides its route.
- **Automation rule** - trigger + condition (for example amount, region, type "Договір" (contract)) + action (signer, access, template, status, task); results roll back when the condition stops ("Зворотна дія" (reverse action)).
  - How to switch it on: directory "Правила автоматизації" (automation rules), status "Активне" (active); the owner, an administrator or a custom role with that right.
  - Source: -48, -51, -1376258795
- **Turning a rule off ("Неактивне")** - keeps the rule, not its open results: at the next automation pass over each document its signing rows without a valid signature, sending and SEV OVV rows and events are removed; once the rule is "Активне" again, the next pass creates them anew. Tell the user before the switch (the skill's "Checks at the moment of a change").
  - How to switch it on: the status badge in the rule header, or `UpdateAutoRule` through the API.
  - Source: API documentation (UpdateAutoRule); automation cleanup in the Docum code (22.12.2026)
- **Route rebuilds itself** - at creation or when data change.
  - How to switch it on: automatic; manual update in the document by its owner or editors.
  - Source: 827971532
- Practice: [P11 Approval above an amount threshold](../best-practices.md#procurement), [P1 Contract approval sheet](../best-practices.md#contract-work)

### "One table instead of dozens of rules"
**Goal behind it:** route by project, region or counterparty and change it in one row.
- **"Таблиці" (tables) and "Функції" (functions)** - a table maps data to people; rules read it through functions; access to a table can be given to an accountant.
  - How to switch it on: the menu path is not described in the help.
  - Source: 53834441, -48
- **Attribute of a directory value** - for example "Регіон.Відповідальний" (region's responsible) as the addressee.
  - How to switch it on: rule condition or addressee formula.
  - Source: -49
- **"Лише один результат"** (one result only) - one person when several match.
  - Source: 899539613

### "Incoming from Вчасно gets the right owner"
**Goal behind it:** our signer owns the document, not a general mailbox.
- **Owner by our Вчасно signer** - a rule with the formula "Наш підписант Вчасно за email" (our Вчасно signer by email).
  - Source: 1012483370, 899539613
- **"Не визначати власника за email"** (do not set owner by email) - for general addresses.
  - How to switch it on: Вчасно integration settings of the organization.
  - Source: 1012483370
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)

### "Nobody switches off the rules in a document"
**Goal behind it:** required steps stay in place.
- Close goal: a certain person must approve every document - [signing.md](signing.md#nothing-leaves-or-is-signed-without-a-certain-persons-approval).
- **"Управління етапністю підписання та правилами автоматизації в документі"** (stage control and rules in the document) - users cannot switch rules off in a document.
  - How to switch it on: company general settings; exceptions need "Особливі права в документах".
  - Source: 717510934, -15
- **"Універсальне блокування"** (universal block) - blocks a document until fields are filled.
  - Source: 53834441

### "Change rules safely and see why one failed"
**Goal behind it:** test without harm, find the cause yourself.
- **Draft and order** - "Неактивне" (inactive) rules are ignored; drag rules to set the order.
  - Source: -48, 717510934
- **Pause all automation** - by an administrator, or by the system on loops; everyone sees a banner.
  - How to switch it on: the button is not named in the help.
  - Source: -48
- **Logs** - "Журнал правила" (rule log) and the counter "Документів з помилками налаштування" (documents with setup errors).
  - Source: -48, 717510934

### "Apply a changed rule to existing documents"
**Goal behind it:** old documents follow the new logic.
- **"Масове перерахування правил"** (bulk rule recalculation) - for filtered documents; also a one-time bulk action.
  - How to switch it on: "Документи" on a selection, or "Правила автоматизації".
  - Source: -48
- **Full reset of one document** - hard-update to what the rules say.
  - How to switch it on: a user with the right to change rules.
  - Source: 827971532

## Audit trail, valuables and service

### "Who did what and when"
**Goal behind it:** a trace that cannot be argued with.
- **Events** - every action is an event; "Задача змінена" (task changed) shows was -> became; "Показувати другорядні події" (show secondary events) gives the full history.
  - How to switch it on: tab "Події" (events).
  - Source: -7, copy-of
- **Integration or AI as the author** - the event names the employee and the API key.
  - Source: api, -1904621295
- **Company settings history** - "Історія змін" (change history), read-only.
  - How to switch it on: "Акаунт компанії"; owner, administrator or custom role; paid tariffs.
  - Source: -15, -6

### "Shared information is not deleted later"
**Goal behind it:** what colleagues saw stays as it was.
- **Edit/delete limit** - the author may change it only within a term (default 1 day).
  - How to switch it on: "Загальні налаштування".
  - Source: -15

### "Keep track of company valuables"
**Goal behind it:** laptops and keys are where they should be.
- **Transfer with confirmation and inventory** - the receiver confirms; inventory tasks yearly by default.
  - How to switch it on: "Загальні налаштування" -> "Задачі інвентаризації цінностей" (inventory tasks).
  - Source: -9, -15
- **Transfer block** - a move needs the blocker's permission.
  - Source: -9
- Practice: [P9 Staff change: an employee leaves or moves](../best-practices.md#hr-documents)

### "Is our encryption agent working"
**Goal behind it:** know its state and what happens if it stops.
- **"Стан агента" (agent status)** - connection, key expiry, failure reason; people keep working while it is off.
  - How to switch it on: http://localhost:5014 on the agent computer.
  - Source: schrift-encryption-1, schrift-encryption

### "Manage tasks and rules from our own system"
**Goal behind it:** an integration drives tasks.
- **External API** - tasks, reminders, approvals, automation rules.
  - How to switch it on: external API option and an API key.
  - Source: api-scenarios, api-operations

### "Hide the overdue-payment banner"
**Goal behind it:** the team is not alarmed while payment is on its way.
- **Payment information** - the owner or an administrator enters it.
  - How to switch it on: exact path not described in the help.
  - Source: -19

### "Get new people going quickly"
**Goal behind it:** a short start.
- **Onboarding** - guide, support chat, a test company.
  - Source: -24
