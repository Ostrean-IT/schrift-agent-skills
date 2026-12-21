# Goals behind short questions -> Schrift capabilities

A short question names one mechanism; the person wants the goal behind it. Find the goal here, name it in one line and offer the capabilities that fit, each with how it is switched on. Every line below was taken from the Schrift help center (17.12.2026) and checked by the product owner; when the help center or an API answer says otherwise, follow them and tell the person. Before you promise a detail - a tariff, a default, a menu path - read the article.

Address base for every Source: https://help-ua.ostrean.com/shcua/ (the value after it is given; add `.md` for plain Markdown).

## "Reminders about unsigned documents / late tasks"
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
- **Daily email about today's tasks** - every day at the time the employee chooses, an email with the number of control tasks for today.
  - How to switch it on: employee profile, email notifications, "Контрольні задачі на сьогодні".
  - Source: -4, -12
- **Score and dashboards** - who is late and where documents stall, per position and department (see "Seeing what is going on without digging through folders").
  - How to switch it on: main menu "Аналітика".
  - Source: score, -1509480748
- **Your own AI checks and reminds** - an AI assistant working with an API key marked "Для ШІ" can look for stalled or near-deadline assignments ("Контроль доручень") and tell people.
  - How to switch it on: employee profile, tab "Мої посади" -> "Створення API ключа" -> mark "Для ШІ" ("Тільки для читання" is enough for checking).
  - Source: -1904621295
- **A nudge to the signer** - there is no separate built-in recurring mailing to signers. Send the signer a message in the document: on mobile it arrives at once as a push notification, by email once an hour if it is still unread. The daily "На сьогодні" summary of control tasks above also lists every overdue task.
  - How to switch it on: document, write a message to the signer.

## "Seeing what is going on without digging through folders"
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

## "Nothing leaves or is signed without a certain person's approval"
**Goal behind it:** a mandatory approver on the document route.
- **Mandatory stage in the signing route** - types "Підпис", "Погодження", "Віза", "Затвердження"; "Рев'ю" appears only if an admin enables "Додаткові типи підписів" (additional signature types) in company general settings.
  - How to switch it on: document creation form / "Процес підписання"; registration is possible only after the required signatures (incoming documents excepted).
  - Source: -40
- **Stage control** - the system refuses manual sending to a later stage until earlier stages are signed.
  - How to switch it on: company setting "Управління етапністю підписання та правилами автоматизації в документі" (off by default); exceptions need the right "Особливі права в документах".
  - Source: -15, -26
- **Lock ("замок") on required signatures** - in a template or rule the signer rows can be locked so users cannot remove them without the right.
  - How to switch it on: template "Жорсткі атрибути шаблонів" (fixed template attributes), or the lock in the signature row for users with the right.
  - Source: -20, 899539613
- **Rule action "Блокування документа"** - restricts changes until conditions are met; also a rule can forbid work with counterparties not validated.
  - How to switch it on: directory "Правила автоматизації" (automation rules), rule with trigger, condition, action; rules are created by the owner, an administrator or a custom role with that right.
  - Source: -48, 899539613, -47
- Not described in the help: one single "approval before sending outside" switch; the above are the building blocks.

## "Get a document signed by an outside party"
**Goal behind it:** the counterparty is not in Schrift.
- **Counterparty contact as a signer** - add the contact's signature in the creation form or "Деталі" -> "Процес підписання"; settings: any signature or only КЕП, wait term, auto-recall; import of an already made signature if the contact refuses to sign in Schrift.
  - How to switch it on: web app, signing process of the document.
  - Source: -32
- **Personal guest link for a contact** - the contact opens the document by link without an account. A contact with an email gets the link by email; to a contact without one you pass the link yourself, any way you like (an employee with the role "Зовнішні комунікації" can copy it). Without an email on the contact, anyone who has the link can read the document until the first email verification; to sign or write, the contact confirms an email with a 6-digit code. After that, opening the link from another device also asks for a code.
  - How to switch it on: add the contact to the document; the link comes with it.
  - Source: -29, -32
- **"Загальний доступ" (public link)** - one link for publishing or for a group of contacts: anyone who has it can read the document until the link is deactivated. Paid tariffs only.
  - How to switch it on: document -> "Загальний доступ" -> "Усі, хто має посилання".
  - Source: -29
- **"Шрифт.Підпис"** - free service, no company or account needed: upload files, sign with КЕП/УЕП, add signers by email, check the signature protocol.
  - How to switch it on: public.ostrean.com, "Підписати документ".
  - Source: -443962181
- **Intercompany / external communications** - enable the organization function and role "Зовнішні комунікації"; the counterparty may continue in Schrift ("Продовжити в Шрифт").
  - How to switch it on: org setting plus role.
  - Source: intercompany
- Also exchange channels with Вчасно, ПТАХ, СЕВ ОВВ (see accounting goal).

## "Work with an accounting or another system"
**Goal behind it:** exchange documents and data with other systems.
- **External API for accounting systems** - create documents by template, track changes (Documents/Changes, Documents/ByEvents), use external keys.
  - How to switch it on: tick the external API option on the "Акаунт компанії" page; which tariffs include it - read the "Тарифні плани" article (-19) before you answer; API key in the employee profile; for a working integration use a separate key on a regular staff position with template access.
  - Source: -44, -12, api, api-scenarios
- **M.E.Doc via ПТАХ** - exchange with counterparties on M.E.Doc (acts, invoices, waybills, contracts) through API.ПТАХ and a ПТАХ agent in Docker on the client PC.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> tab "Інтеграції" -> card "ПТАХ"; prerequisites (Windows 10+, Docker Desktop, company key) in the article; company admin rights.
  - Source: 1565648315
- **Вчасно** - connect with API key and ЄДРПОУ; default signer and responsible position.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з Вчасно" -> "Підключити"; a paid option is needed on the Вчасно side.
  - Source: 1012483370
- **СЕВ ОВВ** - government exchange; "Інтеграції" with fields "СЕВ ОВВ ID" and "Пароль".
  - How to switch it on: same "Інтеграції" tab; organization must have ЄДРПОУ.
  - Source: -45
- For the accounting system or ERP the person works in, do not name any specific product yourself; say: Schrift has a developed external API, and many clients quickly set up a good integration with their ERP themselves or with their own AI and the help center.

## "Documents fill in by themselves"
**Goal behind it:** less retyping.
- **Templates with content fields** - "Контент-поля" in a DOCX template pull system data (number, name, date, parties, counterparty data) and filled attributes into the file.
  - How to switch it on: directory "Шаблони документів" (owner, administrator, department administrator or a role with access); grant access to the template after creating it.
  - Source: -20
- **Prefilled parties and signing route in a template** - "Поле Сторони", signature route, registration and distribution preset.
  - How to switch it on: template settings.
  - Source: -20
- **Rule action "Змінити документ"** - applies a template, sets attributes, statuses, subject by formulas, adds parties automatically (for example on a document from an external system).
  - How to switch it on: directory "Правила автоматизації".
  - Source: 899539613, -48
- **Create and sign in one step** - with auto-registration. How to switch it on: not described beyond the creation form. Source: -40

## "Bring an incoming document into Schrift and route it for signing"
**Goal behind it:** incoming counterparty paper handled in one place.
- **From ПТАХ** - appears on the reception position in state "Підписання"; buttons "Надіслати", then "Прийняти"/"Відхилити"; "Скасувати задачу" removes the task.
  - How to switch it on: ПТАХ integration with "Посада для прийому вхідних документів" and "Підписант за замовчуванням".
  - Source: 1565648315
- **From Вчасно** - default signer for incoming and responsible position; counterparty card auto-created from ЄДРПОУ; history load "Завантажити документи за період з Вчасно".
  - How to switch it on: integration card in "Інтеграції".
  - Source: 1012483370
- **From email** - "Створення документа за імейлом": document created from a letter with attributes from a chosen template.
  - How to switch it on: mailbox in the employee profile; only users with role "Зовнішні комунікації" and a staff or acting assignment may integrate mail.
  - Source: -46
- **Rules for incoming** - automation rule can apply a template or set the owner (for example by signer email).
  - How to switch it on: "Правила автоматизації".
  - Source: 899539613, 1012483370

## "A person is away for a long time"
**Goal behind it:** work and notifications continue without them.
- **Delegation by assignment** - acting ("виконувач обов'язків") or referent for a period or permanently; access starts and ends automatically at the chosen time; roles and access level selectable.
  - How to switch it on: employee profile -> "Мої посади"; only staff-assignment holders delegate; admins can add or change assignments.
  - Source: -12, -17
- **Replace the signer or executor in an active task** - recall plus new task are created automatically.
  - How to switch it on: signer: current signer or anyone who can change the document; executor: modal "Зміна виконавця та терміну", needs right "Об'єкти - Дії".
  - Source: -37, -41
- **Alternative execution** - any one of several executors acts; a person can leave the group ("Вийти з групи") and notifications stop.
  - How to switch it on: signing process settings.
  - Source: -26
- **Email notification and status settings** - own interval and content; custom statuses.
  - How to switch it on: employee profile.
  - Source: -12

## "A document vanished: find it, restore it, see who did what"
**Goal behind it:** recover and trace.
- **Trash and restore** - deleted documents get status "Видалено"; actions "Відновити" and "Видалити остаточно".
  - How to switch it on: open the document or the filter "Видалено" in "Комунікації".
  - Source: -8, --
- **Search** - filters and universal search; full-text search from 3 characters, file text only on Premium.
  - How to switch it on: data search panel.
  - Source: copy-of
- **Events history** - "Події" tab: chronological history; "Показувати деталі змін" shows which parameters changed.
  - How to switch it on: document, "Події" tab.
  - Source: -7
- **Access reasons** - why a document is or is not visible (rejected or deleted documents drop out of journal-based access).
  - How to switch it on: not described in the help as a setting.
  - Source: -25, -3

## "Load existing lists instead of typing"
**Goal behind it:** employees, structure, counterparties in bulk.
- **Excel import of the organization structure** - download template, fill, upload; repeated import does not duplicate when external keys are used.
  - How to switch it on: organization structure; Владелец, Адміністратор or a configured role.
  - Source: -17
- **Bulk counterparty upload** - standard Excel template with contacts.
  - How to switch it on: counterparties directory, "Масове завантаження контрагентів".
  - Source: -22
- **API import of directories** - one batch call (ImportDictionaries) or single operations; suited for initial load and nightly sync.
  - How to switch it on: external API option plus API key.
  - Source: api, api-concepts, -44
- **Employee by email only** - convenient for import; access is given on registration or SSO login.
  - How to switch it on: employee card, email field.
  - Source: -18

## "Too many or too few notifications"
**Goal behind it:** the right signal reaches the right person.
- **Email notifications** - per user per company: new events (every 1 or 4 hours, only if the event is still unread) and "Контрольні задачі на сьогодні" (daily at the chosen time), or off.
  - How to switch it on: employee profile.
  - Source: -12
- **Silent vs notified sending** - sender can choose silent mode or notification; "Відстеження подій" (bell) makes events always arrive with a notification.
  - How to switch it on: when sending, and the bell icon in "Комунікації".
  - Source: -7, --
- **Work style and triage** - "Розібрати", "Відкладені", "Прочитати все і прибрати прочитані"; style chosen by each employee.
  - How to switch it on: "Комунікації".
  - Source: --
- **Mobile push** - the user may disable it. How to switch it on: mobile app settings. Source: -30
