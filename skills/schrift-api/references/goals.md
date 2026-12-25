# Goals behind short questions -> Schrift capabilities

A short question names one mechanism; the person wants the goal behind it, and one question often hides several goals. Until the person has said the goal, offer the goals from "One question - several goals" below as options and ask which one they want (the skill's "First reply: the goal, then the number of solutions"). Once the goal is known, find it below, open its section file and read only that block: it names the capabilities that serve the goal, how each is switched on (web app, mobile, API, key), who can and the help center article. Then offer the capabilities that fit, not only the one asked about.

Built from all 83 articles of the Schrift help center (16.12.2026); the eleven goals of the previous version were checked by the product owner. When the help center, the API documentation or an API answer says otherwise, follow them and tell the person - with one narrow exception: a line marked as a dated correction ("product owner, 17.12.2026", "Correction (22.12.2026)") wins over the help statement it corrects, and the block names that statement as outdated; it covers only that statement, never other cases. If the API documentation or an actual API answer contradicts such a correction, check the current behaviour before you answer; if the conflict stays, say what is uncertain instead of a firm yes or no. A line marked "Checked against the product" with a date is how Schrift works: rely on it even though the help does not say it. A line marked "not described in the help" is not a promise: check before you say yes or no. Where a goal is a business process (contracts, incoming mail, HR, procurement, assignments, powers of attorney, archive), its block links to the practice in [best-practices.md](best-practices.md).

## One question - several goals

Find the person's question or a close one, offer its goals as lettered options; the goal they pick decides which block to read.

- "How do I sign a document?"
  - a) sign it myself now - [Signing itself](goals/signing.md#signing-itself)
  - b) collect colleagues' signatures in order - [Route](goals/signing.md#building-the-route)
  - c) an outside person signs - [Outside parties](goals/external.md#documents-for-people-without-schrift)
- "Which signature do I need?"
  - a) legal force for this document - [Signing itself](goals/signing.md#signing-itself)
  - b) one signing policy for the company - [Rules](goals/signing.md#route-by-rules-and-company-policy)
- "How do I send a document to a counterparty?"
  - a) they sign without an account - [Outside parties](goals/external.md#documents-for-people-without-schrift)
  - b) both companies work in Schrift - [Partners](goals/external.md#partner-companies-in-schrift-and-closing-contact)
  - c) through Вчасно or M.E.Doc - [Вчасно](goals/external.md#вчасно), [M.E.Doc](goals/external.md#medoc-through-птах)
- "How do I fix a mistake in a document?"
  - a) stop signing of a wrong version - [Recall](goals/signing.md#changes-refusals-and-recall)
  - b) correct details or registration - [Changing](goals/documents.md#changing-rejecting-deleting)
  - c) change what the counterparty signed - [Partners](goals/external.md#partner-companies-in-schrift-and-closing-contact)
- "How do I give access?"
  - a) someone sees one document - [Who sees](goals/people.md#who-sees-a-document)
  - b) a person gets rights in the company - [Roles](goals/people.md#roles-and-administrative-rights)
  - c) a journal's documents open by themselves - [Access](goals/documents.md#access-distribution-and-keeping)
- "How do I change the language?"
  - a) my own screen - [Workspace](goals/people.md#my-own-workspace)
  - b) foreign partners read our names in Latin - [How we look](goals/external.md#who-talks-to-counterparties-and-how-we-look-to-them)
  - c) letters in the partner's language - [Creating](goals/documents.md#creating-documents)
- "How do I make a report?"
  - a) see where work gets stuck - [Analytics](goals/control.md#analytics-and-score)
  - b) contracts with sums and dates - [Fields](goals/documents.md#fields-lists-and-statuses)
  - c) accounting reports kept in Schrift - [Accounting](goals/intake.md#documents-between-the-accounting-system-or-erp-and-schrift)
- "How do I find a document?"
  - a) open a known one fast - [Finding](goals/documents.md#finding-and-grouping)
  - b) it vanished - restore it - [Changing](goals/documents.md#changing-rejecting-deleting)
  - c) what I discussed with a person - [Incoming](goals/notifications.md#incoming-in-one-place-the-комунікації-section)
- "Can it remind people by itself if they do not sign for a long time?"
  - a) every signer gets a reminder by itself when the deadline comes - [Staying on top](goals/control.md#staying-on-top-today-reminders-boards)
  - b) one person about one document on a day I choose - a reminder on the task; the person to remind can be someone else - [Staying on top](goals/control.md#staying-on-top-today-reminders-boards)
  - c) the document does not hang - it is withdrawn from signing when the deadline passes - [Signer is late (auto-recall)](goals/signing.md#the-signer-is-late)
- "How do I set up reminders?"
  - a) others sign and finish on time - [Staying on top](goals/control.md#staying-on-top-today-reminders-boards)
  - b) I miss nothing when I rarely log in - [Notified](goals/notifications.md#who-gets-notified-and-how)
- "Where are the tasks others gave me?"
  - a) what to do today - [Staying on top](goals/control.md#staying-on-top-today-reminders-boards)
  - b) more time or hand it over - [Tasks](goals/control.md#giving-and-closing-tasks)
  - c) all incoming in one list - [Incoming](goals/notifications.md#incoming-in-one-place-the-комунікації-section)
- "How do we handle incoming documents?"
  - a) letters reach Schrift by themselves - [Mail](goals/intake.md#mail-into-schrift)
  - b) an official number in a journal - [Registration](goals/documents.md#registration-and-numbering)
  - c) the director assigns who does what - [Tasks](goals/control.md#giving-and-closing-tasks)
- "How do I make a template?"
  - a) everyone creates documents alike - [Creating](goals/documents.md#creating-documents)
  - b) the same route for a contract type - [Rules](goals/signing.md#route-by-rules-and-company-policy)
  - c) many clients sign through one link - [Outside parties](goals/external.md#documents-for-people-without-schrift)
- "How do I add an employee?"
  - a) works from day one - [Employees](goals/people.md#company-structure-and-employees)
  - b) exactly the needed rights - [Roles](goals/people.md#roles-and-administrative-rights)
  - c) gets the position's documents - [Handover](goals/people.md#absence-handover-and-staff-changes)
- "An employee is leaving"
  - a) access ends on time - [Employees](goals/people.md#company-structure-and-employees)
  - b) a successor gets the work - [Handover](goals/people.md#absence-handover-and-staff-changes)
  - c) their mailbox stops - [Mail](goals/intake.md#mail-into-schrift)
- "How do I add a counterparty?"
  - a) start with one partner quickly - [Directory](goals/external.md#the-counterparty-directory-and-checks)
  - b) load the whole list - [Lists](goals/intake.md#bringing-existing-lists-and-files-in)
  - c) the partner also uses Schrift - [Partners](goals/external.md#partner-companies-in-schrift-and-closing-contact)
- "How do I write to a counterparty?"
  - a) inside the document - [Messages](goals/notifications.md#messages-on-documents-tasks-and-folders)
  - b) a chat without a document - [Chats](goals/notifications.md#chats-and-company-news)
  - c) who of us may write outside - [How we look](goals/external.md#who-talks-to-counterparties-and-how-we-look-to-them)
- "How do I download a signed document?"
  - a) for an auditor or court - [Access](goals/documents.md#access-distribution-and-keeping)
  - b) a file the counterparty can open - [Proving](goals/signing.md#proving-and-showing-a-signature)
- "How do I import data?"
  - a) lists in bulk once - [Lists](goals/intake.md#bringing-existing-lists-and-files-in)
  - b) lists stay in sync - [Directories](goals/intake.md#directories-staff-data-and-settings-from-another-system)
  - c) documents from accounting - [Accounting](goals/intake.md#documents-between-the-accounting-system-or-erp-and-schrift)
- "How do we connect our system?"
  - a) send its documents for signing - [Accounting](goals/intake.md#documents-between-the-accounting-system-or-erp-and-schrift)
  - b) a key that outlives staff changes - [Key](goals/intake.md#connecting-another-system-key-and-access)
  - c) our own AI assistant - [AI](goals/intake.md#your-own-ai-assistant)
- "Is there a mobile app?"
  - a) read and reply on the go - [Mobile](goals/notifications.md#e-mail-mobile-and-support)
  - b) sign from the phone - [Mobile signing](goals/signing.md#sign-from-the-phone-in-the-mobile-app)
- "How do I set up a meeting?"
  - a) a slot when all are free - [Calendar](goals/control.md#calendar-and-meetings)
  - b) talk by voice or video now - [Calls](goals/notifications.md#calls-and-meetings)
  - c) with someone without an account - [Outside parties](goals/external.md#documents-for-people-without-schrift)
- "Is our data safe?"
  - a) nobody else gets in - [Login](goals/people.md#login-protection-and-data-security)
  - b) even the vendor cannot read it - [Encryption](goals/intake.md#encryption-agent-and-own-servers)
  - c) confidential documents stay private - [Who sees](goals/people.md#who-sees-a-document)

## Signing and approval - [goals/signing.md](goals/signing.md)

**Building the route** ([open](goals/signing.md#building-the-route))
- "How do I send a document for approval and signing?" - the right people see the document in the right order.
- "Who signs first and who after - and who at the same time?" - a sequential and parallel route without manual juggling.
- "Which kind of mark do I need: signature, approval, visa?" - each person gives the kind of consent their role needs.
- "I only want to inform someone, or give them a task, inside the same route" - one route for signatures, notices and work.
- "Any one of them can sign - whoever is free" - the document does not wait for one busy person.
- "Ask one more person to sign an existing document" - add a signer without rebuilding the route.
- "The document should go to the next person by itself" - no manual forwarding, nothing stuck between stages.
- "The signer is late" - signatures come on time.
- "Create the document and sign it right away" - an internal order only I sign, done in one step.
- "Call the route from our own system" - an external system plans, launches and completes approvals.

**Route by rules and company policy** ([open](goals/signing.md#route-by-rules-and-company-policy))
- "Nothing leaves or is signed without a certain person's approval" - a mandatory approver on the document route.
- "Every contract of this type should get the same route" - nobody builds the route by hand.
- "Signers should be picked by department, region, project or amount" - the right lawyer or budget owner is added without naming people.
- "Our signer and the counterparty's signer should be added automatically" - the document goes straight to the right person on each side.
- "Will rules overwrite what I changed by hand?" - manual corrections and given signatures survive rule updates.
- "A new person took the position - must they sign again?" - documents signed by the previous holder get the new holder's signature.
- "Only qualified signatures, and the same-looking facsimile for everybody" - a company-wide signature policy.

**Signing itself** ([open](goals/signing.md#signing-itself))
- "Sign from the phone in the mobile app" - sign a document when no computer is at hand.
- "What kinds of signature are there and which has legal force?" - choose a signature that fits the document.
- "Sign with a key file, a token or a cloud key" - sign with whatever key the person has, without installing programs.
- "Signature and company seal in one click" - fewer clicks for the director.
- "Sign many documents at once" - a stack of documents signed in one go.
- "We have several legal entities - which one signs?" - the signature is made for the right company.

**Counterparties and many signers** ([open](goals/signing.md#counterparties-and-many-signers))
- "Get a document signed by an outside party" - the counterparty is not in Schrift.
- "The counterparty must sign with a qualified signature" - a legally strong signature from the other side.
- "The counterparty signed in another system" - keep the signature made elsewhere with the document.
- "Sign with a European partner" - a signature valid across the border.
- "Each employee or client signs their own copy" - one standard document (NDA, safety instruction, service contract) signed by many people separately.
- "Send for signing through Вчасно" - the counterparty signs in Вчасно, the document stays in Schrift.

**Changes, refusals and recall** ([open](goals/signing.md#changes-refusals-and-recall))
- "I want to refuse and say what to fix" - the team sees the reason and the document goes back.
- "I found a mistake - pull it back from signing" - stop signing before anyone signs a wrong version.
- "What happens to the signatures if the file changes?" - know before an edit breaks signatures.
- "Agree the text first so that small edits do not break approvals" - final signing without disputes.
- "Change a document after both sides signed" - fix a signed contract properly.

**Proving and showing a signature** ([open](goals/signing.md#proving-and-showing-a-signature))
- "Prove the signature is valid" - evidence for a court, auditor or bank.
- "Which signature file will the counterparty be able to open?" - a format any viewer opens.
- "Where does the signature stamp appear on the PDF?" - a tidy printed or downloaded document.

## Documents and templates - [goals/documents.md](goals/documents.md)

**Creating documents** ([open](goals/documents.md#creating-documents))
- "How do we make everyone create documents the same way?" - standard documents without improvisation or forgotten signers.
- "Documents fill in by themselves" - less retyping.
- "Make a new document like an old one" - no retyping of participants, files and details.
- "Write letters from a template" - same greeting, signature and language every time.
- "Where did the document I just created go?" - land on the new object at once.

**Files of a document** ([open](goals/documents.md#files-of-a-document))
- "Attach or create a file right in the document" - everything for the case sits in one place.
- "Which files are signed and which are just for reference?" - signers see what they sign; supporting material stays apart.
- "Edit a contract file together, without breaking the wording" - agreed text, controlled changes.
- "Look at files without downloading them" - quick reading.
- "Send a colleague a link to a file" - share without widening access by mistake.
- "Is it safe? Will my text be lost?" - no viruses, no lost work.

**Registration and numbering** ([open](goals/documents.md#registration-and-numbering))
- "Give the document an official number and date" - a signed draft becomes an official document that can go out.
- "Who registers: me, a clerk, or nobody?" - registration fits the company's way of working.
- "Number documents in our format" - numbers like the company is used to.
- "Number and date must match the accounting records" - the same requisites in Schrift, in accounting and on paper.
- "Undo a wrong registration" - register again with the right number or date.
- "Set up registration journals" - separate incoming, outgoing, internal documents and valuables.

**Changing, rejecting, deleting** ([open](goals/documents.md#changing-rejecting-deleting))
- "Where is my document now?" - see the stage at a glance.
- "Correct a document - before or after registration" - fix a mistake without starting over.
- "Stop a duplicate or outdated document" - close it and free colleagues from its tasks.
- "A document vanished: find it, restore it, see who did what" - recover and trace.
- "A document exchanged through Вчасно" - both sides see the same, valid document.

**Fields, lists and statuses** ([open](goals/documents.md#fields-lists-and-statuses))
- "Track contract amounts and validity dates" - a contract register with sums and terms.
- "Add our own fields to documents" - describe documents the company's way and use it in automation.
- "Pick values from a list instead of typing" - uniform input.
- "Only certain people may change a field" - protect key details such as a discount or a signed amount.
- "Required fields must be filled" - complete data without blocking creation.
- "Show the real stage of a document" - "На оплаті", "Оплачений", "На доопрацюванні" visible in the list.
- "Link an invoice to its contract" - pick the related document from a list.

**Finding and grouping** ([open](goals/documents.md#finding-and-grouping))
- "Find a document quickly" - no digging through folders.
- "My usual selection in one click" - "my contracts on signing" without rebuilding the filter.
- "Group documents by project without folders" - one document in several groups.
- "Everything about one case in one place" - contract, replies, tasks and chats together.

**Access, distribution and keeping** ([open](goals/documents.md#access-distribution-and-keeping))
- "Show a document to a colleague or a counterparty" - the right people see it at any stage.
- "A department head or secretary sees all documents of a journal" - automatic access without asking the author.
- "The registered document reaches the right people by itself" - no manual sending after registration.
- "Download a document with all signatures" - hand it to an auditor, a court or a partner.
- "Keep our own copy and keep documents for years" - safety, audit, no archive hand-over.
- "Where are the seals and original contracts?" - know who holds valuables and where.

## Counterparties, outside parties and exchange - [goals/external.md](goals/external.md)

**Who talks to counterparties and how we look to them** ([open](goals/external.md#who-talks-to-counterparties-and-how-we-look-to-them))
- "Who in our company may write to counterparties?" - only chosen employees deal with the outside world.
- "Can the counterparty see our internal structure?" - show the outside world only what we choose.
- "Foreign partners should see names in Latin" - a partner from another country reads familiar names and letters.

**The counterparty directory and checks** ([open](goals/external.md#the-counterparty-directory-and-checks))
- "Where is the list of all our counterparties?" - one list of companies and their people.
- "How do I add a new counterparty quickly?" - start with a new partner without filling forms first.
- "The counterparty has a director, an accountant and a lawyer" - talk to each person separately.
- "Fix or clean up counterparty data" - correct data without duplicates.
- "A contract with our own employee as an individual" - a civil-law contract with a person who is also on staff.
- "Don't sign anything with an unchecked company" - deals only with verified counterparties.
- "Stop a document with incomplete counterparty data" - nothing goes on without a tax code or a person to send to.
- "The document's parties should fill in automatically" - parties without retyping.

**Documents for people without Schrift** ([open](goals/external.md#documents-for-people-without-schrift))
- "Get a document signed by an outside party" - the counterparty is not in Schrift.
- "What does the outside person see?" - the guest sees only what is meant for them.
- "Contracts with many clients through one link" - publish a document, everyone signs or reads it.
- "I have no company in Schrift, but need signatures" - sign and collect signatures without an account.
- "The counterparty won't open our links" - the signature is collected anyway.
- "Talk to an outside person by voice or video" - a meeting or call with someone without an account.

**Partner companies in Schrift and closing contact** ([open](goals/external.md#partner-companies-in-schrift-and-closing-contact))
- "Our partner also uses Schrift" - both sides work in their own accounts on one document.
- "Who of us does the partner see?" - control which colleagues and data are exposed.
- "Signing order with another company" - one route across two companies.
- "Change a contract after the counterparty signed" - fix the document openly.
- "Find all my correspondence with a person" - nothing from a counterparty is lost.
- "Close a document from the counterparty" - take back access at any moment.
- "Stop all contact with this company or person" - end communication with an unwanted party.
- "Counterparty letters go to spam" - partner mail is never lost.

**Вчасно** ([open](goals/external.md#вчасно))
- "Exchange documents through Вчасно" - work with Вчасно counterparties from Schrift.
- "Incoming from Вчасно should reach the right person" - incoming documents have a signer and an owner.

**M.E.Doc through ПТАХ** ([open](goals/external.md#medoc-through-птах))
- "Our counterparties work in M.E.Doc" - exchange acts, invoices, waybills, contracts without them using Schrift; tax invoices (ПН, РК) stay in the tax program and do not come into Schrift by themselves.
- "Send a document to M.E.Doc and see where it is" - track an outgoing document.
- "Accept a document that came from M.E.Doc" - incoming documents reach the right signer.
- "Is the ПТАХ exchange working?" - keep the integration healthy.

**Government bodies and other systems** ([open](goals/external.md#government-bodies-and-other-systems))
- "Send documents to state bodies" - official exchange with guaranteed delivery.
- "Work with an accounting or another system" - exchange documents and data with other systems.

## People, roles, access and absence - [goals/people.md](goals/people.md)

**Getting started: account, company, tariff** ([open](goals/people.md#getting-started-account-company-tariff))
- "Can we start for free?" - try Schrift without commitment.
- "We need more users / what does a paid tariff give?" - grow beyond Free.
- "Change the company name, logo or web address" - the company looks and is addressed as itself.
- "Close the company or my own account" - leave cleanly, with a way back after a mistake.

**Company structure and employees** ([open](goals/people.md#company-structure-and-employees))
- "Set up departments and positions" - the structure that routes, rights and access hang on.
- "Several legal entities (ТОВ/ФОП) in one account" - one workspace for a group of companies.
- "Reorganize: move, hide or remove departments and positions" - change the structure without losing data or redoing rights.
- "Hire: add an employee and give access" - a new person works from day one.
- "An employee lost the account or wants another login e-mail" - the same person keeps working on the same position.
- "An employee leaves or works for a fixed term" - access ends at the right moment, the work stays.

**Roles and administrative rights** ([open](goals/people.md#roles-and-administrative-rights))
- "Give each person exactly the rights they need" - minimum needed access, fine-tuned.
- "A department head manages only their department" - delegate administration without full admin rights.
- "Who controls the company if the owner left or is absent?" - the company never stays without an owner.
- "Who may write to or assign tasks to whom" - communication follows the hierarchy.
- "Fix a problem or check who did what (superadmin)" - an emergency tool and audit.

**Who sees a document** ([open](goals/people.md#who-sees-a-document))
- "Give a colleague or an outside contact access to a document" - the right people see the work.
- "See who has access and switch between view and edit" - control over a sensitive document.
- "Take back access given by mistake" - undo a wrong recipient without an admin.
- "I no longer want to see this document" - a clean personal list.
- "Keep confidential documents among trusted people" - confidentiality inside the company.
- "A clerk or auditor sees every document of a journal" - automatic visibility by register.
- "Access opens by itself to the right people" - project team, counterparty manager, mail recipients see things without manual sharing.

**Absence, handover and staff changes** ([open](goals/people.md#absence-handover-and-staff-changes))
- "A person is away for a long time" - work and notifications continue without them.
- "An employee leaves: hand their work to a successor" - nothing is lost when a position changes hands.
- "A new person on a position gets the needed documents automatically" - onboarding without manual sending.

**Login protection and data security** ([open](goals/people.md#login-protection-and-data-security))
- "Protect my account" - nobody else gets in.
- "Require 2FA or a КЕП from all employees" - only the real employee enters the company.
- "Log in with our corporate account (SSO)" - access managed centrally.
- "Is our data safe? (for an auditor or partner)" - evidence of security.
- "Nobody, not even the vendor, can read our documents" - commercial secrets stay inside the company.
- "Let an AI assistant work without risk" - the AI helps but cannot damage anything.
- "Can a call be overheard? Who gets into my meeting?" - private conversations.

**My own workspace** ([open](goals/people.md#my-own-workspace))
- "I have several positions or companies" - work in each role and see where something waits.
- "Make the interface fit me" - less clutter, readable screen.
- "Let colleagues see whether I am available" - fewer pings at the wrong moment.

## Tasks, control and analytics - [goals/control.md](goals/control.md)

**Giving and closing tasks** ([open](goals/control.md#giving-and-closing-tasks))
- "Give a task to a colleague" - a job with a clear executor, owner and deadline.
- "A to-do list for myself" - my own work in the same place.
- "Whoever takes it first does it" - one job for a department, done by one person.
- "Turn a document into assignments" - what a document requires gets an executor and a deadline.
- "The director puts resolutions on incoming mail" - a manager decides who does what with an incoming document.
- "Who accepts the result, and when is a task closed" - trust style or a mandatory check.
- "The executor needs more time" - deadlines move openly.
- "Hand a task to someone else (vacation, overload)" - the work goes on with a realistic deadline.

**Staying on top: today, reminders, boards** ([open](goals/control.md#staying-on-top-today-reminders-boards))
- "Reminders about unsigned documents / late tasks" - people sign and complete tasks on time.
- "What do I have to do today" - nothing that needs me is forgotten.
- "Remind me to do something at the right moment" - a check, a call or a letter happens on the planned day.
- "Prepare for a talk with a colleague" - see everything open with this person.
- "See at a glance at which stage every task is" - spot stuck work and overloaded people.
- "A big project split into many tasks" - see what is in progress, done or overdue in one project.
- "Seeing what is going on without digging through folders" - manager control and overview.

**Calendar and meetings** ([open](goals/control.md#calendar-and-meetings))
- "Schedule a meeting and see when everyone is free" - one slot that suits colleagues and outside people.
- "A weekly meeting that repeats" - a regular slot that does not drift.
- "Separate calendars: per position, project, payments" - see the right plan and share only part of it.
- "Not enter meetings twice - Microsoft Teams" - one schedule in both systems.

**Analytics and Score** ([open](goals/control.md#analytics-and-score))
- "Where documents and tasks get stuck" - see delays, the slowest steps, what is overdue now.
- "My own report or chart for the management" - the numbers our company looks at.
- "How on time does each person work" - a fair measure for motivation and coaching.
- "Deadlines count in working days only" - a 2-day deadline set on Friday evening does not fall on Sunday.
- "Our own AI watches deadlines and reports" - routine checks without a person spending time.

**Automation rules** ([open](goals/control.md#automation-rules))
- "Signers, routes and access appear by themselves" - the document's data decides its route.
- "One table instead of dozens of rules" - route by project, region or counterparty and change it in one row.
- "Incoming from Вчасно gets the right owner" - our signer owns the document, not a general mailbox.
- "Nobody switches off the rules in a document" - required steps stay in place.
- "Change rules safely and see why one failed" - test without harm, find the cause yourself.
- "Apply a changed rule to existing documents" - old documents follow the new logic.

**Audit trail, valuables and service** ([open](goals/control.md#audit-trail-valuables-and-service))
- "Who did what and when" - a trace that cannot be argued with.
- "Shared information is not deleted later" - what colleagues saw stays as it was.
- "Keep track of company valuables" - laptops and keys are where they should be.
- "Is our encryption agent working" - know its state and what happens if it stops.
- "Manage tasks and rules from our own system" - an integration drives tasks.
- "Hide the overdue-payment banner" - the team is not alarmed while payment is on its way.
- "Get new people going quickly" - a short start.

## Notifications, messages and communication - [goals/notifications.md](goals/notifications.md)

**Incoming in one place: the "Комунікації" section** ([open](goals/notifications.md#incoming-in-one-place-the-комунікації-section))
- "Where do I see everything that came to me?" - one place for all incoming correspondence and notifications, nothing lost.
- "Can it work like my messenger / like my e-mail?" - process incoming in a familiar way.
- "How do I get through a pile of unread quickly?" - clear the inbox fast without losing what matters.
- "Keep the most important things on top" - key documents and chats always at hand.
- "Find what I discussed with a certain person / an old message" - find correspondence by person, type, period or words.

**Who gets notified, and how** ([open](goals/notifications.md#who-gets-notified-and-how))
- "Too many or too few notifications" - the right signal reaches the right person.
- "I rarely log in - how do I not miss things?" - stay informed outside the system.
- "Notice new events while I work elsewhere" - do not miss something urgent.
- "Make sure a colleague notices, or share quietly" - attention only where it is needed.
- "Everyone on a document sees a message, including people added later" - shared context without disturbing newcomers.
- "Will an outside person or an admin be told?" - people outside the daily flow still learn about events.

**Messages on documents, tasks and folders** ([open](goals/notifications.md#messages-on-documents-tasks-and-folders))
- "Discuss a document right in it, not in a messenger" - the discussion stays with the document.
- "Write to only some people, or leave a note for myself" - control who sees each message.
- "Reply, quote, react, forward" - fast replies with the right people addressed.
- "Send files, screenshots, a long formatted text" - everything needed in one message.
- "Did they read it?" - proof that the message reached the person.
- "Fix or take back a message I sent" - correct a mistake.
- "Reuse a standard list of recipients" - no retyping of the same people.

**Chats and company news** ([open](goals/notifications.md#chats-and-company-news))
- "Start a chat with colleagues or a counterparty" - talk about a topic without a document.
- "Keep private notes and files" - a personal notepad inside Schrift.
- "Delete or restore a chat" - tidy up without losing shared work.
- "Company news and announcements" - staff read official news in one place.

**Calls and meetings** ([open](goals/notifications.md#calls-and-meetings))
- "Call a colleague or a counterparty" - talk by voice or video without another app.
- "Discuss this document by voice" - quick talk with the people working on it.
- "Hold a meeting, also with people who have no Schrift account" - a big call people join themselves.

**E-mail, mobile and support** ([open](goals/notifications.md#e-mail-mobile-and-support))
- "Handle e-mail together with colleagues" - letters are shared and discussed like documents.
- "Stop spam for the whole company" - clean mail without losing partners' letters.
- "Work from my phone" - see incoming, reply, call, sign on the go.
- "Ask support or report a bug" - help without leaving Schrift.
- "Can our own system post messages into Schrift?" - an external system writes and reads correspondence.

## Loading data and integrations - [goals/intake.md](goals/intake.md)

**Bringing existing lists and files in** ([open](goals/intake.md#bringing-existing-lists-and-files-in))
- "Load existing lists instead of typing" - employees, structure, counterparties in bulk.
- "Can we bring in the documents we already have in Вчасно?" - the whole document history in one place, or only new documents from now on.
- "Can I take files from Google Drive or save them there?" - files that live in the cloud reach documents, and finished documents get a copy in the cloud.
- "Collect applications from clients with the files they must attach" - a client fills a form-like document and adds the required files (a credit application, a request to connect a service).

**Mail into Schrift** ([open](goals/intake.md#mail-into-schrift))
- "Can letters come straight into Schrift?" - company mail is handled where the documents are.
- "Make a document or a task from a letter" - an incoming letter becomes a tracked document instead of staying in the inbox.
- "Why has a letter not arrived yet?" - new mail is picked up in time.
- "Connect mailboxes for all employees at once" - the administrator sets up mail for the whole company without visiting each profile.
- "My assistant and my acting person need my mailbox" - mail of a position is handled while its holder is away.
- "An employee left: stop their mailbox" - no more import or sending from a mailbox that is no longer used.

**Connecting another system: key and access** ([open](goals/intake.md#connecting-another-system-key-and-access))
- "How do we connect our CRM, accounting system or ERP?" - another program works with Schrift documents without people copying data.
- "A key that does not depend on a real person" - the integration keeps working when people leave or move.
- "The integration must see all company documents" - export to accounting or CRM regardless of who works on a document.
- "Switch off a key we no longer trust" - a contractor changed or a key may have leaked.
- "Will our integration get blocked?" - a steady integration within the company's limits.

**Documents between the accounting system or ERP and Schrift** ([open](goals/intake.md#documents-between-the-accounting-system-or-erp-and-schrift))
- "Work with an accounting or another system" - send documents from the accounting system or ERP the person works in for approval and signing, also with counterparties.
- "The integration made a document - hand it to a real employee" - a person owns and signs what the program created.
- "Match Schrift documents with our own records" - find the Schrift document for a record in your system and back.
- "Show the Schrift status and signatures in our system" - people see signing progress without opening Schrift.
- "Tell our system the moment something changes" - no constant polling.
- "Keep accounting reports in Schrift" - stock balances, production, period totals stored and searchable.

**Directories, staff data and settings from another system** ([open](goals/intake.md#directories-staff-data-and-settings-from-another-system))
- "Keep counterparties, employees and structure in sync with our system" - one source of truth for lists, no double typing.
- "Show employees their vacation balance from our HR system" - an employee sees their own data from the accounting system or ERP in Schrift.
- "Put tags on documents from our system" - documents are grouped by the codes of your system.
- "Change automation rules from an integration" - rules are maintained by a program or an AI assistant.

**Your own AI assistant** ([open](goals/intake.md#your-own-ai-assistant))
- "Can I connect ChatGPT or Claude to Schrift?" - your own AI assistant works in Schrift for you.
- "Teach the AI how Schrift works" - the AI answers and acts correctly from the first message.
- "Let the AI check and prepare work for me" - routine control and triage done by the AI, decided by you.
- "A bot answers an employee only with what that employee sees" - no one learns from the bot what they could not open themselves.

**Encryption agent and own servers** ([open](goals/intake.md#encryption-agent-and-own-servers))
- "Install the encryption agent" - company data is encrypted by an agent the company runs.
- "Where do I get the agent's key and how do I keep it?" - the agent is linked to the company and the link is not lost.
- "We have no computer that is always on" - encryption works without an office PC.
- "Move the agent to another computer" - replace hardware without losing encryption.
- "Who keeps the agent up to date?" - no manual updates.
- "Can we install Schrift on our own server?" - the system runs inside the company's infrastructure.
