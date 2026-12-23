# Functions -> every path to them

A second table of contents over the same knowledge, built on 22.12.2026: by function - what a client can get done - instead of by goal. Use it when the person's goal is known (or the question names one function: "how do I…", "can it…") to find **every** way to reach it, not only the first one you found.

How to read an entry (open the section file, read only that entry):
- **Manually / Template / Automation rule / API / Import** - the paths that really exist; a missing line means this file names no such path - for the API, search the OpenAPI file before you say there is none. Name every path that fits the person's case, one line each - when it suits and what it costs to set up - and recommend one.
- **Grows into** - the bigger setup this path leads to (one-off by hand -> template -> rule -> integration). Offer it when the person repeats the action or speaks of many documents or people.
- **Goals** - the goal block in [goals.md](goals.md) with switch-on details and the help article; read it before you promise a menu path or a default. "not in the help" - the help center does not describe it: say it plainly and, before a firm yes, check the actual behaviour (API answer or the person's screen).
- **API** - an External API route; "not listed here - search the OpenAPI file" means this file does not name a route, not that the API lacks one: the API grows every week, so search the OpenAPI file (`SKILL.md`, "Questions about how to do something", step 7) before you answer; "(in the API documentation, not in endpoints.md)" means the route is in the published OpenAPI document but not yet in [endpoints.md](endpoints.md): read it there before calling. "After the release" - the operation is in the API documentation but not open on every Schrift server yet: a 404 or 405 answer means it is not there; offer the same change in the web app.

A line here describes the product as of 22.12.2026. When it contradicts the help center and no dated correction in a goals block settles it, tell the person both and check the actual behaviour before a firm yes or no.

## Signing, registration and document access - [functions/signing.md](functions/signing.md)


**Signing, approval and routes**
- [Send a document for approval and signing with a route of people](functions/signing.md#send-a-document-for-approval-and-signing-with-a-route-of-people)
- [Sequential and parallel signing (stages)](functions/signing.md#sequential-and-parallel-signing-stages)
- [Choose the kind of mark: signature, approval, visa, confirmation, review](functions/signing.md#choose-the-kind-of-mark-signature-approval-visa-confirmation-review)
- [Add inform / execute / review rows into the same route](functions/signing.md#add-inform--execute--review-rows-into-the-same-route)
- [Any one of a group may sign](functions/signing.md#any-one-of-a-group-may-sign)
- [Ask one more person to sign an existing document](functions/signing.md#ask-one-more-person-to-sign-an-existing-document)
- [Send the document on by itself (auto-routing)](functions/signing.md#send-the-document-on-by-itself-auto-routing)
- [Send one row or a resolution by hand](functions/signing.md#send-one-row-or-a-resolution-by-hand)
- [Deadline, auto-recall and priority of a signature](functions/signing.md#deadline-auto-recall-and-priority-of-a-signature)
- [Create the document and sign it right away](functions/signing.md#create-the-document-and-sign-it-right-away)
- [Require a mandatory approver and keep the stage order](functions/signing.md#require-a-mandatory-approver-and-keep-the-stage-order)
- [Pick signers by department, region, project or amount](functions/signing.md#pick-signers-by-department-region-project-or-amount)
- [Counterparty's main contact and our signer added automatically](functions/signing.md#counterpartys-main-contact-and-our-signer-added-automatically)
- [A manual change survives rule recalculation](functions/signing.md#a-manual-change-survives-rule-recalculation)
- [A new person took the position - sign again](functions/signing.md#a-new-person-took-the-position---sign-again)
- [Refuse, recall and cancel a signature](functions/signing.md#refuse-recall-and-cancel-a-signature)
- [Change a signed document and what happens to the signatures](functions/signing.md#change-a-signed-document-and-what-happens-to-the-signatures)
- [Agree the text first (review)](functions/signing.md#agree-the-text-first-review)
- [Several legal entities - which one signs](functions/signing.md#several-legal-entities---which-one-signs)
- [Signature policy of the company](functions/signing.md#signature-policy-of-the-company)

**Signing itself**
- [Sign with a facsimile, a key file, a token or a cloud key](functions/signing.md#sign-with-a-facsimile-a-key-file-a-token-or-a-cloud-key)
- [Make my own facsimile](functions/signing.md#make-my-own-facsimile)
- [Import a signature made elsewhere](functions/signing.md#import-a-signature-made-elsewhere)
- [Sign without being on the position](functions/signing.md#sign-without-being-on-the-position)
- [Seal and "Підпис + Печатка" in one click](functions/signing.md#seal-and-підпис--печатка-in-one-click)
- [Sign many documents at once](functions/signing.md#sign-many-documents-at-once)
- [Sign from the phone](functions/signing.md#sign-from-the-phone)
- [Prove that a signature is valid and choose its file format](functions/signing.md#prove-that-a-signature-is-valid-and-choose-its-file-format)

**Outside parties**
- [Get a document signed by a counterparty or by many people](functions/signing.md#get-a-document-signed-by-a-counterparty-or-by-many-people)
- [Public signing for people without a company](functions/signing.md#public-signing-for-people-without-a-company)

**Registration**
- [Register a signed document (number and date)](functions/signing.md#register-a-signed-document-number-and-date)
- [Choose who registers: owner, another position, automatically](functions/signing.md#choose-who-registers-owner-another-position-automatically)
- [Undo a registration](functions/signing.md#undo-a-registration)
- [Registration journals and who may register in them](functions/signing.md#registration-journals-and-who-may-register-in-them)
- [Number objects in the company format](functions/signing.md#number-objects-in-the-company-format)

**Access and document events**
- [Give a colleague or an outside contact access to a document](functions/signing.md#give-a-colleague-or-an-outside-contact-access-to-a-document)
- [See who has access and switch between viewing and editing](functions/signing.md#see-who-has-access-and-switch-between-viewing-and-editing)
- [Take access back or leave a document](functions/signing.md#take-access-back-or-leave-a-document)
- [Keep a document confidential (access level)](functions/signing.md#keep-a-document-confidential-access-level)
- [Share a document by a guest link](functions/signing.md#share-a-document-by-a-guest-link)
- [A department head or auditor sees every document of a journal](functions/signing.md#a-department-head-or-auditor-sees-every-document-of-a-journal)
- [Favourites and watching a document or a task](functions/signing.md#favourites-and-watching-a-document-or-a-task)
- [Send a message or a note inside a document](functions/signing.md#send-a-message-or-a-note-inside-a-document)
- [See who got an action and whether they read it](functions/signing.md#see-who-got-an-action-and-whether-they-read-it)
- [Follow what happens to documents from an external system](functions/signing.md#follow-what-happens-to-documents-from-an-external-system)

## Documents, fields, files and search - [functions/documents.md](functions/documents.md)


**Creating and changing documents**
- [Create a new document (by hand, from a template, from another system)](functions/documents.md#create-a-new-document-by-hand-from-a-template-from-another-system)
- [Allow or forbid documents without a template](functions/documents.md#allow-or-forbid-documents-without-a-template)
- [Create and sign in one step](functions/documents.md#create-and-sign-in-one-step)
- [Copy a document, also into another kind of document](functions/documents.md#copy-a-document-also-into-another-kind-of-document)
- [Create a linked object from a document (document, task, chat, folder, valuable, letter)](functions/documents.md#create-a-linked-object-from-a-document-document-task-chat-folder-valuable-letter)
- [Change the card of a document (subject, description, type, parties, attributes)](functions/documents.md#change-the-card-of-a-document-subject-description-type-parties-attributes)
- [Edit a document that is already signed or registered](functions/documents.md#edit-a-document-that-is-already-signed-or-registered)
- [Block a document until a condition is met](functions/documents.md#block-a-document-until-a-condition-is-met)
- [Reject (cancel) a document that is not registered](functions/documents.md#reject-cancel-a-document-that-is-not-registered)
- [Delete a document, restore it, delete for good](functions/documents.md#delete-a-document-restore-it-delete-for-good)
- [Archive a registered document](functions/documents.md#archive-a-registered-document)
- [Send a document to participants, for acquaintance or further after registration](functions/documents.md#send-a-document-to-participants-for-acquaintance-or-further-after-registration)
- [Hand a person's documents to another position (staff change)](functions/documents.md#hand-a-persons-documents-to-another-position-staff-change)
- [Table part of a document (specification rows: goods, works, services)](functions/documents.md#table-part-of-a-document-specification-rows-goods-works-services)
- [Tags on documents, tasks and files](functions/documents.md#tags-on-documents-tasks-and-files)
- [Folders (a container object)](functions/documents.md#folders-a-container-object)
- [Links between documents and other objects](functions/documents.md#links-between-documents-and-other-objects)
- [Chats and messages inside objects](functions/documents.md#chats-and-messages-inside-objects)
- [Favourites and watching](functions/documents.md#favourites-and-watching)
- [Access to a document: work group, open access, guest link](functions/documents.md#access-to-a-document-work-group-open-access-guest-link)

**Lists, card and correspondence**
- [Find documents with filters and saved selections](functions/documents.md#find-documents-with-filters-and-saved-selections)
- [Export the document list to Excel](functions/documents.md#export-the-document-list-to-excel)
- [Download documents with their signature files (archive)](functions/documents.md#download-documents-with-their-signature-files-archive)
- [Sign several documents from the list](functions/documents.md#sign-several-documents-from-the-list)
- [Open the card of a document or task](functions/documents.md#open-the-card-of-a-document-or-task)
- [Sort out incoming actions ("Розібрати") and read correspondence](functions/documents.md#sort-out-incoming-actions-розібрати-and-read-correspondence)
- [Events history of a document](functions/documents.md#events-history-of-a-document)

**Fields, lists and directories**
- [Own fields (attributes) of documents and other records](functions/documents.md#own-fields-attributes-of-documents-and-other-records)
- [Pick values from a list (custom lists)](functions/documents.md#pick-values-from-a-list-custom-lists)
- [Custom tables and functions for conditions](functions/documents.md#custom-tables-and-functions-for-conditions)
- [Nomenclature (goods, works, services)](functions/documents.md#nomenclature-goods-works-services)
- [Types of documents, valuables, mail, contacts, storage places, custom statuses](functions/documents.md#types-of-documents-valuables-mail-contacts-storage-places-custom-statuses)
- [Tidy tags: rename, merge, archive, export](functions/documents.md#tidy-tags-rename-merge-archive-export)
- [Load directories from Excel or from another system](functions/documents.md#load-directories-from-excel-or-from-another-system)
- [Directory changes reach all users by themselves](functions/documents.md#directory-changes-reach-all-users-by-themselves)

**Files**
- [Attach or create a file in a document](functions/documents.md#attach-or-create-a-file-in-a-document)
- [Versions of a file and accepting changes](functions/documents.md#versions-of-a-file-and-accepting-changes)
- [View, edit and download a file](functions/documents.md#view-edit-and-download-a-file)
- [Place signature, seal and QR stamps on the PDF](functions/documents.md#place-signature-seal-and-qr-stamps-on-the-pdf)
- [Section "Файли": one list of files of all objects](functions/documents.md#section-файли-one-list-of-files-of-all-objects)
- [Trash for files and protection of files](functions/documents.md#trash-for-files-and-protection-of-files)
- [Encrypt the company's documents](functions/documents.md#encrypt-the-companys-documents)

**Search and analytics**
- [Search everything you may see (global search)](functions/documents.md#search-everything-you-may-see-global-search)
- [Search inside file text](functions/documents.md#search-inside-file-text)
- [Dashboards and own charts](functions/documents.md#dashboards-and-own-charts)
- [Reports: reading speed, task execution, created objects, Score](functions/documents.md#reports-reading-speed-task-execution-created-objects-score)

**Valuables**
- [Register a valuable and keep its history](functions/documents.md#register-a-valuable-and-keep-its-history)
- [Hand over, accept, write off a valuable](functions/documents.md#hand-over-accept-write-off-a-valuable)
- [Inventory of valuables](functions/documents.md#inventory-of-valuables)

## Tasks, templates, automation rules and calendars - [functions/control.md](functions/control.md)


**Tasks and deadlines**
- [Give a task to a colleague (executor, owner, deadline)](functions/control.md#give-a-task-to-a-colleague-executor-owner-deadline)
- [Start a task as a draft or through a confirmer](functions/control.md#start-a-task-as-a-draft-or-through-a-confirmer)
- [Give one task to a group - any one of them does it](functions/control.md#give-one-task-to-a-group---any-one-of-them-does-it)
- [A to-do list for myself, starred tasks](functions/control.md#a-to-do-list-for-myself-starred-tasks)
- [Turn a document into assignments (execution, resolution, for information)](functions/control.md#turn-a-document-into-assignments-execution-resolution-for-information)
- [Put a document under control (a task for the document)](functions/control.md#put-a-document-under-control-a-task-for-the-document)
- [Report completion, accept or reject a result, close a task](functions/control.md#report-completion-accept-or-reject-a-result-close-a-task)
- [Move a deadline openly](functions/control.md#move-a-deadline-openly)
- [Change the executor or the task](functions/control.md#change-the-executor-or-the-task)
- [Ask the executor for status](functions/control.md#ask-the-executor-for-status)
- [Record time spent on a task and get an Excel report](functions/control.md#record-time-spent-on-a-task-and-get-an-excel-report)

**Reminders, deadlines and what I do today**
- [Remind me or a colleague about a task at a set time](functions/control.md#remind-me-or-a-colleague-about-a-task-at-a-set-time)
- [Set a deadline once and have it counted for every sent row](functions/control.md#set-a-deadline-once-and-have-it-counted-for-every-sent-row)
- [See what needs me today](functions/control.md#see-what-needs-me-today)
- [See the stage of every task (board, export, tags as projects)](functions/control.md#see-the-stage-of-every-task-board-export-tags-as-projects)

**Templates and distribution**
- [Start every document of one kind with the same data](functions/control.md#start-every-document-of-one-kind-with-the-same-data)
- [Limit who may use a template, archive or copy it](functions/control.md#limit-who-may-use-a-template-archive-or-copy-it)
- [Change the template of a document that already exists](functions/control.md#change-the-template-of-a-document-that-already-exists)
- [Preset the signing and distribution route in a template](functions/control.md#preset-the-signing-and-distribution-route-in-a-template)
- [Keep a reusable list of recipients (recipient group, mailing template)](functions/control.md#keep-a-reusable-list-of-recipients-recipient-group-mailing-template)
- [Table part of a document (specification: goods, works, services)](functions/control.md#table-part-of-a-document-specification-goods-works-services)
- [Write letters from an e-mail template](functions/control.md#write-letters-from-an-e-mail-template)
- [Send one letter to many persons by a schedule (mailing rules)](functions/control.md#send-one-letter-to-many-persons-by-a-schedule-mailing-rules)

**Automation rules**
- [Let data decide signers, access, tasks and status (the rule itself)](functions/control.md#let-data-decide-signers-access-tasks-and-status-the-rule-itself)
- [Conditions: when a step applies](functions/control.md#conditions-when-a-step-applies)
- [Rule action: add a signer or approver (visa, agreement, approval, signing)](functions/control.md#rule-action-add-a-signer-or-approver-visa-agreement-approval-signing)
- [Rule action: send to execution, resolution, for information](functions/control.md#rule-action-send-to-execution-resolution-for-information)
- [Rule action: send through СЕВ ОВВ (government exchange)](functions/control.md#rule-action-send-through-сев-овв-government-exchange)
- [Rule action: register the document](functions/control.md#rule-action-register-the-document)
- [Rule action: create a task](functions/control.md#rule-action-create-a-task)
- [Rule action: change the document (type, template, status, fields, parties, tags, links)](functions/control.md#rule-action-change-the-document-type-template-status-fields-parties-tags-links)
- [Rule action: change the document's executor](functions/control.md#rule-action-change-the-documents-executor)
- [Rule action: open or close access to the document](functions/control.md#rule-action-open-or-close-access-to-the-document)
- [Rule action: start or stop the document's plan; reject or delete the document](functions/control.md#rule-action-start-or-stop-the-documents-plan-reject-or-delete-the-document)
- [Rule action: automatic tags by AI](functions/control.md#rule-action-automatic-tags-by-ai)
- [New person on a position gets the right documents (assignment trigger)](functions/control.md#new-person-on-a-position-gets-the-right-documents-assignment-trigger)
- [Apply a changed rule to existing documents, stop and resume rules](functions/control.md#apply-a-changed-rule-to-existing-documents-stop-and-resume-rules)
- [See why a rule did or did not work](functions/control.md#see-why-a-rule-did-or-did-not-work)

**Calendars and meetings**
- [Schedule a meeting and see when everyone is free](functions/control.md#schedule-a-meeting-and-see-when-everyone-is-free)
- [Answer an invitation, change or move a meeting](functions/control.md#answer-an-invitation-change-or-move-a-meeting)
- [A weekly meeting that repeats](functions/control.md#a-weekly-meeting-that-repeats)
- [Separate calendars (per position, project, payments) and sharing](functions/control.md#separate-calendars-per-position-project-payments-and-sharing)
- [Not enter meetings twice: sync with Microsoft (Teams) calendar](functions/control.md#not-enter-meetings-twice-sync-with-microsoft-teams-calendar)

## Counterparties, exchange, mail and integrations - [functions/external.md](functions/external.md)


**Counterparties**
- [Keep one list of counterparties and find them fast](functions/external.md#keep-one-list-of-counterparties-and-find-them-fast)
- [Add a counterparty without filling forms](functions/external.md#add-a-counterparty-without-filling-forms)
- [Prevent a duplicate counterparty code](functions/external.md#prevent-a-duplicate-counterparty-code)
- [Several contacts per counterparty and their contact details](functions/external.md#several-contacts-per-counterparty-and-their-contact-details)
- [Fix, archive, merge or delete counterparty records](functions/external.md#fix-archive-merge-or-delete-counterparty-records)
- [See the history of changes of a counterparty](functions/external.md#see-the-history-of-changes-of-a-counterparty)
- [Check counterparties and refuse unchecked ones](functions/external.md#check-counterparties-and-refuse-unchecked-ones)
- [Stop a document with incomplete counterparty data](functions/external.md#stop-a-document-with-incomplete-counterparty-data)
- [Fill the parties of a document automatically](functions/external.md#fill-the-parties-of-a-document-automatically)
- [Load counterparties from Excel or keep them in sync with another system](functions/external.md#load-counterparties-from-excel-or-keep-them-in-sync-with-another-system)
- [Find all correspondence with a person or a company](functions/external.md#find-all-correspondence-with-a-person-or-a-company)

**Outside parties and partner companies**
- [Decide who in the company may deal with outside parties](functions/external.md#decide-who-in-the-company-may-deal-with-outside-parties)
- [Show a partner only what we choose about our company](functions/external.md#show-a-partner-only-what-we-choose-about-our-company)
- [Give an outside person access to a document](functions/external.md#give-an-outside-person-access-to-a-document)
- [Collect signatures without a Schrift company](functions/external.md#collect-signatures-without-a-schrift-company)
- [Work with a partner who also uses Schrift (Intercompany)](functions/external.md#work-with-a-partner-who-also-uses-schrift-intercompany)
- [Stop contact with a company or a person](functions/external.md#stop-contact-with-a-company-or-a-person)

**Exchange services**
- [Connect Вчасно and set who receives incoming documents](functions/external.md#connect-вчасно-and-set-who-receives-incoming-documents)
- [Send, sign and recall a document through Вчасно](functions/external.md#send-sign-and-recall-a-document-through-вчасно)
- [Bring documents from Вчасно: history, one document, failed ones](functions/external.md#bring-documents-from-вчасно-history-one-document-failed-ones)
- [Exchange documents with counterparties who use M.E.Doc (ПТАХ)](functions/external.md#exchange-documents-with-counterparties-who-use-medoc-птах)
- [Exchange documents with state bodies through СЕВ ОВВ](functions/external.md#exchange-documents-with-state-bodies-through-сев-овв)

**Mail intake**
- [Receive letters into Schrift](functions/external.md#receive-letters-into-schrift)
- [Connect mailboxes for the whole company and handle leavers](functions/external.md#connect-mailboxes-for-the-whole-company-and-handle-leavers)
- [Write, send and reply to a letter from Schrift](functions/external.md#write-send-and-reply-to-a-letter-from-schrift)
- [Turn a letter into a document and keep the original](functions/external.md#turn-a-letter-into-a-document-and-keep-the-original)
- [Keep spam out and block senders](functions/external.md#keep-spam-out-and-block-senders)
- [Send a mailing to contacts of counterparties on a schedule](functions/external.md#send-a-mailing-to-contacts-of-counterparties-on-a-schedule)

**Integrations, API and import**
- [Switch on the external API and give a program a key](functions/external.md#switch-on-the-external-api-and-give-a-program-a-key)
- [Create documents and tasks from another system](functions/external.md#create-documents-and-tasks-from-another-system)
- [Read statuses, signatures and changes in your own system](functions/external.md#read-statuses-signatures-and-changes-in-your-own-system)
- [Get told the moment something changes (webhooks)](functions/external.md#get-told-the-moment-something-changes-webhooks)
- [Keep directories, structure and employee data in sync](functions/external.md#keep-directories-structure-and-employee-data-in-sync)
- [Put tags, files and links on objects from a program](functions/external.md#put-tags-files-and-links-on-objects-from-a-program)
- [Maintain automation rules, templates and settings from a program](functions/external.md#maintain-automation-rules-templates-and-settings-from-a-program)
- [Stay inside the API limits](functions/external.md#stay-inside-the-api-limits)
- [Connect your own AI assistant](functions/external.md#connect-your-own-ai-assistant)

## Company, people, rights, notifications and billing - [functions/people.md](functions/people.md)


**Company, structure and employees**
- [Start working: create a company, try for free, demo company](functions/people.md#start-working-create-a-company-try-for-free-demo-company)
- [Change the company name, logo, country, language or web address](functions/people.md#change-the-company-name-logo-country-language-or-web-address)
- [Close the company, restore it, or take a copy of its documents](functions/people.md#close-the-company-restore-it-or-take-a-copy-of-its-documents)
- [Company-wide settings and defaults](functions/people.md#company-wide-settings-and-defaults)
- [Build the structure: organizations, departments, positions](functions/people.md#build-the-structure-organizations-departments-positions)
- [Reorganize: move, deactivate or delete departments and positions](functions/people.md#reorganize-move-deactivate-or-delete-departments-and-positions)
- [Add an employee and invite them](functions/people.md#add-an-employee-and-invite-them)
- [Put an employee on a position: staff, acting, referent, for a period](functions/people.md#put-an-employee-on-a-position-staff-acting-referent-for-a-period)
- [End access: finish an assignment, deactivate or block an employee](functions/people.md#end-access-finish-an-assignment-deactivate-or-block-an-employee)
- [Hand over a position's documents and tasks to a successor](functions/people.md#hand-over-a-positions-documents-and-tasks-to-a-successor)
- [Cover an absent person: delegate to an acting person or a referent](functions/people.md#cover-an-absent-person-delegate-to-an-acting-person-or-a-referent)
- [Who may write to whom and assign tasks to whom](functions/people.md#who-may-write-to-whom-and-assign-tasks-to-whom)
- [Registration journals: who registers and who sees every document of a journal](functions/people.md#registration-journals-who-registers-and-who-sees-every-document-of-a-journal)

**Roles, rights and login**
- [Give each person exactly the rights they need: roles and access levels](functions/people.md#give-each-person-exactly-the-rights-they-need-roles-and-access-levels)
- [A department head administers only their department](functions/people.md#a-department-head-administers-only-their-department)
- [Owner role, owner left, superadmin mode](functions/people.md#owner-role-owner-left-superadmin-mode)
- [Change an employee's login e-mail](functions/people.md#change-an-employees-login-e-mail)
- [Register, sign in, recover the password, manage devices](functions/people.md#register-sign-in-recover-the-password-manage-devices)
- [Two-factor authentication: own and required for the company](functions/people.md#two-factor-authentication-own-and-required-for-the-company)
- [Require identification by a qualified electronic signature (КЕП/УЕП)](functions/people.md#require-identification-by-a-qualified-electronic-signature-кепуеп)
- [Log in through the corporate account (SSO)](functions/people.md#log-in-through-the-corporate-account-sso)
- [Keys for integrations and the AI assistant](functions/people.md#keys-for-integrations-and-the-ai-assistant)
- [Delete my own account](functions/people.md#delete-my-own-account)
- [Work in several companies and positions](functions/people.md#work-in-several-companies-and-positions)
- [Own profile, appearance and availability status](functions/people.md#own-profile-appearance-and-availability-status)
- [Continue from a guest link as an employee](functions/people.md#continue-from-a-guest-link-as-an-employee)

**Notifications and messages**
- [Get notified: e-mail for new events and today's tasks](functions/people.md#get-notified-e-mail-for-new-events-and-todays-tasks)
- [Mobile push and the badge](functions/people.md#mobile-push-and-the-badge)
- [Live signals in the app and who is online](functions/people.md#live-signals-in-the-app-and-who-is-online)
- [Choose who is notified when you write or share](functions/people.md#choose-who-is-notified-when-you-write-or-share)
- [Business e-mail on a position: connect a mailbox, send through it](functions/people.md#business-e-mail-on-a-position-connect-a-mailbox-send-through-it)
- [Mass mailing and unsubscribing](functions/people.md#mass-mailing-and-unsubscribing)
- [Call a colleague, a counterparty or a document's guest](functions/people.md#call-a-colleague-a-counterparty-or-a-documents-guest)
- [Hold a meeting by Room ID, also with people outside Schrift](functions/people.md#hold-a-meeting-by-room-id-also-with-people-outside-schrift)
- [Unread, pin and triage in "Комунікації"; chats](functions/people.md#unread-pin-and-triage-in-комунікації-chats)

**Platform: tour, menu, tariff placeholders**
- [First steps: guided tour and tariff placeholders](functions/people.md#first-steps-guided-tour-and-tariff-placeholders)

**Tariffs and payment**
- [Free tariff limits: what it includes and what happens at the limit](functions/people.md#free-tariff-limits-what-it-includes-and-what-happens-at-the-limit)
- [Choose a tariff and pay: card or bank transfer](functions/people.md#choose-a-tariff-and-pay-card-or-bank-transfer)
- [Saved card, automatic renewal and overdue payments](functions/people.md#saved-card-automatic-renewal-and-overdue-payments)
- [Invoices, receipts, payer details and invoice recipients](functions/people.md#invoices-receipts-payer-details-and-invoice-recipients)
- [Promo code](functions/people.md#promo-code)
- [Encryption add-on and Enterprise request](functions/people.md#encryption-add-on-and-enterprise-request)
