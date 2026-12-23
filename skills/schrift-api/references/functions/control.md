# Functions: Tasks, templates, automation rules and calendars

Every path to each function, from the product specification (22.12.2026). How to use: [../functions.md](../functions.md).

## Tasks and deadlines

### Give a task to a colleague (executor, owner, deadline)
- **Manually:** web "Створити" (create) -> "Задача" (task); phone "Задачі" -> "Створити задачу"; a copy of an existing task or a linked task from the document tab "Задачі" also works.
- **Template:** a template plan row of kind "До виконання" (for execution) creates the task when the row is sent; the row keeps the deadline in days.
- **Automation rule:** action "Створити задачу" (create task) with name, executor, owner, deadline in days, optional access to the document for the task's participants.
- **API:** `POST External/Documents/Tasks` (CreateTask); there is no "edit task" route, a task changes only through its actions.
- **Grows into:** one-off manual task -> plan row in a template (same assignment every time) -> rule that creates tasks by document data -> integration that creates tasks.
- **Goals:** [Give a task to a colleague](../goals/control.md#give-a-task-to-a-colleague)
- **Spec:** tasks.md (task-rule-4, 6, 24), tasks-ui.md (SCR-TSK-02), automation-rules.md (ARULE-11, 12)

### Start a task as a draft or through a confirmer
- **Manually:** in the creation window choose the status "Чернетка" (draft, held back) or "На підтвердженні" (awaiting confirmation) and name the confirming person; the confirmer then confirms or rejects.
- **Automation rule:** no.
- **API:** `StateType` on create: 0 draft, 10 ask for confirmation, 100 active; AskTaskConfirmation / ConfirmTask / RejectTaskConfirmation / WithdrawTaskConfirmation actions on a task.
- **Grows into:** free task assignment off (subordination) -> the system itself asks the confirmer when the author may not assign to the executor.
- **Goals:** [Give a task to a colleague](../goals/control.md#give-a-task-to-a-colleague)
- **Spec:** tasks.md (task-rule-6, 16), company-settings.md (setting "Постановка задач допускається среди всех сотрудников", on by default)

### Give one task to a group - any one of them does it
- **Manually:** task window, executor is a department, an organization or a recipient group; "Альтернативное виконання" (alternative execution); a member can "Взяти собі" (take it) or leave and return to the group.
- **Template:** a plan row of kind "До виконання" with a group executor and alternative execution.
- **Automation rule:** action "Створити задачу" or an execution action with a group addressee.
- **API:** CreateTask with a group executor makes a task for each staffed active position; LeaveTaskGroup, ReturnToTaskGroup, ReturnTaskToGroup.
- **Grows into:** recipient group (one list kept in one place) -> plan rows and rules refer to the group.
- **Goals:** not in the help
- **Spec:** tasks.md (task-rule-24..31, "Групповая задача"), send-groups.md (SG-08)

### A to-do list for myself, starred tasks
- **Manually:** create a task with yourself as executor and owner; closed directly with "Закрити задачу"; star ("Обрані") shows it above the list.
- **Automation rule:** no.
- **API:** CreateTask with the key's own position as executor and owner.
- **Goals:** [A to-do list for myself](../goals/control.md#a-to-do-list-for-myself)
- **Spec:** tasks.md (task-rule-8), tasks-ui.md

### Turn a document into assignments (execution, resolution, for information)
- **Manually:** document block "Розсилка документа" (distribution), row types "До виконання", "До розгляду" (for consideration), "До відома" (for information); stages by order; or "+ Пов'язана задача".
- **Template:** the plan of the template holds these rows with addressees, stages and days; "Надіслати" (send) button or auto-sending launches them.
- **Automation rule:** actions "До виконання" (execution), "Резолюція" (resolution), "До відома" (information) add the row for the addressee the rule computes and send it.
- **API:** `POST External/Documents/{DocumentId}/Plans` (add a plan item); `POST External/Documents/{DocumentId}/PlansBySendGroup` (CreateDocumentPlanItemsBySendGroup) adds all rows of a distribution group.
- **Import:** none.
- **Grows into:** manual rows -> template plan -> rule table that picks the executor by data (region, amount) -> integration.
- **Goals:** [Turn a document into assignments](../goals/control.md#turn-a-document-into-assignments), [The director puts resolutions on incoming mail](../goals/control.md#the-director-puts-resolutions-on-incoming-mail)
- **Spec:** routes.md / routes-autoplan.md (not read here), template-plan.md, automation-rules.md (ARULE-12), send-groups.md (SG-10)

### Put a document under control (a task for the document)
- **Manually:** "Поставити документ на контроль" - adds an execution row to a document that is not a task; reminders on a document or chat also create a personal child task.
- **Automation rule:** execution action without a stage runs at once.
- **API:** `POST External/Documents/Tasks/{TaskId}/Controls/On` (TurnOnTaskControl) puts a task under control; for a document use plan item.
- **Goals:** [Remind me to do something at the right moment](../goals/control.md#remind-me-to-do-something-at-the-right-moment)
- **Spec:** tasks.md (task-rule-22)

### Report completion, accept or reject a result, close a task
- **Manually:** executor "Закрити задачу" (close) or "Відзвітувати про виконання" (report) -> "На розгляді"; owner "Прийняти результат" (accept, optionally close) or "Відхилити"; executor can withdraw the report; "Відновити роботу" (resume) after closing.
- **Automation rule:** no (a rule does not close tasks).
- **API:** `POST External/Documents/Tasks/{TaskId}/CloseExecution`; MarkTaskExecution, AcceptTaskResult, RejectTaskResult, WithdrawTaskResult; CancelTaskExecution, RejectTaskExecution.
- **Grows into:** direct close (trust) -> two-step acceptance (control).
- **Goals:** [Who accepts the result, and when is a task closed](../goals/control.md#who-accepts-the-result-and-when-is-a-task-closed)
- **Spec:** tasks.md (task-rule-8, 9, 10, 16; state table)

### Move a deadline openly
- **Manually:** executor "Запитати перенесення терміну" with a new date; owner confirms, rejects or sets another date; the date may not be in the past.
- **Automation rule:** no.
- **API:** AskTaskDueDatePostponement, ConfirmTaskDueDatePostponement, RejectTaskDueDatePostponement, WithdrawTaskDueDatePostponement.
- **Goals:** [The executor needs more time](../goals/control.md#the-executor-needs-more-time)
- **Spec:** tasks.md (task-rule-2, 2a, 3, 16); company setting for extra task controls (CST-09, on by default)

### Change the executor or the task
- **Manually:** task field "Виконавець" -> "Підтвердити" (new executor, deadline suggested); return a task to draft; cancel; delete.
- **Automation rule:** action "change executor" of the document.
- **API:** `POST External/Documents/{DocumentId}/ChangeExecutor` (document executor); `DELETE External/Documents/Tasks/{TaskId}`; CancelTaskExecution, RejectTaskExecution.
- **Goals:** [Hand a task to someone else (vacation, overload)](../goals/control.md#hand-a-task-to-someone-else-vacation-overload)
- **Spec:** tasks.md (task-rule-7, 11, 12; scenarios 14, 15), automation-rules-execution-steps.md (ChangeExecutor)

### Ask the executor for status
- **Manually:** owner of a task in "В роботі" uses "Запитати стан виконання" (ask for status), may add copies.
- **API:** AskTaskStatus.
- **Goals:** [Reminders about unsigned documents / late tasks](../goals/control.md#reminders-about-unsigned-documents--late-tasks)
- **Spec:** tasks.md (task-rule-13)

### Record time spent on a task and get an Excel report
- **Manually:** task action to log work time (units: weeks, days, hours, minutes; a day is 8 hours), with start of work and a description; a report window gives an Excel for a period and position.
- **API:** AddTaskWorkLog (`POST External/Documents/Tasks/{TaskId}/AddWorkLog`).
- **Grows into:** per-task time -> monthly report for payroll or billing.
- **Goals:** not in the help
- **Spec:** work-log.md (work-log-1..7)

## Reminders, deadlines and what I do today

### Remind me or a colleague about a task at a set time
- **Manually:** reminder ("Нагадування") on a task: any number, for me or colleagues, with or without notification; change, finish one or all; the task enters "На сьогодні" (for today).
- **Template / rule:** no (a reminder is personal).
- **API:** `POST External/Documents/Tasks/{TaskId}/Controls/On`, `PATCH External/Documents/Tasks/Controls/{EventId}/Change`, `POST .../Controls/{EventId}/Off`; ListTaskActiveControls.
- **Grows into:** personal reminders -> daily e-mail "Контрольні задачі на сьогодні" -> AI assistant with a read-only key that checks stalled work.
- **Goals:** [Remind me to do something at the right moment](../goals/control.md#remind-me-to-do-something-at-the-right-moment), [Reminders about unsigned documents / late tasks](../goals/control.md#reminders-about-unsigned-documents--late-tasks)
- **Spec:** tasks.md (task-rule-19..23), tasks-ui.md

### Set a deadline once and have it counted for every sent row
- **Manually:** deadline date or time on a task or a signing row; per signature "Додаткові налаштування підпису".
- **Template:** a template plan row keeps the deadline in days (a row sent by the button gets N x 24 hours, auto-sending counts to 15:00 of the N-th day).
- **Automation rule:** the deadline in days of the rule action ("Срок" of the row) is carried to the row.
- **Grows into:** company default deadline (setting "Срок выполнения для задач подписаний", 48 hours) and "count deadlines in working time only" with the work schedule.
- **Goals:** [Reminders about unsigned documents / late tasks](../goals/control.md#reminders-about-unsigned-documents--late-tasks), [Deadlines count in working days only](../goals/control.md#deadlines-count-in-working-days-only)
- **Spec:** tasks.md (tsk-due-working-time), company-settings.md (CST-11), template-plan.md

### See what needs me today
- **Manually:** "Задачі" with the main filter "Контрольні" (control), "Всі задачі", date button with "Сьогодні" (overdue counted) and "Термін не встановлений"; filters by execution (own, incoming, outgoing, available to me), kind, stage, tags, executors; saved filters.
- **API:** `GET External/Documents/Tasks` with `IsActiveTask`, `IsExecutorTask`, `IsControllerTask` filters.
- **Grows into:** daily e-mail about today's tasks -> analytics dashboards.
- **Goals:** [What do I have to do today](../goals/control.md#what-do-i-have-to-do-today), [Prepare for a talk with a colleague](../goals/control.md#prepare-for-a-talk-with-a-colleague)
- **Spec:** tasks-ui.md (SCR-TSK-01), tasks.md (task-rule-34)

### See the stage of every task (board, export, tags as projects)
- **Manually:** "Задачі" -> "Канбан-доска" (web); filter by tags to treat a tag as a project; the list can be exported to Excel.
- **API:** `GET External/Documents/Tasks` filtered by tags.
- **Goals:** [See at a glance at which stage every task is](../goals/control.md#see-at-a-glance-at-which-stage-every-task-is), [A big project split into many tasks](../goals/control.md#a-big-project-split-into-many-tasks)
- **Spec:** tasks-ui.md (SCR-TSK-01: main filter "Канбан-доска", stage filter)

## Templates and distribution

### Start every document of one kind with the same data
- **Manually:** "Створити" -> choose the document template; fields, files, tags, parties and plan come from it, values you type win.
- **Template:** this is the template: type and direction, subject and description, files, tags, access, parties, attributes with rules, plan rows, allowed types, specification types.
- **Automation rule:** action "Змінити документ" (modify document) can replace the template or type of an existing document.
- **API:** `GET External/Dictionaries/Templates` (ListDocumentTemplates), `GET .../Templates/{TemplateId}`; create with `DocumentTemplateId`; template read/write operations ListTemplates, GetTemplate, CreateTemplate, UpdateTemplate, CopyTemplate, DeleteTemplate (need the template rights).
- **Import:** none for the template itself.
- **Grows into:** template -> template plan with signers and distribution -> rules over the data -> integration that creates documents by template.
- **Goals:** [How do we make everyone create documents the same way?](../goals/documents.md#how-do-we-make-everyone-create-documents-the-same-way)
- **Spec:** templates.md (TPL-01..03, 05, 13, 13a), template-screens.md, template-files.md

### Limit who may use a template, archive or copy it
- **Manually:** dictionary "Шаблони документів": availability for creation, access by position, department or organization; copy, archive, delete; files of the template.
- **API:** CreateTemplate, UpdateTemplate (active, available), CopyTemplate, DeleteTemplate.
- **Goals:** [How do we make everyone create documents the same way?](../goals/documents.md#how-do-we-make-everyone-create-documents-the-same-way)
- **Spec:** templates.md (TPL-03, 05, 06, 07), template-screens.md

### Change the template of a document that already exists
- **Manually:** the document card -> change template; choose whether to replace earlier template values and manually typed values; only for a project (not registered), not for an intercompany document.
- **Automation rule:** action "Змінити документ" with the new template and the two replace flags.
- **API:** update document with `TemplateId` (UpdateDocument).
- **Goals:** not in the help
- **Spec:** templates.md (TPL-14), automation-rules.md (data block "Изменяемые атрибуты")

### Preset the signing and distribution route in a template
- **Manually:** document plan; template plan: add, change, delete rows - signers, visa, agreement, approval, "До виконання", "До розгляду", "До відома", registration, actions.
- **Template:** the plan rows with addressees, stage order, days to deadline, signature options.
- **Automation rule:** the same row kinds exist as rule actions (see "Automation rules").
- **API:** CreateTemplatePlanItem, UpdateTemplatePlanItem, DeleteTemplatePlanItem, ListTemplatePlanItems.
- **Grows into:** fixed plan -> plan plus rules for exceptions (amount, region) -> table-driven routes.
- **Goals:** [Turn a document into assignments](../goals/control.md#turn-a-document-into-assignments)
- **Spec:** template-plan.md, templates.md

### Keep a reusable list of recipients (recipient group, mailing template)
- **Manually:** dictionary "Група одержувачів" (recipient group) - personal or public (public needs the right); used as one addressee in messages, rows, rules, or applied whole as a "Шаблон розсилки" (mailing template) into a document's plan.
- **Template:** a recipient group can be the addressee of a template row; a mailing template can be copied into the plan.
- **Automation rule:** a group can be the addressee of an action; the group is expanded into its members when the action creates the row.
- **API:** ListSendGroups, GetSendGroup, ListSendGroupPlanItems, CreateSendGroup, UpdateSendGroup, DeleteSendGroup; `POST External/Documents/{DocumentId}/PlansBySendGroup`; `TargetType` 31 = send list.
- **Grows into:** list in one place -> change it once and every place that uses it follows.
- **Goals:** [The registered document reaches the right people by itself](../goals/documents.md#the-registered-document-reaches-the-right-people-by-itself) (mentions recipient groups in one line)
- **Spec:** send-groups.md (SG-01..13), dictionaries-recipient-groups.md

### Table part of a document (specification: goods, works, services)
- **Manually:** the document card -> specification; add, change, delete, reorder rows in one batch; checked as a whole before anything is written.
- **Template:** the template chooses which specification types the new document gets (empty at the start).
- **Automation rule:** no.
- **API:** CreateDocument may carry specifications; UpdateDocumentSpecificationRows; ListDocumentSpecifications; ListSpecificationTypes.
- **Import:** rows of a table part can arrive through the integration or document API.
- **Goals:** not in the help
- **Spec:** specifications.md (DSPEC-05 and rules), templates.md (TPL-17)

### Write letters from an e-mail template
- **Manually:** "Шаблони листів" (letter templates) in dictionaries; when writing a letter choose a template; versions by language; activity and availability.
- **Template:** e-mail template with subject, text, type, access to the letter, default flag.
- **Automation rule:** no rule action sends a letter from a template; the "automatic mailing" below is a separate job.
- **API:** ListEMailTemplates, GetEMailTemplate, ListEMailTypes (read only).
- **Goals:** [Write letters from a template](../goals/documents.md#write-letters-from-a-template)
- **Spec:** template-emails.md, email-documents.md

### Send one letter to many persons by a schedule (mailing rules)
- **Manually:** tab "Правила розсилки" of "Шаблони листів": template, sender position, persons filter by attributes, period, extra addressees; a recipient who unsubscribed or has no e-mail is skipped; availability depends on the company's rights (it is tied to the vendor-side client list).
- **Automation rule:** no.
- **API:** ListTemplateEMailItems, GetTemplateEMailItem (read only).
- **Goals:** not in the help
- **Spec:** template-emails-mailing.md (TEM-CAMPAIGN-01), email-documents.md (EM-AUTO-01)

## Automation rules

### Let data decide signers, access, tasks and status (the rule itself)
- **Manually:** dictionary "Правила автоматизації" (automation rules): rule -> steps -> conditions (yes/no branches to another step or exit) -> actions; list view or graph; copy a rule or a step; drag to set the order; new rule is "Неактивне" until switched on. Needs the right "Правила автоматизації"; a rule applies to documents.
- **Template:** a rule is separate from the template; the same row kinds appear in both.
- **Automation rule:** this is the rule. Triggers: "Створення або зміна документа" (document creation or change, default) or "Нове штатне призначення на посаду" (a new person on a position, up to 100 documents).
- **API:** read ListAutoRules, GetAutoRule, ListAutoRuleSteps; write CreateAutoRule, UpdateAutoRule, CopyAutoRule, CreateAutoRuleStep, UpdateAutoRuleStep, CopyAutoRuleStep, CreateAutoRuleStepPlanItem (action), UpdateAutoRuleStepPlanItem, Delete*; `External/AutoRules...` paths.
- **Grows into:** one rule -> several steps with branches -> tables and functions -> rules managed from an integration.
- **Goals:** [Signers, routes and access appear by themselves](../goals/control.md#signers-routes-and-access-appear-by-themselves)
- **Spec:** automation-rules.md (ARULE-01..14), automation-rules-ui.md (ARULE-UI-17), automation-rules-execution.md (ARX-15)

### Conditions: when a step applies
- **Manually:** step "Умови": groups of conditions (and / or), a field or attribute or function, operator, value or formula; "рядки" and "у яких" for signer rows ("є підписант (поставлено)"); "Таблиця правил" and "Функція.[Назва]" read a table.
- **API:** the step condition travels in UpdateAutoRuleStep.
- **Goals:** [One table instead of dozens of rules](../goals/control.md#one-table-instead-of-dozens-of-rules)
- **Spec:** automation-rules-conditions.md (ARULE-15..21, ARULE-ROW), automation-rules-execution-steps.md (ARXC-01..06)

### Rule action: add a signer or approver (visa, agreement, approval, signing)
- **Automates:** the client function "who signs this document" - the row in "Процес підписання" for the signer the formula finds (a position, a contact, a counterparty).
- **Variants:** "Віза", "Погодження", "Затвердження", "Підпис", public signing, joint (group) signing; a signer's own signatures are not cancelled unless the flag "Відміняти підписи заради етапу" is set; vacant positions can be skipped.
- **Goals:** [Our signer and the counterparty's signer should be added automatically](../goals/signing.md#our-signer-and-the-counterpartys-signer-should-be-added-automatically)
- **Spec:** automation-rules.md (ARULE-12, "Виды действий"), automation-rules-execution-steps.md (ARXC-08, 10, 11)

### Rule action: send to execution, resolution, for information
- **Automates:** distribution rows "До виконання", "До розгляду" with resolution, "До відома" that people add in "Розсилка документа".
- **Goals:** [Turn a document into assignments](../goals/control.md#turn-a-document-into-assignments)
- **Spec:** automation-rules.md (SendType Execution 30, Resolution 35, Information 40)

### Rule action: send through СЕВ ОВВ (government exchange)
- **Automates:** sending a document to a state body by the exchange row; needs a recipient.
- **Goals:** not in the help
- **Spec:** automation-rules.md (SendType 41-46, 51, 52, ARULE-12)

### Rule action: register the document
- **Automates:** registration in a journal (or journal by a formula), by the system or by the executor.
- **Goals:** [Who registers: me, a clerk, or nobody?](../goals/documents.md#who-registers-me-a-clerk-or-nobody)
- **Spec:** automation-rules.md (Registration 350; ChangingAttributes: IsAutoRegistration, JournalFormula)

### Rule action: create a task
- **Automates:** "Створити задачу" - a task with name, description, executor, owner, deadline in days; can open the document to the task's participants; a formula can insert the registration number into the name.
- **Goals:** [Turn a document into assignments](../goals/control.md#turn-a-document-into-assignments)
- **Spec:** automation-rules.md (AddTask 530, ARULE-12), automation-rules-execution-steps.md (ARX-09 task access)

### Rule action: change the document (type, template, status, fields, parties, tags, links)
- **Automates:** the manual edits "тип документа", "шаблон", "кастомний статус", field values (empty value clears), "Сторони" (counterparties, also those named in the subject), tags and links.
- **Variants:** "Змінити документ" (ModifyDocument), "Змінити теги" (ModifyDocumentTags), "Записати посаду в атрибут контрагента" (write the position into a counterparty attribute, for incoming Вчасно documents).
- **Goals:** [Documents fill in by themselves](../goals/documents.md#documents-fill-in-by-themselves)
- **Spec:** automation-rules.md ("Изменяемые атрибуты"), automation-rules-execution-steps.md (ModifyDocument, ModifyDocumentTags, AddPositionToAgentProperty 525)

### Rule action: change the document's executor
- **Automates:** the manual "Змінити виконавця" of the document.
- **Goals:** [Hand a task to someone else (vacation, overload)](../goals/control.md#hand-a-task-to-someone-else-vacation-overload)
- **Spec:** automation-rules.md (ChangeExecutor 500)

### Rule action: open or close access to the document
- **Automates:** adding or removing people from the work group of a document ("Доступ"), and the document blocking row (a blocking action added to the plan).
- **Goals:** [Nobody switches off the rules in a document](../goals/control.md#nobody-switches-off-the-rules-in-a-document)
- **Spec:** automation-rules.md (OpenAccess 560, CloseAccess 563, OpenDocumentBlocking 565)

### Rule action: start or stop the document's plan; reject or delete the document
- **Automates:** the buttons "Направити" (launch the plan), stop the plan, "Відхилити документ" (reject: closes registration and recalls signings; only for a project), delete.
- **Goals:** not in the help
- **Spec:** automation-rules-execution-steps.md (LaunchPlan, StopPlan, CancelDocument, DeleteDocument), automation-rules.md (511-521)

### Rule action: automatic tags by AI
- **Automates:** tagging a document by the AI service when the company turned automatic tagging on; spam is skipped.
- **Goals:** not in the help
- **Spec:** automation-rules-execution.md (ARX-10, "AITagging")

### New person on a position gets the right documents (assignment trigger)
- **Manually:** rule with the trigger "Нове штатне призначення на посаду" and conditions on the assigned position; "Порахувати" counts documents, the limit is 100.
- **Automation rule:** results are one-way: they are not removed later by a normal pass.
- **Goals:** [A new person on a position gets the needed documents automatically](../goals/people.md#a-new-person-on-a-position-gets-the-needed-documents-automatically)
- **Spec:** automation-rules-execution.md (ARX-15, 16), automation-rules-ui.md (ARULE-UI-17, 18)

### Apply a changed rule to existing documents, stop and resume rules
- **Manually:** "Перерахувати" (recalculate) on one rule or all; "Масове перерахування"; in a document: stop or resume rules, or full reset (hard update to what the rules say); the system shows a progress bar; an administrator can pause company automation (banner for everyone) and sees repeated changes and a stop summary.
- **API:** PlanAutoRuleProcessing, GetAutoRuleProcessingTotal, UpdateAutomatedProcessesWorking, GetAutomationStopSummary; StopDocumentAutoRules, LaunchDocumentAutoRules, ProcessDocumentAutoRules (`External/Documents/{DocumentId}/...`).
- **Goals:** [Apply a changed rule to existing documents](../goals/control.md#apply-a-changed-rule-to-existing-documents), [Change rules safely and see why one failed](../goals/control.md#change-rules-safely-and-see-why-one-failed)
- **Spec:** automation-rules.md (ARULE-18), automation-rules-execution.md (ARX-01..03, 12..14)

### See why a rule did or did not work
- **Manually:** document journal of rule application; per-rule journal "Журнал правила"; counter "Документів з помилками налаштування" (action that cannot run: no executor, inactive position, group without staff).
- **API:** ListDocumentAutoRuleProcessedStepItems, ListAutoRuleProcessedStepItems, ListTroubledAutoRuleProcessedStepItems.
- **Goals:** [Change rules safely and see why one failed](../goals/control.md#change-rules-safely-and-see-why-one-failed)
- **Spec:** automation-rules.md (ARULE-22), automation-rules-execution.md (log reading, ARX-14)

## Calendars and meetings

### Schedule a meeting and see when everyone is free
- **Manually:** "Календар" -> a slot: subject, start, end, "Весь день", participants (colleagues, contacts, groups, positions), place, description, files, reminders (default 15 minutes before); busy/free of the participants is shown; others see a private meeting as "Зайнято".
- **Template / rule:** no.
- **API:** ListCalendarEvents (`GET External/Documents/CalendarEvents`), InviteCalendarEventAttendees; no route to create an event.
- **Import:** external calendar sync (below).
- **Grows into:** manual meeting -> recurrence -> external calendar sync -> Teams meetings.
- **Goals:** [Schedule a meeting and see when everyone is free](../goals/control.md#schedule-a-meeting-and-see-when-everyone-is-free)
- **Spec:** docum-calendars.md (cal-board-rule-16..22), events.md

### Answer an invitation, change or move a meeting
- **Manually:** participants accept or decline; drag an event on the board to move; for a recurring one choose "Тільки ця подія", "Ця і наступні", "Всі події".
- **Goals:** [A weekly meeting that repeats](../goals/control.md#a-weekly-meeting-that-repeats)
- **Spec:** docum-calendars.md (cal-board-rule-12), events.md

### A weekly meeting that repeats
- **Manually:** recurrence block in the event form (daily, weekly, monthly; end date or "до тих пір"); exceptions per occurrence.
- **Goals:** [A weekly meeting that repeats](../goals/control.md#a-weekly-meeting-that-repeats)
- **Spec:** docum-calendars.md (cal-board-rule-12, 20), events.md

### Separate calendars (per position, project, payments) and sharing
- **Manually:** list "Календарі" on the left: "+" adds a calendar (type, e.g. payments), tick to show or hide, "Доступні мені" lists others' calendars; the access button shares an own calendar. A first default calendar is created at the first opening if none exists.
- **API:** ListCalendarTypes, ListCalendarEventTypes, ListCalendarEventLocations (dictionaries, read).
- **Goals:** [Separate calendars: per position, project, payments](../goals/control.md#separate-calendars-per-position-project-payments)
- **Spec:** docum-calendars.md (cal-board-rule-1..6)

### Not enter meetings twice: sync with Microsoft (Teams) calendar
- **Manually:** "Календар" -> "Зовнішні календарі" -> connect an account -> choose the external calendar and the Docum calendar and the direction (both ways by default, or one way). Microsoft is on in production; Google is switched off. Not available in a company with encryption.
- **Automation rule:** none; Teams: every new event created in Schrift in a Teams-capable Microsoft calendar becomes a Teams meeting by itself, the link arrives into the event's description a little later.
- **Import:** changes from the external calendar come into Schrift; changes made in Schrift go out; an unreachable provider is retried, not lost.
- **Grows into:** one employee's calendar -> shared meeting with several participants' copies.
- **Goals:** [Not enter meetings twice - Microsoft Teams](../goals/control.md#not-enter-meetings-twice---microsoft-teams)
- **Spec:** connections.md (cal-connection-*), meetings.md (rule 7), synchronization.md, inbound.md, outbound.md, webhooks.md
