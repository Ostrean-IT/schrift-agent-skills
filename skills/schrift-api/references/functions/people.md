# Functions: Company, people, rights, notifications and billing

Every path to each function (22.12.2026). How to use: [../functions.md](../functions.md).

## Company, structure and employees

### Start working: create a company, try for free, demo company
- **Manually:** after registration create a company in the account lobby; a new company starts on the "Free" tariff; one person may own up to 5 free companies; a demo company and the introductory tour are offered from the avatar menu.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** Free -> paid tariff (see "Tariffs and payment") -> several organizations in one company -> corporate login and security settings.
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)

### Change the company name, logo, country, language or web address
- **Manually:** "Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію" (company info); domain name 3-63 characters, changeable at most once an hour, only on a paid tariff; the last 3 domain names keep working as links; language change recreates the welcome task and support chat in the new language.
- **API:** `GET External/Customers/Profile` reads the company profile; `PUT External/Customers/Profile/Locale` changes the company language (UpdateCustomerLocale; `CustomerLocale` is required) (in the API documentation, not in endpoints.md); the name, logo, country or web address: not listed here - search the API documentation.
- **Grows into:** company profile -> custom domain for company links -> company-wide settings.
- **Goals:** [Change the company name, logo or web address](../goals/people.md#change-the-company-name-logo-or-web-address)

### Close the company, restore it, or take a copy of its documents
- **Manually:** "Акаунт компанії" -> deletion block (owner only; the company is marked, final deletion after 14 days, "Відновити" cancels the mark); a company with no activity is warned and deleted automatically (see the correction in the goals); the backup block lists finished copies to download and the button "Зробити бекап даних" opens the download of an archive of documents for a chosen period.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one-off archive download -> regular export outside Schrift (via the External API read routes).
- **Goals:** [Close the company or my own account](../goals/people.md#close-the-company-or-my-own-account); the archive download is not in the help.

### Company-wide settings and defaults
- **Manually:** "Акаунт компанії" -> "Загальні налаштування": open information exchange and task assignment between all employees (two separate switches), default edit rights for working-group members and external contacts, offering the working group access to a new event, the term for changing or deleting events (24 hours by default), working schedule and counting due dates in working time only, optional signature types (visa, approval), group signing, resolutions, signature stamps and QR code, spam index (default 6), creating documents without a template, blocking access of a new holder to the predecessor's personal chats.
- **Automation rule:** the company switch that stops all automation rules is in the same settings.
- **API:** `GET External/Customers/Settings` (ListCustomerSettings) and `PUT External/Customers/Settings` (UpdateCustomerSettings, only keys the list returns); the automation switch and the spam index have their own operations (UpdateAutomatedProcessesWorking, UpdateMaxSpamRatio) (in the API documentation, not in endpoints.md); the validation settings are changed in the web app (an API route for them is not listed here - search the OpenAPI file).
- **Grows into:** defaults here -> per-object overrides -> templates and rules that preset the same values.
- **Goals:** [Who may write to or assign tasks to whom](../goals/people.md#who-may-write-to-or-assign-tasks-to-whom), [Keep confidential documents](../goals/people.md#keep-confidential-documents-among-trusted-people); most settings are not in the help.

### Build the structure: organizations, departments, positions
- **Manually:** "Довідники" -> "Організаційна структура" -> "Створити" (or department row -> tab "Посади"); a position gets the basic roles and, by default, the role "Зовнішні комунікації"; positions in a department can write to each other at once; a department can have its own administrators (Pro and higher).
- **Import:** Excel import of the structure (download template, fill, upload); repeated import does not duplicate when external keys are used; also the External API dictionary import.
- **API:** `GET External/Dictionaries/Organizations`, `Departments`, `Positions` (+ by id); create, change and delete: `POST/PATCH/DELETE External/Dictionaries/Organizations`, `.../Departments`, `.../Positions` (key needs the right to change the organization structure; in the API documentation, not in endpoints.md); bulk: `POST External/Dictionaries/Import`.
- **Grows into:** a handful of positions by hand -> Excel import -> structure kept in sync from an HR system through the API -> routing by position in templates and rules.
- **Goals:** [Set up departments and positions](../goals/people.md#set-up-departments-and-positions), [Several legal entities in one account](../goals/people.md#several-legal-entities-товфоп-in-one-account)

### Reorganize: move, deactivate or delete departments and positions
- **Manually:** element card; move a department (with its subdepartments and positions) or a position to another place; deactivate a position only when it has no active assignment, a department only without active children; delete only when nothing references it, the hint on the disabled "Видалити" lists the blocking references; history of changes tab on each element.
- **API:** `PATCH External/Dictionaries/Departments` (`OrganizationId` with `ParentDepartmentId` moves a department, `IsActive` deactivates it), `PATCH External/Dictionaries/Positions` (`DepartmentId` moves a position, `PositionOrder`, `IsActive`), `DELETE` of both (in the API documentation, not in endpoints.md). Checks before the write: [people-writes.md](../people-writes.md).
- **Limits:** deactivating a position is refused only while it has active assignments, head roles or links to legal or working positions (`PositionCanNotDeactivate`), or material valuables (`PositionHasMaterialValuables`). Its open tasks are not blocked or reassigned and stay on the inactive position: hand them over before deactivating (in the web app this works only while the position is active).
- **Grows into:** one-off restructuring -> structure history as an audit trail.
- **Goals:** [Reorganize: move, hide or remove departments and positions](../goals/people.md#reorganize-move-hide-or-remove-departments-and-positions)

### Add an employee and invite them
- **Manually:** "Організаційна структура" -> "Створити" -> "Співробітника"/"Посаду"/"Призначення", or the directory "Співробітники"; an employee may be created with only an e-mail and invited later; the invitation letter is valid 7 days from the last send, it can be resent or cancelled ("Скасувати запрошення"); on Free the count of users includes invited employees.
- **Import:** employees with e-mail via the Excel/dictionary import; invitation is sent afterwards.
- **API:** `GET External/Dictionaries/Employees`, `Employees/{EmployeeId}`; `POST/PATCH External/Dictionaries/Employees`, `PUT .../Employees/{EmployeeId}/Invitation` and `.../RevokeInvitation` (in the API documentation, not in endpoints.md). Checks before the write: [people-writes.md](../people-writes.md).
- **Grows into:** manual hiring -> import from a table -> automatic hiring from an HR system via the API -> a rule that sends the new person the documents to acknowledge.
- **Goals:** [Hire: add an employee and give access](../goals/people.md#hire-add-an-employee-and-give-access)

### Put an employee on a position: staff, acting, referent, for a period
- **Manually:** assignment window (from the position card or the employee card): type "Штатне", "Виконання обов'язків" or "Реферування", start and end date, access level, roles; one staff and one acting person per position at a time, any number of referents; the start date can be changed only to a future date.
- **Automation rule:** the trigger "Нове штатне призначення на посаду" runs a rule over matching documents (up to 100); acting and referent assignments do not trigger it.
- **API:** `GET External/Dictionaries/Assignments`, `Positions/{PositionId}/Assignments`, `Assignments/Current`; `POST External/Dictionaries/Assignments` (create); `PATCH` and `DELETE` too (in the API documentation, not in endpoints.md). Checks before the write: [people-writes.md](../people-writes.md).
- **Import:** dictionary import creates assignments together with positions and employees.
- **Grows into:** hand assignment -> fixed-term assignments prepared in advance -> assignments created by an HR integration.
- **Goals:** [An employee leaves or works for a fixed term](../goals/people.md#an-employee-leaves-or-works-for-a-fixed-term), [A new person on a position gets the needed documents automatically](../goals/people.md#a-new-person-on-a-position-gets-the-needed-documents-automatically)

### End access: finish an assignment, deactivate or block an employee
- **Manually:** assignment action "Припинити призначення" (a date set to now) keeps the history; with no other active assignment the person loses the company; an assignment already used in events cannot be deleted, only finished; "Заблокувати" on the employee card (not oneself, not someone without a user); a block is lifted by itself when no active assignment remains; an employee with active assignments cannot be deactivated; the system letters about a new or ending assignment go to the person.
- **API:** `PATCH External/Dictionaries/Assignments` (`AssignmentEndDate`; omitted makes the assignment open-ended), `DELETE` of assignments and employees, `PATCH External/Dictionaries/Employees` `IsActive=false` deactivates; `PUT External/Dictionaries/Employees/{EmployeeId}/Lock` blocks or restores the access (UpdateEmployeeLock; always send `IsLockedOut`) (in the API documentation, not in endpoints.md). Checks before the write: [people-writes.md](../people-writes.md).
- **Grows into:** manual off-boarding -> off-boarding by HR integration -> handover of the position's documents (see below).
- **Goals:** [An employee leaves or works for a fixed term](../goals/people.md#an-employee-leaves-or-works-for-a-fixed-term)

### Hand over a position's documents and tasks to a successor
- **Manually:** "Довідники" -> "Організаційна структура" -> position -> "Змінити доступ до об'єктів": transfer all or part of the documents and tasks to another position, close or open access; personal chats only with "Включно з особистими чатами"; the company switch hides the predecessor's one-to-one chats from the new holder.
- **Automation rule:** the trigger "Нове штатне призначення на посаду" feeds the newcomer the documents they must acknowledge.
- **API:** `POST External/Positions/{PositionId}/OpenAccessToObjects` (OpenAccessToPositionObjects) opens listed documents and tasks to another position in the background - the source keeps its access, owners and executors do not change; what the position has: `GET External/Positions/{PositionId}/HandoverObjects/ObjectCounters`, `.../Selection`, `.../PrivateObjects`, `.../PropertyReferences`; progress: `GET External/Positions/HandoverObjects/Processes/{ProcessGuid}` (in the API documentation, not in endpoints.md); moving ownership and open tasks, or closing access: not listed here - search the OpenAPI file. Checks before the write: [people-writes.md](../people-writes.md).
- **Grows into:** manual transfer on each leave -> template/rule that routes by position so the work follows the position, not the person.
- **Goals:** [An employee leaves: hand their work to a successor](../goals/people.md#an-employee-leaves-hand-their-work-to-a-successor)

### Cover an absent person: delegate to an acting person or a referent
- **Manually:** employee profile -> "Мої посади" -> "Делегувати повноваження": only the holder of a staff assignment delegates; the delegate must be able to receive information from the position (a send rule "Inform", or the company switch of open information exchange which is on by default); the delegate's access level is not higher than the delegator's and at least one base role is passed; the delegator can change dates, level and roles, or remove the delegate.
- **API:** delegation: not listed here - search the OpenAPI file (an administrator can create a time-limited assignment instead).
- **Grows into:** delegation by hand -> assignments prepared in advance by an administrator -> signer/executor replacement in active tasks.
- **Goals:** [A person is away for a long time](../goals/people.md#a-person-is-away-for-a-long-time)

### Who may write to whom and assign tasks to whom
- **Manually:** two company switches (open information exchange, open task assignment, both on by default); when off, rules are set per position in tab "Комунікації" of the position; the last manual setup returns when the switch is turned on again; a position can block an external counterparty or person.
- **API:** `GET External/Positions/{PositionId}/SendRules` reads a position's rules; `PUT` of the same address replaces them (UpdatePositionSendRules); the two company switches are company settings (`PUT External/Customers/Settings`) (in the API documentation, not in endpoints.md).
- **Grows into:** open company -> department-level rules -> per-position rules for large or regulated companies.
- **Goals:** [Who may write to or assign tasks to whom](../goals/people.md#who-may-write-to-or-assign-tasks-to-whom)

### Registration journals: who registers and who sees every document of a journal
- **Manually:** directory of journals -> access rights: "Реєстрація" and "Читання" per position; reading opens the journal's documents without invitation.
- **API:** `GET External/Dictionaries/Journals`; `PATCH External/Dictionaries/Journals` (who may register and view; changes access to many documents at once); journals themselves: `GET External/Journals/{JournalId}`, and `POST External/Journals`, `PATCH`/`DELETE External/Journals/{JournalId}`, `.../Active`, `.../Move`, `.../Numeration`, `PUT External/Positions/{PositionId}/Journals` (in the API documentation, not in endpoints.md). A new functional position gets the registration right in every active journal of its department by itself.
- **Grows into:** one journal by hand -> journals per department -> rights updated by integration.
- **Goals:** [A clerk or auditor sees every document of a journal](../goals/people.md#a-clerk-or-auditor-sees-every-document-of-a-journal)

## Roles, rights and login

### Give each person exactly the rights they need: roles and access levels
- **Manually:** directory "Ролі" ("+Роль", checkboxes of permissions, system roles cannot be edited, unused roles are archived or deleted); roles of a position in the structure; roles of one assignment in the employee row, tab "Ролі"; access level "Базовий"/"Конфіденційний"/"Секретний" on the assignment (an acting person or a referent may get a lower level than the staff employee); a change of a role recalculates permissions at once.
- **API:** `GET External/Dictionaries/Roles`, `External/Roles/{RoleId}` with `.../Permissions`, `.../Positions`, `.../Employees`, `External/Positions/{PositionId}/Roles`, `External/Positions/BaseRoles`; roles of a position: `PositionRoles` in `PATCH External/Dictionaries/Positions`; of an assignment: `Roles`/`AddRoles`/`DeleteRoles` in `PATCH External/Dictionaries/Assignments`; access level: `AccessLevelId` of the assignment. Create, change, switch off and delete a role, its permissions and positions: `POST External/Roles`, `PATCH`/`DELETE External/Roles/{RoleId}`, `.../Active`, `.../Permissions`, `.../Positions` (in the API documentation, not in endpoints.md).
- **Import:** roles of assignments can be passed in dictionary import and assignment create/update.
- **Grows into:** system roles -> custom roles per function -> roles per assignment for exceptions.
- **Goals:** [Give each person exactly the rights they need](../goals/people.md#give-each-person-exactly-the-rights-they-need)

### A department head administers only their department
- **Manually:** department row -> tab "Адміністратори" -> add a position (Pro and higher; on Free a banner offers the upgrade); the administrator manages positions, subordination, employees, invitations, blocks and assignments in the department and its subdepartments; the rights granted are only those of the typical new-position set.
- **API:** `GET External/Departments/{DepartmentId}/Admins`; `POST` of the same address and `DELETE External/Departments/Admins/{DepartmentAdminId}` (in the API documentation, not in endpoints.md).
- **Grows into:** one company administrator -> department administrators -> per-department structure ownership.
- **Goals:** [A department head manages only their department](../goals/people.md#a-department-head-manages-only-their-department)

### Owner role, owner left, superadmin mode
- **Manually:** several owners are possible; only a staff owner gives or takes the role "Власник"; another owner or administrator can take it off after 14 days of the owner's absence; if no owner entered for 7 days, an administrator can give the role; the role of a blocked owner is protected from non-owners; "Режим суперадміна" is given only by a staff owner; if all owners are blocked by a non-owner, restoring goes only through support.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one owner -> two owners as insurance -> superadmin mode for audits.
- **Goals:** [Who controls the company if the owner left or is absent?](../goals/people.md#who-controls-the-company-if-the-owner-left-or-is-absent), [Fix a problem or check who did what (superadmin)](../goals/people.md#fix-a-problem-or-check-who-did-what-superadmin)

### Change an employee's login e-mail
- **Manually:** the user changes their own login in the account settings (a link goes to the new address, the password is required, an empty account on that address is deleted first); in a company with external SSO an owner or administrator changes the e-mail of an SSO employee in the employee card; otherwise an administrator adds a new employee on the same position and invites the new e-mail.
- **API:** `PUT External/Dictionaries/Employees/{EmployeeId}/Login` (SSO companies only; in the API documentation, not in endpoints.md).
- **Grows into:** manual change -> SSO-managed logins.
- **Goals:** [An employee lost the account or wants another login e-mail](../goals/people.md#an-employee-lost-the-account-or-wants-another-login-e-mail)

### Register, sign in, recover the password, manage devices
- **Manually:** registration by e-mail and password, or Google or Apple; the e-mail is confirmed by a code; "Скинути пароль?" on the login page; in the account the list of devices with "sign out" of other devices; after 5 wrong passwords the password form is locked for 5 minutes; trusted devices skip the second factor.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** personal login -> mandatory 2FA or certificate identification -> corporate SSO.
- **Goals:** [Protect my account](../goals/people.md#protect-my-account)

### Two-factor authentication: own and required for the company
- **Manually:** user account -> "Авторизація" -> authenticator app (code every 30 seconds); a company administrator can require it for all employees or only for owners and administrators ("Акаунт компанії" -> "Безпека"); the setting is saved only when the administrator's own 2FA is on; an API key of an employee without 2FA is refused from then on, so integrations on such keys stop.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** personal 2FA -> required for administrators -> required for all -> plus certificate identification.
- **Goals:** [Protect my account](../goals/people.md#protect-my-account), [Require 2FA or a КЕП from all employees](../goals/people.md#require-2fa-or-a-кеп-from-all-employees)

### Require identification by a qualified electronic signature (КЕП/УЕП)
- **Manually:** "Акаунт компанії" -> "Безпека": the administrator confirms and passes the identification himself first; the certificate's code must match the employee's identification code; validity from 1 to 365 days or unlimited, per device/browser.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** certificate check for sensitive companies -> together with mandatory 2FA.
- **Goals:** [Require 2FA or a КЕП from all employees](../goals/people.md#require-2fa-or-a-кеп-from-all-employees)

### Log in through the corporate account (SSO)
- **Manually:** "Адміністрування" -> "Акаунт компанії" -> "Інтеграції": Auth0 or Microsoft Entra ID; an SSO company is entered through SSO only; a user logged in only by SSO sees only that company; the flag "Активувати гібридну авторизацію (без SSO)" on an employee allows password login for freelancers and administrators; login by company ID or custom domain.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** SSO for the company -> hybrid exceptions -> login changes managed by an administrator.
- **Goals:** [Log in with our corporate account (SSO)](../goals/people.md#log-in-with-our-corporate-account-sso)

### Keys for integrations and the AI assistant
- **Manually:** employee profile -> "Мої посади" -> create an API key on an assignment; flags "Тільки для читання" and "Для ШІ" are fixed at creation; the key's term follows the assignment and it is revoked when the assignment ends or is deleted; only your own assignment's keys can be issued and revoked; the company owner decides whether the AI may do irreversible actions; the right "API лише ActAs" makes the AI see only what a person sees.
- **API:** the key is the way into the External API itself; keys per assignment are issued in the web app (an API route for it is not listed here - search the OpenAPI file).
- **Grows into:** a personal read-only key -> integration key per position -> AI assistant key -> webhooks to the integrator.
- **Goals:** [Let an AI assistant work without risk](../goals/people.md#let-an-ai-assistant-work-without-risk)

### Delete my own account
- **Manually:** user account settings; confirmation by password, or - for someone who signs in with Google - a separate fresh Google confirmation; the account is marked for 14 days and can be restored by logging in within that time; a sole owner first passes ownership or deletes the company.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one-off; the company owner's closure is a separate path (see above).
- **Goals:** [Close the company or my own account](../goals/people.md#close-the-company-or-my-own-account)

### Work in several companies and positions
- **Manually:** main menu -> positions list (open tabs reload, unsaved changes are listed); mobile: tap the company logo; letters go "Відправник" from any own position's mailbox, calls "Дзвонити від імені"; a company with overdue payment is marked in the list.
- **API:** not listed here - search the OpenAPI file; a key works for one assignment only.
- **Grows into:** one position -> several positions in one company -> several companies in one account.
- **Goals:** [I have several positions or companies](../goals/people.md#i-have-several-positions-or-companies)

### Own profile, appearance and availability status
- **Manually:** employee profile tabs: personal data and contacts, mailboxes, "Мої посади", external communications, signature (facsimile), "Налаштування оформлення" (interface scale 50-150 percent, which main-menu sections to show, always open the created object), notification tab; status "Онлайн", "Не турбувати", automatic "Скоро повернуся" after 2 minutes away, own status with an emoji; user account: language, time zone, photo, marketing mails on or off.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** personal tuning -> work style of "Комунікації" -> notification settings.
- **Goals:** [Make the interface fit me](../goals/people.md#make-the-interface-fit-me), [Let colleagues see whether I am available](../goals/people.md#let-colleagues-see-whether-i-am-available)

### Continue from a guest link as an employee
- **Manually:** an employee sees the companies that sent guest links to their e-mail and imports their objects into a chosen company and position, or hides the sender's links; a guest who has a company of their own can move the work to Schrift Intercompany from the guest page.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** guest link -> import into own company -> exchange between companies.
- **Goals:** not in the help

## Notifications and messages

### Get notified: e-mail for new events and today's tasks
- **Manually:** employee profile -> tab "Email сповіщення": new events when you were inactive (once an hour or once in 4 hours, only for events not read in time) and "Контрольні задачі на сьогодні" daily at a chosen hour 09:00-18:00 (only if you were active in the company during the last day); the letter links to "Розібрати".
- **Automation rule:** a rule action that adds a recipient with a notification feeds the same channels.
- **API:** not listed here - search the OpenAPI file; with a key, messages and notes can carry `IsNotify` and `Targets` (see endpoints.md).
- **Grows into:** letters per user -> push in the mobile app -> webhooks to the company's own system.
- **Goals:** [Too many or too few notifications](../goals/notifications.md#too-many-or-too-few-notifications), [I rarely log in - how do I not miss things?](../goals/notifications.md#i-rarely-log-in---how-do-i-not-miss-things)

### Mobile push and the badge
- **Manually:** install the app and log in; push goes to the devices the user worked on; it can be switched off per device in the phone settings; a device unused for 2 months stops receiving push; the badge on the icon is the unread count over all companies; push with a delayed date (task reminder, calendar reminder) is cancelled when the reminder is cancelled or the event is read elsewhere.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** push on a phone -> incoming call push -> reminders from tasks and the calendar.
- **Goals:** [Too many or too few notifications](../goals/notifications.md#too-many-or-too-few-notifications), [Work from my phone](../goals/notifications.md#work-from-my-phone)

### Live signals in the app and who is online
- **Manually:** counter by the section name, pop-up top right, red dot on the browser tab, swinging bell for other positions with unread events; the online status of colleagues (online, away, offline) with the last activity time in the employee card.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** signals in the web app -> push on the phone -> e-mail digest.
- **Goals:** [Notice new events while I work elsewhere](../goals/notifications.md#notice-new-events-while-i-work-elsewhere)

### Choose who is notified when you write or share
- **Manually:** a bell next to every recipient: bell on - the recipient gets a new event with counter, "Розібрати", e-mail and push; bell off - silent access; "Робоча група" as a recipient; a company default offers the working group as recipient; "Відстеження подій" follows an object with notifications; a warning appears when 5 or more people will be notified.
- **Automation rule:** a rule that opens access can notify or stay silent.
- **API:** `Targets[]` with `AccessType` 25 (receiver, notified) or 50 (silent access); `IsNotify`; see endpoints.md.
- **Grows into:** one message -> working group -> rule that opens access automatically.
- **Goals:** [Make sure a colleague notices, or share quietly](../goals/notifications.md#make-sure-a-colleague-notices-or-share-quietly), [Everyone on a document sees a message, including people added later](../goals/notifications.md#everyone-on-a-document-sees-a-message-including-people-added-later)

### Business e-mail on a position: connect a mailbox, send through it
- **Manually:** employee profile -> tab "Email інтеграції": add a mailbox to the position (login and password with SMTP/IMAP, Gmail OAuth, or a Gmail app password), switch it on or off, delete it; at most 5 mailboxes per position; the SMTP connection is checked on saving; Gmail OAuth is not available in an encrypted company (an app password is); an administrator can connect a mailbox to any position; a letter goes through the mailbox that matches the sender address, otherwise through the system server of Schrift.
- **Import:** bulk upload of mailboxes by an integration key (not the External API).
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** a personal mailbox -> mailboxes of positions -> automatic mapping of incoming letters to documents -> mailing by rules.
- **Goals:** [Handle e-mail together with colleagues](../goals/notifications.md#handle-e-mail-together-with-colleagues)

### Mass mailing and unsubscribing
- **Manually:** the recipient's letter has an unsubscribe link (also for company news); the user can switch marketing mails on or off in the account settings; an address that unsubscribed or whose letters bounced is not mailed again; a sending limit protects against floods.
- **Template:** a template line of mailing sets the periods and senders of automatic mailing.
- **Automation rule:** the automatic mailing runs from a mailing rule campaign.
- **API:** mailing rules: `GET/POST External/TemplateEMailItems`, `GET/PATCH/DELETE External/TemplateEMailItems/{TemplateEMailItemId}`; letter templates: `External/Templates/EMails` (in the API documentation, not in endpoints.md); the unsubscribe list: not listed here - search the OpenAPI file.
- **Grows into:** one mailing -> mailing template -> rule-driven campaigns.
- **Goals:** not in the help

### Call a colleague, a counterparty or a document's guest
- **Manually:** call button in a chat, an employee or contact card, or in a document or task header (window "Подзвонити" prefilled with people who have access; a person without access joins the working group); on the web the position is picked from your assignments; no answer for 75 seconds ends the ringing; "Приєднатися" joins an ongoing call, also from another device; a guest with a link to the document is called into the guest page; calls are end-to-end encrypted.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one-to-one call -> group call (more people added during the call) -> meeting by Room ID.
- **Goals:** [Call a colleague or a counterparty](../goals/notifications.md#call-a-colleague-or-a-counterparty), [Discuss this document by voice](../goals/notifications.md#discuss-this-document-by-voice)

### Hold a meeting by Room ID, also with people outside Schrift
- **Manually:** "Дзвінки" -> "Створити Room ID" / "Підключитися з Room ID" (web: "Створити" -> "Дзвінок"); the Room ID is valid 30 days, an employee may hold up to 200 own meetings at once; up to 500 employees and 10 guests per room; a guest opens the guest link, enters a name and waits for "Допустити"; settings "Впускає лише організатор" and "Співробітники інших компаній входять без очікування"; guests leave when the last employee leaves; a meeting can be attached to a calendar event and a session is recorded in the chat.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** ad hoc meeting -> meeting in a calendar event series -> recurring meetings with guests.
- **Goals:** [Hold a meeting, also with people who have no Schrift account](../goals/notifications.md#hold-a-meeting-also-with-people-who-have-no-schrift-account), [Can a call be overheard? Who gets into my meeting?](../goals/people.md#can-a-call-be-overheard-who-gets-into-my-meeting)

### Unread, pin and triage in "Комунікації"; chats
- **Manually:** see the notifications goals: work style, "Розібрати", postponed, pinned (a position keeps at most 20 pinned objects, order shared by all devices), chats, "Нотатки для себе".
- **API:** `POST External/Documents/Chats` creates a chat; `SendMessage`/`AddNote` write into it; events are read with `GET External/Documents/Events`.
- **Grows into:** personal triage -> chats per topic or department -> company news channel -> API posts from the company's own system.
- **Goals:** [Where do I see everything that came to me?](../goals/notifications.md#where-do-i-see-everything-that-came-to-me), [Start a chat with colleagues or a counterparty](../goals/notifications.md#start-a-chat-with-colleagues-or-a-counterparty)

## Platform: tour, menu, tariff placeholders

### First steps: guided tour and tariff placeholders
- **Manually:** the introductory tour (can be repeated from the avatar menu); screens unavailable on a tariff show a placeholder with a link to "Тарифний план": history of connections and changes, history tabs of directories, Score reports, general access links, department administrators, creating more organizations, file-content search.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** Free -> Pro -> Premium (each placeholder names the plan that opens it).
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)

## Tariffs and payment

### Free tariff limits: what it includes and what happens at the limit
- **Manually:** Free gives 5 GB, up to 5 users (employees with an account and an active assignment plus invited ones) and 500 events a month (counted over the active period); the app warns when fewer than 100 events remain and refuses new events at the limit; paid tariffs raise users and events, Pro 100 GB and Premium 300 GB.
- **API:** not listed here - search the OpenAPI file; the same event limit applies to calls made with a key.
- **Grows into:** Free -> Pro -> Premium -> individual plan.
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)

### Choose a tariff and pay: card or bank transfer
- **Manually:** "Акаунт компанії" -> "Тарифний план": pick the plan and the period, see the calculated sum (including the remainder of the previous service and a promo code), pay by card or ask for an invoice for a bank transfer; the transfer is confirmed by the Schrift administrator after the payer reports it; the amount for the paid plan is counted by the number of employees; a return from the payment form alone does not confirm the payment; moving back to Free is possible; an individual plan is assigned only by the platform administrator.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** a first card payment -> saved card for automatic renewals -> invoices to the accounts department.
- **Goals:** [We need more users / what does a paid tariff give?](../goals/people.md#we-need-more-users--what-does-a-paid-tariff-give)

### Saved card, automatic renewal and overdue payments
- **Manually:** a new card can be saved at payment; "Оплатити" with the saved card in the charges tab; delete the card in the payment window; at the end of the period the system issues an invoice or charges the saved card; an overdue payment shows banners and later limits the company; paying lifts the limit.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** manual payment each period -> saved card -> a dedicated invoice recipient for the accountant.
- **Goals:** not in the help

### Invoices, receipts, payer details and invoice recipients
- **Manually:** tab "Начисления и оплаты" lists invoices and payments with PDF of the invoice and the receipt (the file appears a little after the invoice itself); payer details and currency of payments are edited in the payment window; the positions that receive invoice letters are chosen in the same tab (the list cannot be empty).
- **API:** `GET External/Customers/Profile/InvoiceRecipients`; `PUT` of the same address (UpdateCustomerInvoiceRecipients) and `GET/PUT External/Customers/Profile/BillingSealedDocuments` (invoices and acts with the company seal; the write replaces the whole setting) with `.../AvailablePositions` (in the API documentation, not in endpoints.md); payments, invoices and payer details: not listed here - search the API documentation.
- **Grows into:** looking at invoices by hand -> invoices addressed to the accountant's position -> payment notice for bank transfers.
- **Goals:** not in the help

### Promo code
- **Manually:** the promo field in the calculator, or the window "Промокод" for an unpaid invoice; a promo code discounts the subscription according to its conditions and can be deactivated by the company.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** a one-off discount -> promo from a partner campaign.
- **Goals:** not in the help

### Encryption add-on and Enterprise request
- **Manually:** the option "Шифрування" is bought in the tariff calculator (not on Free; Pro or higher), cancelled in its own window; "Enterprise" and an individual plan are requested by a form that goes to the platform employees - sending it neither connects the plan nor changes limits.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** standard plan -> plan with encryption -> individual plan with its own payment terms.
- **Goals:** [Nobody, not even the vendor, can read our documents](../goals/people.md#nobody-not-even-the-vendor-can-read-our-documents)
