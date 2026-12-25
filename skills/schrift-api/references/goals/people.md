# People, roles, access and absence

Goals about accounts, company structure, employees, roles, who sees a document, absence and handover, and login and data security. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Getting started: account, company, tariff

### "Can we start for free?"
**Goal behind it:** try Schrift without commitment.
- **Free registration** - e-mail and password or Google; Google/Apple sign-in; e-mail is confirmed.
  - How to switch it on: https://accounts.ostrean.com/registration.
  - Source: -11
- **Tariff "Free"** - applied to a new company automatically: 5 GB per company, up to 5 users, up to 500 events a month (resets monthly), almost full functionality; counterparties and contacts are unlimited on any tariff; one user can own up to 5 companies on Free.
  - How to switch it on: automatic on company creation.
  - Source: -19, -11
- **A company without legal details** - any name, no requisites; organizations can be legal entities or project groups.
  - How to switch it on: company creation; a 2nd and further organization from the Pro tariff (see "Several legal entities in one account").
  - Source: -10, -17
- **Demo company and tour** - a test company filled with data where any action is allowed; the introductory tour can be repeated.
  - How to switch it on: avatar menu -> "Гід з використання Шрифт" (guide); tour - avatar menu.
  - Source: -5
- **Every path (by hand, template, rule, API, import):** [Start working: create a company, try for free, demo company](../functions/people.md#start-working-create-a-company-try-for-free-demo-company); [First steps: guided tour and tariff placeholders](../functions/people.md#first-steps-guided-tour-and-tariff-placeholders); [Free tariff limits: what it includes and what happens at the limit](../functions/people.md#free-tariff-limits-what-it-includes-and-what-happens-at-the-limit)

### "We need more users / what does a paid tariff give?"
**Goal behind it:** grow beyond Free.
- **Pro and Premium** - unlimited employees and events, 100 GB / 300 GB per company (extra 50 GB blocks for a surcharge); billed by employees with assignments in the previous period; bank transfer or card; available at once.
  - How to switch it on: "Акаунт компанії" (company account) -> "Тарифний план" (tariff plan) -> choose, invoice details, confirm; who may switch: not described in the help. Prices - read the article.
  - Source: -19
- **Who sees invoices and payments** - the tab "Начисления и оплаты" in the company account is shown to anyone with the right to read payments (not only Власник/Адміністратор), so an accountant can have it; "Посмотреть счет" opens the invoice (or the receipt when ready); the block "Рассылка счетов / квитанций" lists the positions that receive invoice letters and is changed only by someone with the right to change payments (the list cannot be empty).
  - How to switch it on: role right for payments (read / change); "Акаунт компанії" -> "Начисления и оплаты".
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Choose a tariff and pay: card or bank transfer](../functions/people.md#choose-a-tariff-and-pay-card-or-bank-transfer)

### "Change the company name, logo or web address"
**Goal behind it:** the company looks and is addressed as itself.
- **Company info** - name, domain name (used in every company link), avatar, language and country; domain changeable at most once an hour, links keep working for the last 3 domain names.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію" (company info); the owner or an administrator; domain change on paid tariffs.
  - Source: -15
- **Every path (by hand, template, rule, API, import):** [Change the company name, logo, country, language or web address](../functions/people.md#change-the-company-name-logo-country-language-or-web-address)

### "Close the company or my own account"
**Goal behind it:** leave cleanly, with a way back after a mistake.
- **Company deletion** - by an employee with role "Власник"; can be cancelled within 2 weeks via the link "Відновити" (restore); after final deletion no restore. Auto-deletion after 365 days of inactivity on Free or 365 days of payment delay on paid tariffs, with warning e-mails to owners and administrators.
  - How to switch it on: "Акаунт компанії" page; exact button: not described in the help.
  - Source: -15
  - Correction (22.12.2026): the help statement "Auto-deletion after 365 days of inactivity on Free" (-15) is outdated: on Free the warning e-mail goes after 365 days without activity, the company is marked for deletion about 441 days and deleted after 455 days (14 days to restore after the mark). On paid tariffs the warning goes at 355 days of payment delay and the company is marked at 365 days, deleted 14 days later.
- **User account deletion** - any time; a sole owner first transfers ownership or deletes the company; 2 weeks to restore by logging in.
  - How to switch it on: user account settings.
  - Source: -11
- **Every path (by hand, template, rule, API, import):** [Close the company, restore it, or take a copy of its documents](../functions/people.md#close-the-company-restore-it-or-take-a-copy-of-its-documents); [Delete my own account](../functions/people.md#delete-my-own-account)

## Company structure and employees

### "Set up departments and positions"
**Goal behind it:** the structure that routes, rights and access hang on.
- **Positions, not people** - every action goes on behalf of a position; assignments "Штатне" (staff), "Виконання обов'язків" (acting), "Реферування" (referent/assistant); one staff + one acting + any number of referents per position; a new person on a position sees its information at once.
  - How to switch it on: "Довідники" -> "Організаційна структура" (org structure) -> "Створити", or department row -> tab "Посади" -> "Нова посада +"; "Власник", "Адміністратор" or a configured role.
  - Source: -17, -10, api-glossary
- **A new position is not neutral** - from the moment it is created, also without a person on it, it has the basic roles, can register documents in every active journal of its department, and it and the other positions of the department can write to each other. A position of a legal structure ("Юридична структура") gets none of this. Say this when the structure is planned; if the position should not register documents, take the right away in the journal's access settings.
  - How to switch it on: automatic.
  - Checked against the product (25.12.2026).
- **Excel import of the organization structure** - download template, fill, upload; repeated import does not duplicate when external keys are used.
  - How to switch it on: organization structure; Власник, Адміністратор or a configured role; exact button: not described in the help.
  - Source: -17
- **Position card on hover** - administrative and functional manager, referents, acting persons, the holder's name and contacts.
  - How to switch it on: hover over an employee avatar.
  - Source: -17
- **Every path (by hand, template, rule, API, import):** [Build the structure: organizations, departments, positions](../functions/people.md#build-the-structure-organizations-departments-positions)

### "Several legal entities (ТОВ/ФОП) in one account"
**Goal behind it:** one workspace for a group of companies.
- **Functional organizations** - each with its own departments.
  - How to switch it on: "Довідники" -> "Організаційна структура" -> "Створити"; Власник, Адміністратор or a configured role; the 2nd and further organizations from the Pro tariff.
  - Source: -17
- **Two staff assignments of one person** - e.g. a manager in sales of the main company and director of the second ТОВ: works and approves from one, signs with counterparties from the other.
  - How to switch it on: add a second staff assignment on a position of the second organization.
  - Source: -17
- **Every path (by hand, template, rule, API, import):** [Build the structure: organizations, departments, positions](../functions/people.md#build-the-structure-organizations-departments-positions)

### "Reorganize: move, hide or remove departments and positions"
**Goal behind it:** change the structure without losing data or redoing rights.
- **Move** - a department with its subdepartments and positions to another organization/department; a position to another department keeps its roles and rights.
  - How to switch it on: not described in the help.
  - Source: -17
- **Archive or delete** - delete only without children; the hint on the disabled "Видалити" shows what blocks it (assignments, templates, automation rules); archived nodes are restored via filter "Архів"; in directories "Показати неактивні" shows deactivated entries; deletion is irreversible and unavailable for linked entities.
  - How to switch it on: element card; filter "Архів" in the list.
  - Source: -17, -10
- **History** - tab "Історія змін" (change history) of each element; events show the position, assignment and employee as at the event time (inside the company; external contacts see current data).
  - How to switch it on: automatic.
  - Source: -17, -7
- **Every path (by hand, template, rule, API, import):** [Reorganize: move, deactivate or delete departments and positions](../functions/people.md#reorganize-move-deactivate-or-delete-departments-and-positions)

### "Hire: add an employee and give access"
**Goal behind it:** a new person works from day one.
- **One flow** - add the employee, create the position, assign (with access level), invite by e-mail.
  - How to switch it on: "Організаційна структура" -> "Створити" -> "Посада"/"Співробітника"/"Призначення"; or directory "Співробітники"; or while sending a message or opening access (with the role for it).
  - Source: -18, -10, -11
- **Employee by email only** - convenient for import; access is given on registration or SSO login; on first login the person confirms the e-mail with a 6-digit code.
  - How to switch it on: employee card, e-mail field in block "Авторизація".
  - Source: -18, sso
- **Invitation status** - valid 7 days from the last send; "Скасувати запрошення" (cancel); "Дія запрошення закінчилася" (expired) - resend; the letter may be in "Спам".
  - How to switch it on: employee card -> block "Авторизація"; administrator.
  - Source: -18
- **Invitation only once the assignment is in effect** - an invitation can be sent only to an employee whose assignment (призначення) is already in effect; with a later start date the invitation section of the creation form is hidden and the API answers `EmployeeHasNotAssignment`. Invite from the employee card on the start day, or set the start date to today.
  - How to switch it on: employee card -> "Запросити" / "Надіслати повторно"; needs the right "Запрошення співробітника" (employee invitation).
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Add an employee and invite them](../functions/people.md#add-an-employee-and-invite-them)

### "An employee lost the account or wants another login e-mail"
**Goal behind it:** the same person keeps working on the same position.
- **Re-add on the same position** - the user-employee link cannot be broken, so an administrator adds a new employee, assigns the same position and invites the new e-mail.
  - How to switch it on: "Організаційна структура" / "Співробітники".
  - Source: -18, -10
- **Change the login e-mail** - with password and a link to the new address; an empty account on that e-mail is deleted first; or the administrator puts a new employee with that e-mail on the same position.
  - How to switch it on: user account settings.
  - Source: -11
- **Who changes what** - employees do not change their own name in the profile: the company administrator does it in "Співробітники". The login e-mail of a user who signs in through the company's SSO is changed by an owner or an administrator; an owner's login only by an owner. A new surname appears in new records; actions already made keep the name of their time, and a signed file is not rewritten.
  - Checked against the product (24.12.2026).
- **Forgotten password** - "Скинути пароль?" on the login page, "Не пам'ятаєте пароль?" in account settings; a Google/Apple-only user creates a password the same way.
  - How to switch it on: login page / account settings.
  - Source: -11
- **Every path (by hand, template, rule, API, import):** [Change an employee's login e-mail](../functions/people.md#change-an-employees-login-e-mail)

### "An employee leaves or works for a fixed term"
**Goal behind it:** access ends at the right moment, the work stays.
- **End date of an assignment** - "Змінити призначення" / "Припинити призначення" with date and time; with no other active assignment the person loses access to the company; history is kept.
  - How to switch it on: assignment actions; an employee with the role to manage assignments. An acting person or a referent cannot end their own assignment early: a staff employee or an administrator ends it (product owner, 17.12.2026).
  - Source: -18, -12
- **Block an employee** - e.g. on suspected compromise or a lost phone; the person loses this company only, other companies and the own account are untouched. **The person's API keys stop at once too**, so an integration that works with such a key stands still; the keys are not deleted and work again after the block is lifted. Ask which integrations use them before blocking.
  - How to switch it on: employee card -> "Заблокувати"; anyone with the right to change the employees directory, not only the owner or an administrator (a department administrator - for their departments); not oneself.
  - Source: -18, -10, -6, -11; who may do it - checked against the product (24.12.2026); API keys - checked on a test server (25.12.2026).
- **Many people at once, every month** - the upload from Excel only adds new people; it does not change or end those already there. Ending or changing many assignments at once: `ImportDictionaries` through the API, or an exchange with the HR system.
  - **None of these ways sends invitations.** After the load each new person is invited separately: from the employee card, or by the integration with `SendEmployeeInvitation`, one call per person. An invitation needs the person's e-mail and an assignment already in effect; without an e-mail nobody can be invited, so collect the addresses first.
  - Checked against the product (25.12.2026).
- **Their documents and tasks** - see "An employee leaves: hand their work to a successor".
- Practice: [P9 Staff change](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Put an employee on a position: staff, acting, referent, for a period](../functions/people.md#put-an-employee-on-a-position-staff-acting-referent-for-a-period); [End access: finish an assignment, deactivate or block an employee](../functions/people.md#end-access-finish-an-assignment-deactivate-or-block-an-employee)

## Roles and administrative rights

### "Give each person exactly the rights they need"
**Goal behind it:** minimum needed access, fine-tuned.
- **Roles of a position** - defaults for a new position: "Користувач, усі права", "Користувач, без права підпису", "Користувач, тільки перегляд", "Користувач, Score", "Зовнішні комунікації"; system roles cannot be edited.
  - How to switch it on: directory "Ролі"; roles of a position - "Організаційна структура" -> "Редагувати"; "Власник", "Адміністратор", "Адміністратор підрозділу" (own unit).
  - Source: -16, -10, -6
- **Custom roles** - "+Роль", permissions by checkboxes, full or read-only, interface or API permissions; unused roles archived (filter "Архів") or deleted.
  - How to switch it on: directory "Ролі" -> "+Роль" -> "Редагувати"; owner, administrator, employees with the right to the directory.
  - Source: -16
- **Roles per assignment** - a position's role is not given to every assignment automatically.
  - How to switch it on: employee row, tab "Ролі" -> "Редагувати".
  - Source: -16, -10
- **Score section** - the role "Користувач, Score" is the only one that gets the Score section (right «Доступ к разделу Score») by default; for other roles an administrator turns it on by hand.
  - How to switch it on: directory "Ролі", the role's rights.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Give each person exactly the rights they need: roles and access levels](../functions/people.md#give-each-person-exactly-the-rights-they-need-roles-and-access-levels)

### "A department head manages only their department"
**Goal behind it:** delegate administration without full admin rights.
- **"Адміністратор підрозділу"** (department administrator) - positions and subordination rules, add and invite employees, block/unblock, assignments, including subordinate departments.
  - How to switch it on: "Довідники" -> "Організаційна структура" -> department row -> tab "Адміністратори" -> add position; given by an employee with a staff assignment and role "Власник".
  - Source: -16, -17
- **Right "Управління доступом до об'єктів"** (manage access to objects) - by default only Власник and Адміністратор; others via a custom role.
  - How to switch it on: custom role on the position.
  - Source: -10, -3
- **Every path (by hand, template, rule, API, import):** [A department head administers only their department](../functions/people.md#a-department-head-administers-only-their-department)

### "Who controls the company if the owner left or is absent?"
**Goal behind it:** the company never stays without an owner.
- **Owner role rules** - several owners possible; only an owner with a staff assignment gives the role; after 14 days without activity another owner or administrator can switch it off; if no owner was active for 7 days an administrator can give it to another employee; all owners blocked by a non-owner - only through support.
  - How to switch it on: rules, not a setting.
  - Source: -16
- **Nobody acts in your name** - the user-employee link made by accepting the invitation cannot be broken; when a privileged employee assigns himself to another position, its staff employee gets an e-mail and a system notice, and the change is logged.
  - How to switch it on: automatic.
  - Source: -10, -12, -6, -11
- **Every path (by hand, template, rule, API, import):** [Owner role, owner left, superadmin mode](../functions/people.md#owner-role-owner-left-superadmin-mode)

### "Who may write to or assign tasks to whom"
**Goal behind it:** communication follows the hierarchy.
- **Mode "Без обмежень"** (no restrictions, default) - switched off, communication rules between positions are kept manually; a new position then talks only within its own department; the last manual setup returns when switched on again.
  - How to switch it on: "Акаунт компанії" -> "Загальні налаштування" (general settings), untick "Без обмежень"; rules - position row, tab "Комунікації" in "Організаційна структура"; owner or administrator.
  - Source: -15, -17, -10
- **Role "Зовнішні комунікації"** - added to new positions by default; tuned per position or employee through role rights.
  - How to switch it on: role settings; owner or administrator.
  - Source: -15
- **Every path (by hand, template, rule, API, import):** [Company-wide settings and defaults](../functions/people.md#company-wide-settings-and-defaults); [Who may write to whom and assign tasks to whom](../functions/people.md#who-may-write-to-whom-and-assign-tasks-to-whom)

### "Fix a problem or check who did what (superadmin)"
**Goal behind it:** an emergency tool and audit.
- **"Режим суперадміна"** (superadmin mode) - panoramic access to documents, tasks, correspondence; acts on behalf of the position matching the context; the real actor is recorded in event details; key business logic still applies.
  - How to switch it on: checkbox "Режим суперадміна"; only an employee with a staff assignment and role "Власник" gives the permission.
  - Source: -16, -3
- **Every path (by hand, template, rule, API, import):** [Owner role, owner left, superadmin mode](../functions/people.md#owner-role-owner-left-superadmin-mode)

## Who sees a document

### "Give a colleague or an outside contact access to a document"
**Goal behind it:** the right people see the work.
- **Access through events** - sending for signature or approval, a message recipient, "open access"; anyone with access can share further; access to an event or file opens the object.
  - How to switch it on: the event itself; check in "Налаштування доступу" (access settings).
  - Source: -3
- **Working group** - formed automatically at creation and grows with access; an event addressed to "Робоча група" is available to future members too; company setting "Пропонувати доступ робочій групі до нової події" adds it to recipients automatically.
  - How to switch it on: recipient "Робоча група"; the setting in "Загальні налаштування".
  - Source: -2, -3, -15
- **Linked objects** - after linking or creating a linked document a form offers to open the linked objects to the recipients.
  - How to switch it on: appears automatically; "Продовжити"/"Скасувати".
  - Source: -14
- **Every path (by hand, template, rule, API, import):** [Access to a document: work group, open access, guest link](../functions/documents.md#access-to-a-document-work-group-open-access-guest-link); [Give a colleague or an outside contact access to a document](../functions/signing.md#give-a-colleague-or-an-outside-contact-access-to-a-document)

### "See who has access and switch between view and edit"
**Goal behind it:** control over a sensitive document.
- **"Налаштування доступу"** (access settings) - who has access and with what right; change read/edit or close access (not for a position with active tasks, with journal read right, or the owner of an unregistered project; an owner's access only by an owner).
  - How to switch it on: button in the object; also recipient window or icon "Доступ до події" in "Деталі"; a position with access and the right "Управління доступом до об'єктів".
  - Source: -3, -2, -24
- **Who sees a draft** - not only its participants: when the draft is in a registration journal, every position with the right to view that journal gets access too, before registration. Say this when the person thinks a draft is private.
  - Checked against the product (24.12.2026).
- **Default edit right** - company-wide for employees and external contacts; the document owner overrides it at creation or later.
  - How to switch it on: company account general settings; creation form; "Налаштування доступу".
  - Source: -3
- **Every path (by hand, template, rule, API, import):** [See who has access and switch between viewing and editing](../functions/signing.md#see-who-has-access-and-switch-between-viewing-and-editing)

### "Take back access given by mistake"
**Goal behind it:** undo a wrong recipient without an admin.
- **Delete the granting event** - message, file or access event, within the company time limit (the help gives 1 day by default); access closes unless there are other grounds.
  - How to switch it on: delete the event in the feed; its author; the limit is in "Загальні налаштування".
  - Source: -3, -15
- **Close access to one event** - only the position that gave it; not for author, controller or automatic access.
  - How to switch it on: event window "Деталі події".
  - Source: -3
- **Every path (by hand, template, rule, API, import):** [Take access back or leave a document](../functions/signing.md#take-access-back-or-leave-a-document)

### "I no longer want to see this document"
**Goal behind it:** a clean personal list.
- **"Вийти з робочої групи"** (leave the working group) / **"Закрити собі доступ"** (close access for myself) - not when access comes from journal read right, with open tasks, or as owner of an unregistered project.
  - How to switch it on: "Налаштування доступу" or the object action.
  - Source: -3, -24
- **Every path (by hand, template, rule, API, import):** [Take access back or leave a document](../functions/signing.md#take-access-back-or-leave-a-document)

### "Keep confidential documents among trusted people"
**Goal behind it:** confidentiality inside the company.
- **Access levels** "Базовий", "Конфіденційний", "Секретний" - on objects and on assignments; raising an object's level removes those with a lower level; an acting person or referent can get a lower level than the staff employee.
  - How to switch it on: level selector in the object; level in the assignment.
  - Source: -3, -12, -6
- **Template access level** - an employee with a lower level does not see the template.
  - How to switch it on: template settings.
  - Source: -20
- **Rule action "Скасувати доступ"** (revoke access) - removes access at a certain stage; not when the person has an active control task or journal read right.
  - How to switch it on: directory "Правила автоматизації" (automation rules).
  - Source: 899539613
- **Every path (by hand, template, rule, API, import):** [Company-wide settings and defaults](../functions/people.md#company-wide-settings-and-defaults); [Keep a document confidential (access level)](../functions/signing.md#keep-a-document-confidential-access-level)

### "A clerk or auditor sees every document of a journal"
**Goal behind it:** automatic visibility by register.
- **Journal right "Читання"** (read) - opens the journal's documents without invitation (not rejected or deleted ones and some others); registration right alone gives no access; can include journals of higher departments.
  - How to switch it on: journal access rights, tick "Читання"; directory editors.
  - Source: -21
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Registration journals: who registers and who sees every document of a journal](../functions/people.md#registration-journals-who-registers-and-who-sees-every-document-of-a-journal); [A department head or auditor sees every document of a journal](../functions/signing.md#a-department-head-or-auditor-sees-every-document-of-a-journal)

### "Access opens by itself to the right people"
**Goal behind it:** project team, counterparty manager, mail recipients see things without manual sharing.
- **Rule action "Управління доступом - Відкрити доступ"** - e.g. a document with a project tag opens to the project team; the counterparty's manager found by formula; incoming e-mail by counterparty or subject. Fires on a change of the object, not of the directory (old documents are not recalculated).
  - How to switch it on: "Правила автоматизації"; Власник, Адміністратор or a custom role.
  - Source: 717510934, -35, 899539613, 335545140
- **Mail mapping ("Інтелектуальний мапінг")** - an incoming letter goes to the position whose mailbox is integrated, then by login of the staff, then of the acting employee.
  - How to switch it on: automatic.
  - Source: -46
- Practice: [P17 Receiving incoming e-mail](../best-practices.md#incoming-e-mail-and-appeals)

## Absence, handover and staff changes

### "A person is away for a long time"
**Goal behind it:** work and notifications continue without them.
- **Delegation by assignment** - acting ("виконувач обов'язків") or referent for a period or permanently; access starts and ends automatically at the chosen time; roles and access level selectable.
  - How to switch it on: employee profile -> "Мої посади"; only staff-assignment holders delegate; admins can add or change assignments.
  - Source: -12, -17
- **Prepared in advance, ended early** - a future "Початкова дата" (start date) keeps it inactive until then; "Припинити призначення" ends it; history is kept.
  - How to switch it on: "Делегувати повноваження" (delegate) window; "Мої посади" -> the assignment.
  - Source: -12
- **Replace the signer or executor in an active task** - recall plus new task are created automatically.
  - How to switch it on: signer: current signer or anyone who can change the document; executor: modal "Зміна виконавця та терміну", needs right "Об'єкти - Дії".
  - Source: -37, -41
  - The current signer can delegate to another position; other signatures stay; for rows added by automation the choice can be limited ("Фільтр значень"). Source: -37, 717510934
- **Alternative execution** - any one of several executors acts; a person can leave the group ("Вийти з групи") and notifications stop.
  - How to switch it on: signing process settings.
  - Source: -26
- **Skip vacant positions in rules** - flag "Виключати вакантні посади": rule actions do not go to a position without staff and acting employee (referent-only counts as vacant); off by default.
  - How to switch it on: flag in a rule action addressed to positions.
  - Source: 717510934
- **Email notification and status settings** - own interval and content; custom statuses.
  - How to switch it on: employee profile.
  - Source: -12
- Practice: [P22 Replacement of an absent employee](../best-practices.md#hr-documents-absences-and-personal-files)
- **Every path (by hand, template, rule, API, import):** [Cover an absent person: delegate to an acting person or a referent](../functions/people.md#cover-an-absent-person-delegate-to-an-acting-person-or-a-referent)

### "An employee leaves: hand their work to a successor"
**Goal behind it:** nothing is lost when a position changes hands.
- **"Змінити доступ до об'єктів"** (change access to objects) - transfer all documents and tasks of a position to another, close or open access; responsibility for unregistered documents and open tasks moves; personal chats only with "Включно з особистими чатами"; values are not moved this way.
  - How to switch it on: "Довідники" -> "Організаційна структура" -> position -> "Змінити доступ до об'єктів"; the position must be active; anyone whose role has the right "Управління доступом до об'єктів" - by default "Власник" and "Адміністратор"; the role "Адміністратор підрозділу" does not have it by default, although the help names it.
  - Source: -17; who may do it - checked against the product (25.12.2026).
- **Same position, new person** - nothing has to be handed over: documents and tasks belong to the position, and the new holder sees them as soon as the assignment starts. A transfer is needed when the position is closed or its work goes to another position.
  - How to switch it on: first set the end of the old staff assignment, then create the new one. **The new one starts later than the old one ends; the same date and time in both is refused as an overlap.** For example, the old one ends on Sunday at 23:59 and the new one starts on Monday at 00:00. Both can be entered in advance, in this order: while the old assignment has no end date, the new one is refused.
  - Through the API: the order of the calls and the checks are in [people-writes.md](../people-writes.md#which-change-does-the-person-need).
  - Source: -17; the dates - checked against the product (25.12.2026).
- **Liquidate or archive a position** - with transfer of all or part of its documents; can be reactivated with old settings.
  - How to switch it on: position card.
  - Source: -17
- **Predecessor's private chats** - "Закривати доступ до особистих чатів при зміні призначеного співробітника" hides one-to-one chats from the new holder; groups, documents, tasks stay open; an administrator can reopen them.
  - How to switch it on: "Загальні налаштування", tick and "Зберегти"; reopen - position card -> "Змінити доступ до об'єктів" -> "Включно із закритими особистими чатами".
  - Source: -15, -17
- **Hand over one document** - the owner sets another position as owner any time before registration; extra signature rows stay, unfinished main-route tasks are recalled.
  - How to switch it on: in the document; exact control: not described in the help.
  - Source: -8
- Practice: [P9 Staff change](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Hand a person's documents to another position (staff change)](../functions/documents.md#hand-a-persons-documents-to-another-position-staff-change); [Hand over a position's documents and tasks to a successor](../functions/people.md#hand-over-a-positions-documents-and-tasks-to-a-successor)

### "A new person on a position gets the needed documents automatically"
**Goal behind it:** onboarding without manual sending.
- **Trigger "Нове штатне призначення на посаду"** (new staff assignment) - a rule runs on matching documents (up to 100), e.g. "Направити документ" for instructions to acknowledge; acting and referent assignments do not trigger.
  - How to switch it on: "Довідники" -> "Правила автоматизації" -> new rule -> field "Тригер".
  - Source: -48, 899539613
- Practice: [P8 An order that employees acknowledge](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [New person on a position gets the right documents (assignment trigger)](../functions/control.md#new-person-on-a-position-gets-the-right-documents-assignment-trigger); [Put an employee on a position: staff, acting, referent, for a period](../functions/people.md#put-an-employee-on-a-position-staff-acting-referent-for-a-period)

## Login protection and data security

### "Protect my account"
**Goal behind it:** nobody else gets in.
- **2FA** - authenticator app (Google/Microsoft Authenticator, Authy, LastPass), code every 30 seconds; trusted devices skip the code; switching off needs a code; phone and secret key both lost - only support restores access.
  - How to switch it on: user account, section "Авторизація".
  - Source: 2fa
- **Account protection** - new-device e-mail, list of devices, alerts on password reset, brute force, e-mail change; more than 5 wrong passwords block for 5 minutes.
  - How to switch it on: automatic; devices in the user account.
  - Source: -11
- **Every path (by hand, template, rule, API, import):** [Register, sign in, recover the password, manage devices](../functions/people.md#register-sign-in-recover-the-password-manage-devices); [Two-factor authentication: own and required for the company](../functions/people.md#two-factor-authentication-own-and-required-for-the-company)

### "Require 2FA or a КЕП from all employees"
**Goal behind it:** only the real employee enters the company.
- **Mandatory 2FA** - for all employees or only Власник/Адміністратор; at activation those without 2FA lose access, **and their API keys stop working**. Name both consequences in the same reply, before the person switches it on.
  - **API keys stop too:** a key belongs to an employee, so while that employee has no 2FA, every request with the key is refused and the integration behind it stands still. Before switching it on, list the active keys and their owners and have those people set up 2FA first. Checked against the product (24.12.2026).
  - How to switch it on: "Акаунт компанії" -> "Безпека" (security) -> "Двофакторна аутентифікація"; Власник, Адміністратор or a custom role with the right to change company settings.
  - Source: -15, 2fa, -11
- **Identification by КЕП/УЕП** - the code in the certificate must match the employee's code in "Співробітники" (filled at first identification if empty); per device/browser, validity 1 day to unlimited; at activation users lose access until identified.
  - How to switch it on: "Акаунт компанії" -> "Налаштування" -> "Безпека"; company account administrator.
  - Source: -34, -15, -24, -6
- **Every path (by hand, template, rule, API, import):** [Two-factor authentication: own and required for the company](../functions/people.md#two-factor-authentication-own-and-required-for-the-company); [Require identification by a qualified electronic signature (КЕП/УЕП)](../functions/people.md#require-identification-by-a-qualified-electronic-signature-кепуеп)

### "Log in with our corporate account (SSO)"
**Goal behind it:** access managed centrally.
- **SSO with Auth0 or Microsoft Entra ID (Azure AD)** - other providers on request; an SSO company is entered only through SSO; a user logged in only by SSO sees only that company; login by company ID or custom domain.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції"; client data from the provider, redirect URI https://accounts.ostrean.com/sso-callback; who sets it up: not described in the help.
  - Source: sso
- **Before switching on** - activating Auth0 stops access for everyone until they log in via SSO; an expired Entra client secret blocks the whole company until support helps.
  - Source: sso
- **Hybrid login** - "Активувати гібридну авторизацію (без SSO) для співробітника": login and password for freelancers, partners, admins during a provider outage.
  - How to switch it on: employee properties; administrator.
  - Source: sso
- **Every path (by hand, template, rule, API, import):** [Log in through the corporate account (SSO)](../functions/people.md#log-in-through-the-corporate-account-sso)

### "Is our data safe? (for an auditor or partner)"
**Goal behind it:** evidence of security.
- **Certificates** - ISO/IEC 27001:2022, GDPR statement.
  - How to switch it on: links in the article.
  - Source: -6
- **Protection** - HTTPS/TLS 1.2+, AES-256 on servers in Germany, copies on several separate servers, data of each company isolated; the remaining weak spot is the user's device and account.
  - How to switch it on: automatic.
  - Source: -6, schrift-encryption

### "Nobody, not even the vendor, can read our documents"
**Goal behind it:** commercial secrets stay inside the company.
- **Schrift Encryption** - end-to-end: an agent in the company's own infrastructure holds the keys, the server stores only encrypted data; staff changes take 1-2 seconds, no re-encryption.
  - How to switch it on: Pro tariff or higher plus the add-on (priced per user); "Акаунт компанії" -> tab "Безпека" -> order; install the agent (Docker), API key (owner or administrator with the security right), "Розпочати шифрування" (start; access paused while it runs).
  - Source: schrift-encryption, schrift-encryption-1, -6, schrift, -15
- **Never lose the keys** - "Зберегти резервну копію ключів" (backup with a password); "Відновити ключі шифрування" (restore); API key replaced without re-encryption; "Дешифрувати" (decrypt).
  - How to switch it on: agent page "Стан агента" and tab "Безпека".
  - Source: schrift-encryption-1
- **Every path (by hand, template, rule, API, import):** [Encrypt the company's documents](../functions/documents.md#encrypt-the-companys-documents); [Encryption add-on and Enterprise request](../functions/people.md#encryption-add-on-and-enterprise-request)

### "Let an AI assistant work without risk"
**Goal behind it:** the AI helps but cannot damage anything.
- **Key flags "Тільки для читання" and "Для ШІ"** - read-only rejects any change; a key on an owner or admin position gives the AI administrator rights; flags cannot be changed later, only reissued.
  - How to switch it on: employee profile, tab "Мої посади" -> "Створення API ключа".
  - Source: -1904621295, api-concepts
- **"Дозволити ШІ незворотні дії"** (allow irreversible actions) - off by default and set for each AI key separately by the company owner: without it the key is refused deleting documents, plan rows, tasks, webhooks, directory records, automation rules with their steps and actions, templates and other settings; the directory import; running the rules over documents again (`PlanProcessing`, `PlanProcessAutoRules`); switching an attribute on or off; changing a template file. Creating and changing rules and settings, and deleting a document's files or links, are not blocked. The AI is still limited by position rights.
  - How to switch it on: "Акаунт компанії" -> "Інтеграції" -> block "API ключі для ШІ"; only the company owner.
  - Source: -1904621295, api-concepts
- **Switch the AI off** - "Видалити ключ" stops it at once; ending the assignment revokes its keys.
  - How to switch it on: profile -> "API ключі".
  - Source: -1904621295
- **Answer seeing only what a person sees** - right "API лише ActAs (читання очима посад)", read-only, includes full-text search.
  - How to switch it on: the right in a role of the key's assignment; only the owner adds it.
  - Source: api-concepts
- **Every path (by hand, template, rule, API, import):** [Keys for integrations and the AI assistant](../functions/people.md#keys-for-integrations-and-the-ai-assistant)

### "Can a call be overheard? Who gets into my meeting?"
**Goal behind it:** private conversations.
- **End-to-end encrypted calls** - badges "Зашифровано"/"Шифрування з ключем сервера"/"Не зашифровано", a 20-digit "Код безпеки" to compare by voice; a modern browser is needed.
  - How to switch it on: automatic; click the badge in the call window.
  - Source: -1752433352
- **Admission** - "Впускає лише організатор", "Співробітники інших компаній входять без очікування" (both off by default).
  - How to switch it on: meeting settings in desktop and web (not mobile); only the organizer.
  - Source: -1752433352
- **Every path (by hand, template, rule, API, import):** [Hold a meeting by Room ID, also with people outside Schrift](../functions/people.md#hold-a-meeting-by-room-id-also-with-people-outside-schrift)

## My own workspace

### "I have several positions or companies"
**Goal behind it:** work in each role and see where something waits.
- **Switch position** - main menu list; open tabs reload, unsaved changes listed, drafts offered for restore.
  - How to switch it on: main menu -> positions; also position name in a modal header.
  - Source: -17, -5
- **Mobile account menu** - companies and positions with counters, switching.
  - How to switch it on: tap the company logo top-left.
  - Source: -30
- **Act from the right position** - letter sender "Відправник" (any own position's mailbox), "Дзвонити від імені" (call on behalf).
  - How to switch it on: letter draft; call field in web.
  - Source: -46, -1752433352
- **Own companies** - up to 5 free companies per user.
  - How to switch it on: company list or user account.
  - Source: -11
- **Every path (by hand, template, rule, API, import):** [Work in several companies and positions](../functions/people.md#work-in-several-companies-and-positions)

### "Make the interface fit me"
**Goal behind it:** less clutter, readable screen.
- **"Налаштування оформлення"** (appearance) - hide unused menu sections (reachable via the extra menu), separate per company; scale 50-150%; work style with events.
  - How to switch it on: employee profile -> tab "Налаштування оформлення"; scale also from the avatar.
  - Source: -12, -5, -24
- **Language, time zone, photo** - 20 interface languages: Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Greek, Hungarian, Italian, Polish, Portuguese, Romanian, Russian, Slovak, Slovenian, Spanish, Swedish, Ukrainian; time zone from the device or manual (also for new recurring calendar events); the photo is one for all the companies of the user; a user with an account changes it there, not the company administrator.
  - How to switch it on: user account via the avatar.
  - Source: -11, -5
- **Every path (by hand, template, rule, API, import):** [Own profile, appearance and availability status](../functions/people.md#own-profile-appearance-and-availability-status)

### "Let colleagues see whether I am available"
**Goal behind it:** fewer pings at the wrong moment.
- **Statuses** - "Онлайн", "Не турбувати" (do not disturb), "Скоро повернуся" (automatic after 2 minutes away), custom emoji and text.
  - How to switch it on: position panel -> "Додати статус".
  - Source: -12
- **Contact data** - in the employee profile, editable any time; times shown in each user's own time zone.
  - How to switch it on: employee profile.
  - Source: -12
- **Every path (by hand, template, rule, API, import):** [Own profile, appearance and availability status](../functions/people.md#own-profile-appearance-and-availability-status)
