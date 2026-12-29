# Common practices in Schrift terms

Pointers for an agent that helps a company with its document work. Each one says how a common document-management practice is done with Schrift concepts, and what to ask before using it. They do not tell the company how to work: they name concepts, settings, limits and the question that separates the options. Open this file for a question about a company process or a request "by best practice"; the steps of "Working with the company" in `SKILL.md` still apply.

Form of each pointer: the practice in general words → **In Schrift:** concepts, settings, limits → **See:** where to look (an API route of this skill, an operation name from the API documentation - its method and route are in [endpoints.md](endpoints.md), "Operation names" - or the web app) → **When not to use and what to ask.** "(no same-named concept)" marks a practice Schrift has no concept of that name for.

Many settings named here (templates, routes) are made in the Schrift web app, not through the External API; for them the agent explains and the user acts. Automation rules can be made both in the web app and through the API ("Операції API", section "Правила автоматизації"). The Schrift help center (https://help-ua.ostrean.com) describes the web app.

## P0. Guard: a general request does not permit changing what works

A request "set it up by best practice" or "put it in order" does not permit renaming, re-coding or rebuilding what already works at the company: codes, names, stage order, dictionary contents. Before any renaming or rebuilding, ask: "is this just a name, or a working code that people and integrations recognise; may it change?". The pointers below are a map of concepts, not a reason to change anything.

## Contract work

**P1. Contract approval sheet** (no same-named concept)
- In Schrift: the document's plan - rows of kinds visa, approval, confirmation and signature, each with a stage number. The stage number sets the order; rows of one stage run at the same time. A rule can lock a row's stage number (protected).
- See: web app - the document plan; API `External/Documents/{DocumentId}/Plans` (add a plan item), `External/Documents/Plans/{PlanItemId}`.
- When not to use and what to ask: an "approval sheet" is often a printed form with signatures. Ask: is it the approval order inside the system, or a paper sheet attached to the contract?

**P2. Supplementary agreement to a contract** (no same-named concept)
- In Schrift: a separate document linked to the contract by a document link; the kind of paper is the document type. A template can allow several types - a main one and a list of allowed ones - chosen when the document is created.
- See: web app - document links, template document types; API `External/Documents/{DocumentId}/Links`, `DocumentTypeId` on create.
- When not to use and what to ask: a copy of the contract template for each agreement multiplies the setup. Ask: does the process differ (route, rules), or only the type of paper?

**P3. Changing a contract after it is signed**
- In Schrift: a new file version after signatures breaks the document's valid signatures; an approval-review row shows the earlier signature and offers to sign again.
- See: web app - document files and signatures; API new version through `MainFileId` (references/endpoints.md, Files).
- When not to use and what to ask: if signatures are already there, ask who signs again and whether that is acceptable with the counterparty - before the file is replaced.

**P4. Contract register with details** (counterparty, amount, term, project)
- In Schrift: details are document attributes bound to the template; values chosen from a list come from a user dictionary; the register is the document list filtered by attributes.
- See: web app - template attributes, user dictionaries; API `External/Dictionaries/Properties`, `External/Dictionaries/CustomDictionaries`, `ModifiedPropertyValues` on create.
- When not to use and what to ask: dependent details (project → phase → object) are not a set of independent fields. Ask which values depend on others and whether a field can hold several values - before attributes are created.

## Incoming documents

**P5. Registering incoming documents in a journal**
- In Schrift: the number comes from a registration journal, chosen by the document's direction and the position's registration right; the document's registration mode (who registers, and whether automatically) is changed by a separate command. An incoming document must have a sender, the sender's number and the sender's date: without them it is not created (exceptions: a document with an external key type, and a super-administrator key).
- See: web app - registration journals; API `External/Dictionaries/Journals`, `JournalId` on create.
- When not to use and what to ask: changing the registration mode cancels the open registration task of a document that is not registered yet (a switch to automatic registration of a signed document can keep that task). Ask how many documents have an open registration task now - before the mode changes.

**P6. File plan / nomenclature of cases** (no same-named concept)
- In Schrift: there is no file plan mechanism. The dictionary called "Nomenclature" in the API is a catalogue of goods, services and works, not a file plan. Nearest by meaning: the number series of a registration journal (an index in the number), folders (where documents are kept), tags and attributes (a case mark for selection).
- See: web app - registration journals, folders; API `Tags[]` on create, `TagId` list filter.
- When not to use and what to ask: do not invent a new mechanism. Ask: is the file plan needed as an index in the number, as a place to keep documents, or as a report by case?

**P7. A manager's resolution on an incoming document**
- In Schrift: a resolution is a plan row with child items; the items are sent one at a time or all at once.
- See: web app - the document plan, resolution; API task filter `IsResolutionTask`.
- When not to use and what to ask: if a "resolution" at the company is just an assignment to one person, it is a task (P12). Ask whether the manager splits the document among several people.

## HR documents

**P8. An order that employees acknowledge** (no same-named concept for "order" or "HR documents")
- In Schrift: the kind of paper is the document type; acknowledgement is a plan row "for acknowledgement" - its recipients get an acknowledgement event when the row starts.
- See: web app - the document plan; API `External/Documents/{DocumentId}/Plans`.
- When not to use and what to ask: acknowledgement is not a signature. Ask whether the employee only marks "acknowledged" or has to sign the document.

**P9. Staff change: an employee leaves or moves**
- In Schrift: a position addressed by a rule stays in the rule when it becomes vacant; a row for a position that became vacant after the rule ran waits for the new holder. The "exclude vacant" option is off by default; with it on, a signature or approval step with no addressee passes without a visa.
- See: web app - automation rules, access of a participant and hand-over of work; API `External/Dictionaries/Positions/{id}` (`IsActive`).
- When not to use and what to ask: do not change rows or rules yourself. Ask whom to hand the position's open rows to, and show the rules where the position is an addressee.

## Procurement

**P10. Purchase request with a budget** (no same-named concept for "request" or "budget" as a document)
- In Schrift: the budget item and the amount are attributes of the request; allowed combinations (project - item - limit) are a user table; user functions and rule conditions pick values and check them against the table; a rule can put a hold on the document's route, and no further row is launched until the hold is lifted.
- See: web app - user tables, user functions, automation rule conditions.
- When not to use and what to ask: Schrift does not keep a budget balance by itself. Ask whether a balance check is needed, or only a route by budget item.

**P11. Approval above an amount threshold**
- In Schrift: a rule step condition compares the amount attribute with a criterion; the step's action adds an approval row of the needed stage. An empty value satisfies a negative comparison.
- See: web app - automation rules, step conditions.
- When not to use and what to ask: ask what happens to a document without an amount - otherwise a condition "not above the threshold" lets it through.

## Assignments and control

**P12. An assignment with control of execution**
- In Schrift: an execution task with an executor, a controller and a due date; an execution has exactly one controller; moving the due date is a request for a new date, and the request does not change the date until it is confirmed.
- See: API create task (`SKILL.md`, Create a task), `External/Documents/Tasks`.
- When not to use and what to ask: an assignment to several people is a task for each, or one task for anyone of a group (alternative execution). The API creates only the first: a group as the executor of `CreateTask` (department, organization, send list, work group) makes a separate task for each staffed active position, and the answer names only the first of them. `CreateTask` and a new plan row cannot set alternative execution: it is set in the task window of the web app, or in a template plan or an automation rule step (web app or API), and a document created from that template gets it. In a group task a member takes it with "Взяти собі" and gives it back with "Повернути в групу". Ask whether a result is needed from each of them, and say before the write how many tasks a group executor creates.

**P13. Escalation of overdue work** (no same-named concept)
- In Schrift: no mechanism of that name; there are the task due date, the request to move it, a reminder on the task (`TurnOnTaskControl`), an automatic message to the executors of an execution task about 15 minutes before it is due, and an overdue mark in the task list.
- See: API task filters `TaskDueDateFrom` / `TaskDueDateTo`, `IsActiveTask`.
- When not to use and what to ask: do not invent or promise a new mechanism. Ask what the company wants when work is overdue (a reminder, a message to the manager, a report), then look for an existing way.

## Contract work: term, renewal, claims

**P14. Tracking a contract's validity term and upcoming expiry.**
- In Schrift: a document type can use a period ("Period" flag of the type), and its documents then carry a start date and an end date. The document list filters by "End date" as a range; a personal saved filter ("My filters") keeps that range as fixed dates: only the main period of the list (the document date) is kept as a relative one, so "expires within a month" is set again each time. Automation rule conditions can read the document end date, but rules run when a document changes, on a manual recalculation or on a new assignment, not when a date arrives.
- See: `CreateDocument` (`StartDate`, `EndDate`); web app: document list → filters → "End date", "My filters".
- When not to use and what to ask: a filter shows expiring contracts only to someone who opens it. Ask: is a list a person checks enough, or does someone need a task with a due date (P15)?

**P15. Contract renewal (prolongation) before the term ends** (no same-named concept)
- In Schrift: Schrift has no renewal mechanism and does not extend a term by itself. The nearest is a task inside the contract document: executor, controller and a due date before the end date, plus a reminder on that task. The renewal itself is then a new end date or a separate linked document, made by the contract's owners.
- See: `CreateTask` (`DocumentId`, `DueDate`, `Targets`), `TurnOnTaskControl`.
- When not to use and what to ask: do not invent an automatic renewal or promise one. Whether the contract renews by its own terms or needs a new signed document depends on the contract and the company's country - ask. Ask before changing the end date of a document that is already signed.

**P16. Claim (pretension) letter to or from a counterparty** (no same-named concept)
- In Schrift: a claim is an ordinary document: outgoing when the company sends it, incoming when it receives one (incoming needs sender, sender number and sender date, exceptions in P5). The kind of paper is a document type, the counterparty is a party, and a document link ties the claim to its contract. The answer deadline is a task due date.
- See: `CreateDocument` (`DocumentDirection`, `SenderAgentId`, `SenderNumber`, `SenderDate`, `PartyAgents`), `AddDocumentLink`, `CreateTask`.
- When not to use and what to ask: answer terms for claims depend on the company's country and its own rules - ask, never set a number yourself. Ask: does the company send this claim or receive it, and which position answers for the deadline?

## Incoming: e-mail and appeals

**P17. Receiving incoming e-mail into the DMS.**
- In Schrift: mail arrives in a position's mailbox: the position's Schrift address or the employee's own IMAP or Gmail mailbox connected to the position. Each letter becomes an incoming e-mail object of that position, numbered by the company's e-mail numbering, not by a registration journal. Spam rules can mark it as spam, and a reply to a letter sent from Schrift is linked "In reply" automatically.
- See: `ListDocuments` (`EntityType` 50); web app: "My employee profile" → "Email integrations"; Mail section.
- When not to use and what to ask: an e-mail object is not a registered incoming document. Ask: is the letter itself the record, or does a registered incoming document come from it (P18)? Also ask which position owns the mailbox.

**P18. Registering an incoming letter that came by e-mail.**
- In Schrift: a new incoming document is created linked to the e-mail: "Create linked object" in the object menu, or the "Link objects" block of the creation form. The new document gets its sender, sender number and date, type and journal like any incoming document, and the e-mail stays linked to it, so both show as one group.
- See: `CreateDocument` with `AddDocumentLink`, `ListDocumentLinks`; web app: object menu → "Create linked object".
- When not to use and what to ask: if the company does not register e-mails at all, an extra document only doubles the record. Ask: which e-mails are registered (all, from certain senders, of certain types), and which position does it?

**P19. Citizen or customer appeals (requests, complaints) with an answer term** (no same-named concept)
- In Schrift: an appeal is an incoming document from a counterparty or a person; its kind is a document type or a template. The answer term is an execution task's due date. The company settings "Графік роботи" (working schedule) and "Рахувати терміни задач лише в робочий час" (count task due dates in working time only) make terms Schrift calculates (default term, "in N days") count working time. The answer is an outgoing document linked to the appeal.
- See: `CreateDocument`, `CreateTask` (`DueDate`), `AddDocumentLink`; web app: company settings → "Графік роботи".
- When not to use and what to ask: the legal answer term depends on the company's country and its own rules - ask, never a number. The working-time setting applies to the whole company's new terms (issued ones do not move) - ask before changing it.

**P20. Finding earlier appeals of the same applicant.**
- In Schrift: the document list filters by "Parties" (counterparty or contact, when parties are used) and by full-text search; in the External API the counterparty as a party of the document is the filter `PartyAgentId`; the filters `AgentId` and `PersonId` select documents the counterparty or contact has access to, not the documents where it is a party, so they miss some appeals and catch others. Related appeals can be joined with a document link so they show as one group.
- See: `ListDocuments` (`PartyAgentId`, `FulltextSearchString`); web app: document list → filters → "Parties".
- When not to use and what to ask: the filter finds an applicant only when every appeal carries the same counterparty or contact record; duplicates split the history. Ask how the company records the applicant: a counterparty as a party, a contact person, or only text in the document; for a private person there is no party filter, so ask before choosing a search. Ask: is the applicant kept as one record, or do duplicates exist? Merging duplicate counterparties changes many documents - ask before it.

## HR documents: absences and personal files

**P21. Vacation and business-trip requests and orders** (no same-named concept)
- In Schrift: the request or order is an internal document of its own type made from a template; a type with a period gives the document the start and end dates of the absence; approval and signing go through the document plan. A template can be limited to certain positions (template accesses).
- See: `ListDocumentTemplates`, `CreateDocument` (`DocumentDirection` 3, `StartDate`, `EndDate`, `PlanItems`).
- When not to use and what to ask: the document records the absence; it does not hand over the employee's work. Ask: is only the document needed, or also someone who acts for the position in Schrift meanwhile (P22)? Day counts and leave rules depend on the company's country - ask.

**P22. Replacement of an absent employee.**
- In Schrift: delegation. The holder of a position's staff assignment appoints an acting person or a referent to it for a period, with chosen roles from their own and an access level no stricter than their own. The delegate holds a position the delegating one may inform: any position while the company setting "Обмін інформацією без обмежень" (unrestricted information exchange) is on, as by default, otherwise one with an "Inform" send rule; while an acting person is assigned, only a referent can be added. An administrator can also create assignments.
- See: web app: "My employee profile" → "Delegate authority"; `ListAssignments` (`AssignmentType` 2 acting, 3 referent).
- When not to use and what to ask: changing or removing a delegate takes away access gained through the assignment. Ask: which roles, from when to when, and may the replacement see confidential or secret documents?

**P23. Employment contracts and other personal HR documents** (no same-named concept)
- In Schrift: who sees a document is set by its participants and its access level (Secret, Confidential, Base); a position sees it only when its own level allows. A registration journal opens access automatically to positions with view right on it. The employee signs on a signing line; a person without a Schrift account uses a guest link and can sign when their contact is the signing task's executor.
- See: `CreateDocument` (`AccessLevel` 10/20/30), `UpdateJournalPositions` (`PATCH External/Dictionaries/Journals`: changes who may register in a journal and who views its documents), `OpenDocumentGuestAccess`.
- When not to use and what to ask: changing the access level of existing documents or a journal's positions changes who sees many documents at once - ask before. Ask: who may read HR documents, and does the employee already have a position in Schrift?

## Procurement: invoices, payment, tender

**P24. Supplier invoices and acts of completed work against a contract.**
- In Schrift: each is an incoming document of its own type from the supplier (counterparty as sender and party). A type can use an amount ("Amount" flag), and the list filters by an amount range. A document link to the contract puts its invoices and acts in one group. Own approval and signing go through the plan; the supplier can sign an act through a guest link.
- See: `CreateDocument` (`Amount`, `SenderAgentId`, `PartyAgents`), `AddDocumentLink`, `ListDocumentLinks`.
- When not to use and what to ask: Schrift does not compare invoice, act and contract sums. Ask: are the documents only stored and approved here, or matched by sum somewhere else?

**P25. Payment status of an invoice** (no same-named concept)
- In Schrift: Schrift has no payment tracking for a company's own documents. The nearest is a custom status (a sub-status tied to a system status) or a date attribute such as a payment date, which the list filters by range. A custom status is cleared when the document's system status changes. An accounting system can keep its record id as the document's external key and read changes. Schrift's subscription invoices are a different thing.
- See: `ListCustomStateTypes`, `SetDocumentExternalKey`, `ListDocumentChanges`; web app: dictionaries → "Custom statuses".
- When not to use and what to ask: do not invent a payment mechanism or promise one. Ask: where is payment recorded first - in the accounting system or by a person in Schrift?

**P26. Tender (competitive bidding)** (no same-named concept)
- In Schrift: Schrift has no tender mechanism. The nearest is a parent document for the tender with each bid as a child document (hierarchical link; positions on the parent can get access to the children through the hierarchy), and bidders as counterparties. The hierarchical link is made in the web app; `AddDocumentLink` accepts only user link types (below 1000) and refuses the hierarchy (for another route, search the OpenAPI file), and a user link puts the documents in one group of linked documents without passing access to the bids. A guest link lets an outside bidder work only with the one document it was issued for.
- See: web app - document links (hierarchy); `AddDocumentLink` (a user link only, no access through it), `ListDocumentLinks`, `OpenDocumentGuestAccess`.
- When not to use and what to ask: do not promise sealed bids, scoring or a winner choice. Ask: is the tender an internal approval of a purchase or an exchange with outside bidders, and do bids stay hidden until a date?

## Assignments: meetings and recurring work

**P27. Meeting minutes with follow-up assignments** (no same-named concept)
- In Schrift: the minutes are an internal document; each follow-up item is an execution task inside that document with executor, controller and due date. A resolution with child items is the alternative when one head distributes the items. A task for a group can be a group task that any one member completes (alternative execution, how to set it - P12). The meeting itself can be a calendar event with participants.
- See: `CreateTask` (`DocumentId` = the minutes, `Targets`, `DueDate`), `ListTasks`; web app: "Calendar" → "New event".
- When not to use and what to ask: Ask: does each item go to one executor with its own deadline, or to a group where a single answer closes it?

**P28. Recurring assignments (weekly reports, monthly checks)** (no same-named concept)
- In Schrift: tasks have no recurrence. Recurrence exists only for calendar events: "Repeat" daily, weekly, monthly or yearly, every N periods, until a date, with reminders. For tasks the nearest is a copy of an existing task made by hand ("Створити копію" in the task menu), or an integration that creates each task on its own schedule.
- See: web app: "Calendar" → "New event" → "Repeat"; `CreateTask`.
- When not to use and what to ask: do not promise repeating tasks. Ask: does each occurrence need a result and control (a task), or only a reminder in the calendar (an event)?

## Powers of attorney, memos, archive

**P29. Powers of attorney** (no same-named concept)
- In Schrift: two different things go by this name. The paper power of attorney is a document of its own type with a period, so its end date is filterable in the list (as in P14). The right to act in Schrift for another position is an assignment: an acting person or a referent (P22), or an assignment an administrator creates, with roles and an end date.
- See: `CreateDocument` (`EndDate`); `ListAssignments`, `CreateAssignment`.
- When not to use and what to ask: Schrift does not check a signer's authority against a stored power of attorney. Ask: is a stored legal document needed, a right to act in Schrift, or both?

**P30. Internal memos (service notes)** (no same-named concept)
- In Schrift: a memo is a document with the internal direction, usually from a template of that direction. Addressees can be positions, all positions of a department or of an organization, a send list or a work group; approval goes through the plan. A quick question without a number is closer to a chat or a message on a document.
- See: `CreateDocument` (`DocumentDirection` 3, `Targets` with `TargetType` 20, 21, 22, 31, 32), `CreateChat`, `SendDocumentMessage`.
- When not to use and what to ask: Ask: is the memo a record that needs a number and approval, or just a message to colleagues?

**P31. Archive of completed documents.**
- In Schrift: the document state "Archive" exists, and the External API puts a registered document there (`POST External/Documents/{DocumentId}/Archive`; `.../NotArchive` returns it); the help center describes no archive module. Finished documents stay in the list and are found by status, period and journal filters; any user can save the documents of the current filter or of a selection with "Завантажити архів документів" (download document archive): only documents the user has access to, their current main files and signature files, without attachments and earlier versions. A company administrator can also download a document archive for a period from the company account. So it is not a full copy. The trash is not an archive: a deleted document stays in "Видалено" for 30 days by default (there are exceptions), then Schrift removes it for good by itself (a person can do it earlier); file contents can leave the trash sooner, by default after 14 days.
- See: web app: document list → "Завантажити архів документів"; company account → document archive (administrator); `ListDocuments`.
- When not to use and what to ask: Ask: is "archive" a way to find old documents, a copy kept outside Schrift, or a hand-over to an outside archive under the company's country rules?

**P32. Retention periods and destruction of documents** (no same-named concept)
- In Schrift: Schrift has no retention-period mechanism and no scheduled destruction. The nearest is a date attribute ("keep until") or the period end date, filterable in the list. Deleting moves a document to the trash; "Видалити назавжди" (delete permanently) removes it from the trash at once, and the trash is also cleaned automatically, by default 30 days after deletion (there are exceptions).
- See: `DeleteDocument` (`DELETE External/Documents/{DocumentId}`: to the trash, `RestoreDocument` brings it back), `DeleteDocumentFinal` (`DELETE External/Documents/{DocumentId}/Final`: from the trash for good, cannot be undone), `ListDocuments`; web app: document list filters.
- When not to use and what to ask: retention terms depend on the company's country and its own rules - ask, never set a number. Deletion cannot be undone once the trash is cleaned: before any mass deletion show the list and ask.
