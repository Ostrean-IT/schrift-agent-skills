# Functions: Company, people, rights, notifications and billing

Every path to each function, from the product specification (22.12.2026). How to use: [../functions.md](../functions.md).

## Company, structure and employees

### Start working: create a company, try for free, demo company
- **Manually:** after registration create a company in the account lobby; a new company starts on the "Free" tariff; one person may own up to 5 free companies; a demo company and the introductory tour are offered from the avatar menu.
- **API:** no External API route.
- **Grows into:** Free -> paid tariff (see "Tariffs and payment") -> several organizations in one company -> corporate login and security settings.
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)
- **Spec:** organizations/companies (CMP-12, ROLE-27), billing/tariff-limits (LIM-01, LIM-07), platform/navigation-elements.

### Change the company name, logo, country, language or web address
- **Manually:** "Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію" (company info); domain name 3-63 characters, changeable at most once an hour, only on a paid tariff; the last 3 domain names keep working as links; language change recreates the welcome task and support chat in the new language.
- **API:** no External API route.
- **Grows into:** company profile -> custom domain for company links -> company-wide settings.
- **Goals:** [Change the company name, logo or web address](../goals/people.md#change-the-company-name-logo-or-web-address)
- **Spec:** organizations/company-account (ACC-02, ACC-03, ACC-06), organizations/companies (CMP-05, CMP-08), billing/tariff-limits (FREE-04).

### Close the company, restore it, or take a copy of its documents
- **Manually:** "Акаунт компанії" -> deletion block (owner only; the company is marked, final deletion after 14 days, "Відновити" cancels the mark); a company with no activity is warned and deleted automatically (see the correction in the goals); the backup block lists finished copies to download and the button "Зробити бекап даних" opens the download of an archive of documents for a chosen period.
- **API:** no External API route.
- **Grows into:** one-off archive download -> regular export outside Schrift (via the External API read routes).
- **Goals:** [Close the company or my own account](../goals/people.md#close-the-company-or-my-own-account); the archive download is not in the help.
- **Spec:** organizations/company-account (ACC-07, ACC-08), organizations/companies (CMP-03, CMP-09). Note: the restore button of the company card has a documented defect on its current path, so promise restoring only through the deletion link.

### Company-wide settings and defaults
- **Manually:** "Акаунт компанії" -> "Загальні налаштування": open information exchange and task assignment between all employees (two separate switches), default edit rights for working-group members and external contacts, offering the working group access to a new event, the term for changing or deleting events (24 hours by default), working schedule and counting due dates in working time only, optional signature types (visa, approval), group signing, resolutions, signature stamps and QR code, spam index (default 6), creating documents without a template, blocking access of a new holder to the predecessor's personal chats.
- **Automation rule:** the company switch that stops all automation rules is in the same settings.
- **API:** no External API route.
- **Grows into:** defaults here -> per-object overrides -> templates and rules that preset the same values.
- **Goals:** [Who may write to or assign tasks to whom](../goals/people.md#who-may-write-to-or-assign-tasks-to-whom), [Keep confidential documents](../goals/people.md#keep-confidential-documents-among-trusted-people); most settings are not in the help.
- **Spec:** organizations/company-settings (CST-05..CST-14, list of settings).

### Build the structure: organizations, departments, positions
- **Manually:** "Довідники" -> "Організаційна структура" -> "Створити" (or department row -> tab "Посади"); a position gets the basic roles and, by default, the role "Зовнішні комунікації"; positions in a department can write to each other at once; a department can have its own administrators (Pro and higher).
- **Import:** Excel import of the structure (download template, fill, upload); repeated import does not duplicate when external keys are used; also the External API dictionary import.
- **API:** `GET External/Dictionaries/Organizations`, `Departments`, `Positions` (+ by id); create, change and delete of organizations, departments and positions also exist in the External API per the specification (`POST/PATCH/DELETE`, key needs the right to change the organization structure) - not listed in endpoints.md; bulk: `POST External/Dictionaries/Import`.
- **Grows into:** a handful of positions by hand -> Excel import -> structure kept in sync from an HR system through the API -> routing by position in templates and rules.
- **Goals:** [Set up departments and positions](../goals/people.md#set-up-departments-and-positions), [Several legal entities in one account](../goals/people.md#several-legal-entities-товфоп-in-one-account)
- **Spec:** organizations/structure (STR-02..STR-22), organizations/structure-ui, integrations/external-api-routes (dictionary routes).

### Reorganize: move, deactivate or delete departments and positions
- **Manually:** element card; move a department (with its subdepartments and positions) or a position to another place; deactivate a position only when it has no active assignment, a department only without active children; delete only when nothing references it, the hint on the disabled "Видалити" lists the blocking references; history of changes tab on each element.
- **API:** per the specification the External API has `PATCH` and `DELETE` for these elements; no route for move or activate/deactivate.
- **Grows into:** one-off restructuring -> structure history as an audit trail.
- **Goals:** [Reorganize: move, hide or remove departments and positions](../goals/people.md#reorganize-move-hide-or-remove-departments-and-positions)
- **Spec:** organizations/structure (STR-07, STR-12, STR-13, STR-15, STR-18, STR-19, STR-22, STR-30).

### Add an employee and invite them
- **Manually:** "Організаційна структура" -> "Створити" -> "Співробітника"/"Посаду"/"Призначення", or the directory "Співробітники"; an employee may be created with only an e-mail and invited later; the invitation letter is valid 7 days from the last send, it can be resent or cancelled ("Скасувати запрошення"); on Free the count of users includes invited employees.
- **Import:** employees with e-mail via the Excel/dictionary import; invitation is sent afterwards.
- **API:** `GET External/Dictionaries/Employees`, `Employees/{EmployeeId}`; creating and changing employees, `PUT .../Employees/{EmployeeId}/Invitation` and `.../RevokeInvitation` exist per the specification - not listed in endpoints.md.
- **Grows into:** manual hiring -> import from a table -> automatic hiring from an HR system via the API -> a rule that sends the new person the documents to acknowledge.
- **Goals:** [Hire: add an employee and give access](../goals/people.md#hire-add-an-employee-and-give-access)
- **Spec:** organizations/employees (EMP-01, EMP-04), identity-access/onboarding-invitations (ONB-INV-REVOKE-01), billing/tariff-limits (LIM-07).

### Put an employee on a position: staff, acting, referent, for a period
- **Manually:** assignment window (from the position card or the employee card): type "Штатне", "Виконання обов'язків" or "Реферування", start and end date, access level, roles; one staff and one acting person per position at a time, any number of referents; the start date can be changed only to a future date.
- **Automation rule:** the trigger "Нове штатне призначення на посаду" runs a rule over matching documents (up to 100); acting and referent assignments do not trigger it.
- **API:** `GET External/Dictionaries/Assignments`, `Positions/{PositionId}/Assignments`, `Assignments/Current`; `POST External/Dictionaries/Assignments` (create); change and delete also exist per the specification.
- **Import:** dictionary import creates assignments together with positions and employees.
- **Grows into:** hand assignment -> fixed-term assignments prepared in advance -> assignments created by an HR integration.
- **Goals:** [An employee leaves or works for a fixed term](../goals/people.md#an-employee-leaves-or-works-for-a-fixed-term), [A new person on a position gets the needed documents automatically](../goals/people.md#a-new-person-on-a-position-gets-the-needed-documents-automatically)
- **Spec:** organizations/assignments (ASG-01..ASG-10), organizations/assignments-recalculation (ASG-11..ASG-14).

### End access: finish an assignment, deactivate or block an employee
- **Manually:** assignment action "Припинити призначення" (a date set to now) keeps the history; with no other active assignment the person loses the company; an assignment already used in events cannot be deleted, only finished; "Заблокувати" on the employee card (not oneself, not someone without a user); a block is lifted by itself when no active assignment remains; an employee with active assignments cannot be deactivated; the system letters about a new or ending assignment go to the person.
- **API:** `PATCH`/`DELETE` of assignments and employees exist per the specification; no route for blocking.
- **Grows into:** manual off-boarding -> off-boarding by HR integration -> handover of the position's documents (see below).
- **Goals:** [An employee leaves or works for a fixed term](../goals/people.md#an-employee-leaves-or-works-for-a-fixed-term)
- **Spec:** organizations/assignments (ASG-06..ASG-08), organizations/employees (EMP-06..EMP-10), organizations/assignments-recalculation (ASG-13, ASG-14).

### Hand over a position's documents and tasks to a successor
- **Manually:** "Довідники" -> "Організаційна структура" -> position -> "Змінити доступ до об'єктів": transfer all or part of the documents and tasks to another position, close or open access; personal chats only with "Включно з особистими чатами"; the company switch hides the predecessor's one-to-one chats from the new holder.
- **Automation rule:** the trigger "Нове штатне призначення на посаду" feeds the newcomer the documents they must acknowledge.
- **API:** no External API route.
- **Grows into:** manual transfer on each leave -> template/rule that routes by position so the work follows the position, not the person.
- **Goals:** [An employee leaves: hand their work to a successor](../goals/people.md#an-employee-leaves-hand-their-work-to-a-successor)
- **Spec:** documents/access (transfer of objects between positions), organizations/company-settings (ControlAccessDenyObjects).

### Cover an absent person: delegate to an acting person or a referent
- **Manually:** employee profile -> "Мої посади" -> "Делегувати повноваження": only the holder of a staff assignment delegates; the delegate must be able to receive information from the position (a send rule "Inform", or the company switch of open information exchange which is on by default); the delegate's access level is not higher than the delegator's and at least one base role is passed; the delegator can change dates, level and roles, or remove the delegate.
- **API:** no External API route for delegation (an administrator creates a time-limited assignment instead).
- **Grows into:** delegation by hand -> assignments prepared in advance by an administrator -> signer/executor replacement in active tasks.
- **Goals:** [A person is away for a long time](../goals/people.md#a-person-is-away-for-a-long-time)
- **Spec:** organizations/delegation (DLG-01..DLG-08).

### Who may write to whom and assign tasks to whom
- **Manually:** two company switches (open information exchange, open task assignment, both on by default); when off, rules are set per position in tab "Комунікації" of the position; the last manual setup returns when the switch is turned on again; a position can block an external counterparty or person.
- **API:** no External API route.
- **Grows into:** open company -> department-level rules -> per-position rules for large or regulated companies.
- **Goals:** [Who may write to or assign tasks to whom](../goals/people.md#who-may-write-to-or-assign-tasks-to-whom)
- **Spec:** organizations/send-rules, organizations/company-settings (CST-05), organizations/structure (STR-27..STR-29).

### Registration journals: who registers and who sees every document of a journal
- **Manually:** directory of journals -> access rights: "Реєстрація" and "Читання" per position; reading opens the journal's documents without invitation.
- **API:** `GET External/Dictionaries/Journals`; `PATCH External/Dictionaries/Journals` (who may register and view; changes access to many documents at once).
- **Grows into:** one journal by hand -> journals per department -> rights updated by integration.
- **Goals:** [A clerk or auditor sees every document of a journal](../goals/people.md#a-clerk-or-auditor-sees-every-document-of-a-journal)
- **Spec:** organizations/journals.

## Roles, rights and login

### Give each person exactly the rights they need: roles and access levels
- **Manually:** directory "Ролі" ("+Роль", checkboxes of permissions, system roles cannot be edited, unused roles are archived or deleted); roles of a position in the structure; roles of one assignment in the employee row, tab "Ролі"; access level "Базовий"/"Конфіденційний"/"Секретний" on the assignment (an acting person or a referent may get a lower level than the staff employee); a change of a role recalculates permissions at once.
- **API:** `GET External/Dictionaries/Roles`; roles come in every assignment answer (`Roles`); no route to create or edit a role.
- **Import:** roles of assignments can be passed in dictionary import and assignment create/update.
- **Grows into:** system roles -> custom roles per function -> roles per assignment for exceptions.
- **Goals:** [Give each person exactly the rights they need](../goals/people.md#give-each-person-exactly-the-rights-they-need)
- **Spec:** organizations/roles-permissions (ROLE-17..ROLE-35), organizations/roles-ui, organizations/permissions-registry.

### A department head administers only their department
- **Manually:** department row -> tab "Адміністратори" -> add a position (Pro and higher; on Free a banner offers the upgrade); the administrator manages positions, subordination, employees, invitations, blocks and assignments in the department and its subdepartments; the rights granted are only those of the typical new-position set.
- **API:** no External API route.
- **Grows into:** one company administrator -> department administrators -> per-department structure ownership.
- **Goals:** [A department head manages only their department](../goals/people.md#a-department-head-manages-only-their-department)
- **Spec:** organizations/structure (STR-23..STR-26), organizations/roles-permissions (ROLE-35), billing/tariff-limits (FREE-07).

### Owner role, owner left, superadmin mode
- **Manually:** several owners are possible; only a staff owner gives or takes the role "Власник"; another owner or administrator can take it off after 14 days of the owner's absence; if no owner entered for 7 days, an administrator can give the role; the role of a blocked owner is protected from non-owners; "Режим суперадміна" is given only by a staff owner; if all owners are blocked by a non-owner, restoring goes only through support.
- **API:** no External API route.
- **Grows into:** one owner -> two owners as insurance -> superadmin mode for audits.
- **Goals:** [Who controls the company if the owner left or is absent?](../goals/people.md#who-controls-the-company-if-the-owner-left-or-is-absent), [Fix a problem or check who did what (superadmin)](../goals/people.md#fix-a-problem-or-check-who-did-what-superadmin)
- **Spec:** organizations/roles-permissions (ROLE-17, ROLE-21, ROLE-27, ROLE-28, ROLE-34), organizations/assignments (ASG-05).

### Change an employee's login e-mail
- **Manually:** the user changes their own login in the account settings (a link goes to the new address, the password is required, an empty account on that address is deleted first); in a company with external SSO an owner or administrator changes the e-mail of an SSO employee in the employee card; otherwise an administrator adds a new employee on the same position and invites the new e-mail.
- **API:** `PUT External/Dictionaries/Employees/{EmployeeId}/Login` per the specification (SSO companies only) - not listed in endpoints.md.
- **Grows into:** manual change -> SSO-managed logins.
- **Goals:** [An employee lost the account or wants another login e-mail](../goals/people.md#an-employee-lost-the-account-or-wants-another-login-e-mail)
- **Spec:** organizations/employees (EMP-09), identity-access/onboarding-login-change.

### Register, sign in, recover the password, manage devices
- **Manually:** registration by e-mail and password, or Google or Apple; the e-mail is confirmed by a code; "Скинути пароль?" on the login page; in the account the list of devices with "sign out" of other devices; after 5 wrong passwords the password form is locked for 5 minutes; trusted devices skip the second factor.
- **API:** no External API route.
- **Grows into:** personal login -> mandatory 2FA or certificate identification -> corporate SSO.
- **Goals:** [Protect my account](../goals/people.md#protect-my-account)
- **Spec:** identity-access/authentication (auth-password, auth-apple, auth-recovery), identity-access/accounts-ui, identity-access/onboarding.

### Two-factor authentication: own and required for the company
- **Manually:** user account -> "Авторизація" -> authenticator app (code every 30 seconds); a company administrator can require it for all employees or only for owners and administrators ("Акаунт компанії" -> "Безпека"); the setting is saved only when the administrator's own 2FA is on.
- **API:** no External API route.
- **Grows into:** personal 2FA -> required for administrators -> required for all -> plus certificate identification.
- **Goals:** [Protect my account](../goals/people.md#protect-my-account), [Require 2FA or a КЕП from all employees](../goals/people.md#require-2fa-or-a-кеп-from-all-employees)
- **Spec:** identity-access/authentication (MFA rules), organizations/company-account (ACC-09), organizations/companies (CMP-07).

### Require identification by a qualified electronic signature (КЕП/УЕП)
- **Manually:** "Акаунт компанії" -> "Безпека": the administrator confirms and passes the identification himself first; the certificate's code must match the employee's identification code; validity from 1 to 365 days or unlimited, per device/browser.
- **API:** no External API route.
- **Grows into:** certificate check for sensitive companies -> together with mandatory 2FA.
- **Goals:** [Require 2FA or a КЕП from all employees](../goals/people.md#require-2fa-or-a-кеп-from-all-employees)
- **Spec:** identity-access/certificates, organizations/company-account (ACC-10), organizations/companies (CMP-06), organizations/employees (EMP-16).

### Log in through the corporate account (SSO)
- **Manually:** "Адміністрування" -> "Акаунт компанії" -> "Інтеграції": Auth0 or Microsoft Entra ID; an SSO company is entered through SSO only; a user logged in only by SSO sees only that company; the flag "Активувати гібридну авторизацію (без SSO)" on an employee allows password login for freelancers and administrators; login by company ID or custom domain.
- **API:** no External API route.
- **Grows into:** SSO for the company -> hybrid exceptions -> login changes managed by an administrator.
- **Goals:** [Log in with our corporate account (SSO)](../goals/people.md#log-in-with-our-corporate-account-sso)
- **Spec:** identity-access/authentication (SSO rules), organizations/employees (EMP-09, scenario 5).

### Keys for integrations and the AI assistant
- **Manually:** employee profile -> "Мої посади" -> create an API key on an assignment; flags "Тільки для читання" and "Для ШІ" are fixed at creation; the key's term follows the assignment and it is revoked when the assignment ends or is deleted; only your own assignment's keys can be issued and revoked; the company owner decides whether the AI may do irreversible actions; the right "API лише ActAs" makes the AI see only what a person sees.
- **API:** the key is the way into the External API itself; keys per assignment are issued only in the web app.
- **Grows into:** a personal read-only key -> integration key per position -> AI assistant key -> webhooks to the integrator.
- **Goals:** [Let an AI assistant work without risk](../goals/people.md#let-an-ai-assistant-work-without-risk)
- **Spec:** organizations/delegation (DLG-09..DLG-12), organizations/employee-profile-api (key creation), identity-access/identity-internal-api (assignment key).

### Delete my own account
- **Manually:** user account settings; confirmation by password, or - for someone who signs in with Google - a separate fresh Google confirmation; the account is marked for 14 days and can be restored by logging in within that time; a sole owner first passes ownership or deletes the company.
- **API:** no External API route.
- **Grows into:** one-off; the company owner's closure is a separate path (see above).
- **Goals:** [Close the company or my own account](../goals/people.md#close-the-company-or-my-own-account)
- **Spec:** identity-access/identity-events-jobs (DEL-ID-01), identity-access/identity-service-api (Google deletion confirmation).

### Work in several companies and positions
- **Manually:** main menu -> positions list (open tabs reload, unsaved changes are listed); mobile: tap the company logo; letters go "Відправник" from any own position's mailbox, calls "Дзвонити від імені"; a company with overdue payment is marked in the list.
- **API:** no External API route; a key works for one assignment only.
- **Grows into:** one position -> several positions in one company -> several companies in one account.
- **Goals:** [I have several positions or companies](../goals/people.md#i-have-several-positions-or-companies)
- **Spec:** identity-access/contexts, platform/navigation, organizations/companies (CMP-14).

### Own profile, appearance and availability status
- **Manually:** employee profile tabs: personal data and contacts, mailboxes, "Мої посади", external communications, signature (facsimile), "Налаштування оформлення" (interface scale 50-150 percent, which main-menu sections to show, always open the created object), notification tab; status "Онлайн", "Не турбувати", automatic "Скоро повернуся" after 2 minutes away, own status with an emoji; user account: language, time zone, photo, marketing mails on or off.
- **API:** no External API route.
- **Grows into:** personal tuning -> work style of "Комунікації" -> notification settings.
- **Goals:** [Make the interface fit me](../goals/people.md#make-the-interface-fit-me), [Let colleagues see whether I am available](../goals/people.md#let-colleagues-see-whether-i-am-available)
- **Spec:** organizations/employee-profile (EP-01, EP-21..EP-24), organizations/employee-profile-api, communications/realtime-presence, identity-access/accounts-ui.

### Continue from a guest link as an employee
- **Manually:** an employee sees the companies that sent guest links to their e-mail and imports their objects into a chosen company and position, or hides the sender's links; a guest who has a company of their own can move the work to Schrift Intercompany from the guest page.
- **API:** no External API route.
- **Grows into:** guest link -> import into own company -> exchange between companies.
- **Goals:** not in the help
- **Spec:** identity-access/guest-link-import, identity-access/guest-migration, identity-access/guest-ui.

## Notifications and messages

### Get notified: e-mail for new events and today's tasks
- **Manually:** employee profile -> tab "Email сповіщення": new events when you were inactive (once an hour or once in 4 hours, only for events not read in time) and "Контрольні задачі на сьогодні" daily at a chosen hour 09:00-18:00 (only if you were active in the company during the last day); the letter links to "Розібрати".
- **Automation rule:** a rule action that adds a recipient with a notification feeds the same channels.
- **API:** no External API route; with a key, messages and notes can carry `IsNotify` and `Targets` (see endpoints.md).
- **Grows into:** letters per user -> push in the mobile app -> webhooks to the company's own system.
- **Goals:** [Too many or too few notifications](../goals/notifications.md#too-many-or-too-few-notifications), [I rarely log in - how do I not miss things?](../goals/notifications.md#i-rarely-log-in---how-do-i-not-miss-things)
- **Spec:** communications/email-flows (REG-08, REG-09), organizations/employee-profile (EP-22).

### Mobile push and the badge
- **Manually:** install the app and log in; push goes to the devices the user worked on; it can be switched off per device in the phone settings; a device unused for 2 months stops receiving push; the badge on the icon is the unread count over all companies; push with a delayed date (task reminder, calendar reminder) is cancelled when the reminder is cancelled or the event is read elsewhere.
- **API:** no External API route.
- **Grows into:** push on a phone -> incoming call push -> reminders from tasks and the calendar.
- **Goals:** [Too many or too few notifications](../goals/notifications.md#too-many-or-too-few-notifications), [Work from my phone](../goals/notifications.md#work-from-my-phone)
- **Spec:** communications/push (PUSH-DEV rules), communications/push-registry.

### Live signals in the app and who is online
- **Manually:** counter by the section name, pop-up top right, red dot on the browser tab, swinging bell for other positions with unread events; the online status of colleagues (online, away, offline) with the last activity time in the employee card.
- **API:** no External API route.
- **Grows into:** signals in the web app -> push on the phone -> e-mail digest.
- **Goals:** [Notice new events while I work elsewhere](../goals/notifications.md#notice-new-events-while-i-work-elsewhere)
- **Spec:** communications/realtime, communications/realtime-presence (RT-RULE-07..RT-RULE-13), communications/realtime-messages.

### Choose who is notified when you write or share
- **Manually:** a bell next to every recipient: bell on - the recipient gets a new event with counter, "Розібрати", e-mail and push; bell off - silent access; "Робоча група" as a recipient; a company default offers the working group as recipient; "Відстеження подій" follows an object with notifications; a warning appears when 5 or more people will be notified.
- **Automation rule:** a rule that opens access can notify or stay silent.
- **API:** `Targets[]` with `AccessType` 25 (receiver, notified) or 50 (silent access); `IsNotify`; see endpoints.md.
- **Grows into:** one message -> working group -> rule that opens access automatically.
- **Goals:** [Make sure a colleague notices, or share quietly](../goals/notifications.md#make-sure-a-colleague-notices-or-share-quietly), [Everyone on a document sees a message, including people added later](../goals/notifications.md#everyone-on-a-document-sees-a-message-including-people-added-later)
- **Spec:** documents/favorites-notifications, documents/chats (messages and targets), organizations/company-settings (DefaultEventIsShared).

### Business e-mail on a position: connect a mailbox, send through it
- **Manually:** employee profile -> tab "Email інтеграції": add a mailbox to the position (login and password with SMTP/IMAP, or Gmail OAuth), switch it on or off, delete it; at most 5 mailboxes per position; the SMTP connection is checked on saving; Gmail is not available in an encrypted company; an administrator can connect a mailbox to any position; a letter goes through the mailbox that matches the sender address, otherwise through the system server of Schrift.
- **Import:** bulk upload of mailboxes by an integration key (not the External API).
- **API:** no External API route.
- **Grows into:** a personal mailbox -> mailboxes of positions -> automatic mapping of incoming letters to documents -> mailing by rules.
- **Goals:** [Handle e-mail together with colleagues](../goals/notifications.md#handle-e-mail-together-with-colleagues)
- **Spec:** communications/mail-mailboxes (MBX-01..MBX-08), communications/outgoing-mail, documents/incoming-mail.

### Mass mailing and unsubscribing
- **Manually:** the recipient's letter has an unsubscribe link (also for company news); the user can switch marketing mails on or off in the account settings; an address that unsubscribed or whose letters bounced is not mailed again; a sending limit protects against floods.
- **Template:** a template line of mailing sets the periods and senders of automatic mailing.
- **Automation rule:** the automatic mailing runs from a mailing rule campaign.
- **API:** no External API route.
- **Grows into:** one mailing -> mailing template -> rule-driven campaigns.
- **Goals:** not in the help
- **Spec:** communications/marketing-mail, communications/email-flows (REG-14), identity-access/accounts-ui (unsubscribe scenarios), communications/outgoing-mail (OUT-03).

### Call a colleague, a counterparty or a document's guest
- **Manually:** call button in a chat, an employee or contact card, or in a document or task header (window "Подзвонити" prefilled with people who have access; a person without access joins the working group); on the web the position is picked from your assignments; no answer for 75 seconds ends the ringing; "Приєднатися" joins an ongoing call, also from another device; a guest with a link to the document is called into the guest page; calls are end-to-end encrypted.
- **API:** no External API route.
- **Grows into:** one-to-one call -> group call (more people added during the call) -> meeting by Room ID.
- **Goals:** [Call a colleague or a counterparty](../goals/notifications.md#call-a-colleague-or-a-counterparty), [Discuss this document by voice](../goals/notifications.md#discuss-this-document-by-voice)
- **Spec:** communications/calls (CALLS-CREATE and related), communications/calls-api, communications/push-registry (call push).

### Hold a meeting by Room ID, also with people outside Schrift
- **Manually:** "Дзвінки" -> "Створити Room ID" / "Підключитися з Room ID" (web: "Створити" -> "Дзвінок"); the Room ID is valid 30 days, an employee may hold up to 200 own meetings at once; up to 500 employees and 10 guests per room; a guest opens the guest link, enters a name and waits for "Допустити"; settings "Впускає лише організатор" and "Співробітники інших компаній входять без очікування"; guests leave when the last employee leaves; a meeting can be attached to a calendar event and a session is recorded in the chat.
- **API:** no External API route.
- **Grows into:** ad hoc meeting -> meeting in a calendar event series -> recurring meetings with guests.
- **Goals:** [Hold a meeting, also with people who have no Schrift account](../goals/notifications.md#hold-a-meeting-also-with-people-who-have-no-schrift-account), [Can a call be overheard? Who gets into my meeting?](../goals/people.md#can-a-call-be-overheard-who-gets-into-my-meeting)
- **Spec:** communications/calls-meets (CALLS-MEET-CREATE, CALLS-MEET-GUEST-LINK, CALLS-MEET-SETTINGS, scenarios 1-25).

### Unread, pin and triage in "Комунікації"; chats
- **Manually:** see the notifications goals: work style, "Розібрати", postponed, pinned (a position keeps at most 20 pinned objects, order shared by all devices), chats, "Нотатки для себе".
- **API:** `POST External/Documents/Chats` creates a chat; `SendMessage`/`AddNote` write into it; events are read with `GET External/Documents/Events`.
- **Grows into:** personal triage -> chats per topic or department -> company news channel -> API posts from the company's own system.
- **Goals:** [Where do I see everything that came to me?](../goals/notifications.md#where-do-i-see-everything-that-came-to-me), [Start a chat with colleagues or a counterparty](../goals/notifications.md#start-a-chat-with-colleagues-or-a-counterparty)
- **Spec:** documents/inbox (rules 13-22), documents/chats; the default view of "Усі" is by access.

## Platform: tour, menu, tariff placeholders

### First steps: guided tour and tariff placeholders
- **Manually:** the introductory tour (can be repeated from the avatar menu); screens unavailable on a tariff show a placeholder with a link to "Тарифний план": history of connections and changes, history tabs of directories, Score reports, general access links, department administrators, creating more organizations, file-content search.
- **API:** no External API route.
- **Grows into:** Free -> Pro -> Premium (each placeholder names the plan that opens it).
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)
- **Spec:** platform/navigation-elements, billing/tariff-limits (FREE-01..FREE-11).

## Tariffs and payment

### Free tariff limits: what it includes and what happens at the limit
- **Manually:** Free gives 5 GB, up to 5 users (employees with an account and an active assignment plus invited ones) and 500 events a month (counted over the active period); the app warns when fewer than 100 events remain and refuses new events at the limit; paid tariffs raise users and events, Pro 100 GB and Premium 300 GB.
- **API:** no External API route; the same event limit applies to calls made with a key.
- **Grows into:** Free -> Pro -> Premium -> individual plan.
- **Goals:** [Can we start for free?](../goals/people.md#can-we-start-for-free)
- **Spec:** billing/tariff-limits (LIM-01..LIM-08, FREE-01..FREE-11).

### Choose a tariff and pay: card or bank transfer
- **Manually:** "Акаунт компанії" -> "Тарифний план": pick the plan and the period, see the calculated sum (including the remainder of the previous service and a promo code), pay by card or ask for an invoice for a bank transfer; the transfer is confirmed by the Schrift administrator after the payer reports it; the amount for the paid plan is counted by the number of employees; a return from the payment form alone does not confirm the payment; moving back to Free is possible; an individual plan is assigned only by the platform administrator.
- **API:** no External API route.
- **Grows into:** a first card payment -> saved card for automatic renewals -> invoices to the accounts department.
- **Goals:** [We need more users / what does a paid tariff give?](../goals/people.md#we-need-more-users--what-does-a-paid-tariff-give)
- **Spec:** billing/tariffs, billing/billing-ui-plans, billing/invoices-payments (INV rules).

### Saved card, automatic renewal and overdue payments
- **Manually:** a new card can be saved at payment; "Оплатити" with the saved card in the charges tab; delete the card in the payment window; at the end of the period the system issues an invoice or charges the saved card; an overdue payment shows banners and later limits the company; paying lifts the limit.
- **API:** no External API route.
- **Grows into:** manual payment each period -> saved card -> a dedicated invoice recipient for the accountant.
- **Goals:** not in the help
- **Spec:** billing/invoices-payments (scenarios 4-10, PaymentProcessJob), billing/billing-ui-modals (banners), billing/billing-ui (scenario 4).

### Invoices, receipts, payer details and invoice recipients
- **Manually:** tab "Начисления и оплаты" lists invoices and payments with PDF of the invoice and the receipt (the file appears a little after the invoice itself); payer details and currency of payments are edited in the payment window; the positions that receive invoice letters are chosen in the same tab (the list cannot be empty).
- **API:** no External API route.
- **Grows into:** looking at invoices by hand -> invoices addressed to the accountant's position -> payment notice for bank transfers.
- **Goals:** not in the help
- **Spec:** billing/billing-ui (scenarios 1-9), organizations/company-account (ACC-04), billing/invoices-payments.

### Promo code
- **Manually:** the promo field in the calculator, or the window "Промокод" for an unpaid invoice; a promo code discounts the subscription according to its conditions and can be deactivated by the company.
- **API:** no External API route.
- **Grows into:** a one-off discount -> promo from a partner campaign.
- **Goals:** not in the help
- **Spec:** billing/billing-admin-promo-codes, billing/billing-ui-modals (scenario 4).

### Encryption add-on and Enterprise request
- **Manually:** the option "Шифрування" is bought in the tariff calculator (not on Free; Pro or higher), cancelled in its own window; "Enterprise" and an individual plan are requested by a form that goes to the platform employees - sending it neither connects the plan nor changes limits.
- **API:** no External API route.
- **Grows into:** standard plan -> plan with encryption -> individual plan with its own payment terms.
- **Goals:** [Nobody, not even the vendor, can read our documents](../goals/people.md#nobody-not-even-the-vendor-can-read-our-documents)
- **Spec:** billing/billing-ui-plans, billing/billing-ui-modals (scenarios 7, 8), billing/tariffs (individual plan), billing/tariff-limits (FREE-10).
