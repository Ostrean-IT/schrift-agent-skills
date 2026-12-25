# Loading data and integrations

Goals about bringing existing data, mail and files into Schrift, connecting another system or your own AI assistant through the external API, and installing the encryption agent. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Bringing existing lists and files in

### "Load existing lists instead of typing"
**Goal behind it:** employees, structure, counterparties in bulk.
- **Excel import of the organization structure** - download template, fill, upload; repeated import does not duplicate when external keys are used.
  - How to switch it on: organization structure, section "Імпорт даних з ексель-файлу" (import from an Excel file); Власник, Адміністратор or a configured role.
  - Source: -17, -24
- **Bulk counterparty upload** - standard Excel template with counterparties, contacts and their contact details.
  - How to switch it on: counterparties directory, "Масове завантаження контрагентів" (bulk counterparty upload).
  - Source: -22
- **API import of directories** - one batch call (ImportDictionaries) or single operations; suited for initial load and nightly sync (see "Keep counterparties, employees and structure in sync with our system").
  - How to switch it on: external API option plus API key.
  - Source: api, api-concepts, -44
- **Employee by email only** - convenient for import; access is given on registration or SSO login, no invitation needed.
  - How to switch it on: employee card, email field.
  - Source: -18
- **Repeated import** - a record whose key already exists is skipped, not updated: nothing is duplicated and nothing is changed; the result says how many were added and how many skipped ("ключ уже есть" - key already exists, "без ключа" - no key).
  - How to switch it on: automatic on import (Excel or API).
  - Not described in the help (22.12.2026).
- **Counterparty code already taken** - in a counterparty import, a code (ЄДРПОУ/РНОКПП) that another active counterparty or organization already has rejects the whole file (error 422 "AgentStateCodeNotUnique"), nothing is written; this is not the same as a repeated key, which is only skipped. Fix or remove that row and load again.
  - How to switch it on: automatic on import (Excel or API).
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Load directories from Excel or from another system](../functions/documents.md#load-directories-from-excel-or-from-another-system); [Load counterparties from Excel or keep them in sync with another system](../functions/external.md#load-counterparties-from-excel-or-keep-them-in-sync-with-another-system)

### "Can we bring in the documents we already have in Вчасно?"
**Goal behind it:** the whole document history in one place, or only new documents from now on.
- **History by period** - "Завантажити документи за період з Вчасно" (load documents for a period from Вчасно); the help suggests loading by years, oldest first.
  - How to switch it on: Вчасно integration card -> actions; connecting Вчасно itself is described in the same article.
  - Source: 1012483370
- **Skip what is in Вчасно now** - "Не оновлювати документи, що знаходяться у Вчасно на поточний момент" (do not import documents currently in Вчасно), per ЄДРПОУ, run before automatic sync is enabled.
  - How to switch it on: same actions list.
  - Source: 1012483370
- **One document or the ones that failed** - "Оновити документ Вчасно в Шрифт" (refresh one Вчасно document by its id) and "Синхронізувати з Вчасно документи, не оброблені в Шрифт" (re-fetch documents not processed in Schrift).
  - How to switch it on: same actions list.
  - Source: 1012483370
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Bring documents from Вчасно: history, one document, failed ones](../functions/external.md#bring-documents-from-вчасно-history-one-document-failed-ones)

### "Can I take files from Google Drive or save them there?"
**Goal behind it:** files that live in the cloud reach documents, and finished documents get a copy in the cloud.
- **Upload from Google Drive** - option "завантажте з Google Drive" (upload from Google Drive) in the file upload dialog; Google asks for permission once, then a file picker opens.
  - How to switch it on: any user with a Google account, in the upload dialog.
  - Source: google-drive, -1
- **Save to Google Drive** - any file available to the user can be saved to a chosen Google Drive folder, for example as a backup.
  - How to switch it on: file action; the exact menu item is not named in the help.
  - Source: google-drive, -1

### "Collect applications from clients with the files they must attach"
**Goal behind it:** a client fills a form-like document and adds the required files (a credit application, a request to connect a service).
- **"Загальний доступ" (public access) signer as a form** - a document with this signer serves as a questionnaire when the set of counterparties is not known in advance.
  - How to switch it on: document signing process, signer "Загальний доступ"; there is no setting that makes a set of files mandatory (product owner, 17.12.2026).
  - Source: -32

## Mail into Schrift

### "Can letters come straight into Schrift?"
**Goal behind it:** company mail is handled where the documents are.
- **Schrift mailbox (Schrift+)** - one system mailbox per employee assignment to a position, no own mail server needed. In a company with Schrift Encryption these internal addresses are restricted; a letter from a sender without an own mailbox is not sent and returns to drafts.
  - How to switch it on: employee profile -> tab "Email інтеграції" (email integrations); an administrator manages it in the position card in "Організаційна структура" (organization structure).
  - Source: -46, -24
- **Own external mailboxes** - at most 5 mailboxes per position, all kinds counted; receive only, send only or both; option "Видаляти листи з поштової скриньки після імпорту в Шрифт" (delete letters from the mailbox after import); editable sender name; IMAP only, no POP3; Gmail connects by Google sign-in (OAuth) or by an app password ("Паролі додатків", requires 2-step verification); in a company with encryption only the app password works.
  - How to switch it on: same tab; only users with the role "Зовнішні комунікації" (external communications) and a staff or acting assignment may integrate mail.
  - Source: -46, -24
- Practice: [P17 Receiving incoming e-mail into the DMS](../best-practices.md#incoming-e-mail-and-appeals)
- **Every path (by hand, template, rule, API, import):** [Receive letters into Schrift](../functions/external.md#receive-letters-into-schrift)

### "Make a document or a task from a letter"
**Goal behind it:** an incoming letter becomes a tracked document instead of staying in the inbox.
- **"Створити документ по email" (create a document from an email; the help says "Створення документа за імейлом")** - document created from a letter with attributes from a chosen template; the letter's data is added on top.
  - How to switch it on: from the letter; mailbox integration as above.
  - Source: -46, schrift
- **A task on the basis of a letter** - there is no separate "task from a letter"; a task is created on the basis of the e-mail.
  - Source: product owner, 17.12.2026
- **Download a letter as eml** - any sent or received letter, with its full attributes, for example for a legal check.
  - How to switch it on: from the letter.
  - Source: -46
- Practice: [P18 Registering an incoming letter that came by e-mail](../best-practices.md#incoming-e-mail-and-appeals)
- **Every path (by hand, template, rule, API, import):** [Turn a letter into a document and keep the original](../functions/external.md#turn-a-letter-into-a-document-and-keep-the-original)

### "Why has a letter not arrived yet?"
**Goal behind it:** new mail is picked up in time.
- **Automatic receiving by activity** - every 10 minutes if the user was active within the last hour, hourly if within 12 hours, every 4 hours if within a week.
  - How to switch it on: automatic.
  - Source: -46
- **"Перевірити нову пошту зараз" (check new mail now)** - manual check by the icon.
  - How to switch it on: click the icon.
  - Source: -46
- Letters in the spam folder of the external server are not imported.
- **First letter from an unknown sender** - a letter from an address that is not a colleague, person or counterparty of the company can be marked as spam by a company spam rule or the mail server's verdict; it then leaves the normal lists and shows only under the filter "Спам" (action "Це не спам" returns it). Known senders never go to spam.
  - How to switch it on: the mail filter "Спам".
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Receive letters into Schrift](../functions/external.md#receive-letters-into-schrift)

### "Connect mailboxes for all employees at once"
**Goal behind it:** the administrator sets up mail for the whole company without visiting each profile.
- **Mailbox list from Excel** - administrators upload emails as a list.
  - How to switch it on: "Акаунт компанії" (company account) -> tab "Інтеграція".
  - Source: -46
- **Central management per position** - the administrator manages mail integration of any position.
  - How to switch it on: "Організаційна структура" -> position card -> "Email інтеграції".
  - Source: -46
- **Every path (by hand, template, rule, API, import):** [Connect mailboxes for the whole company and handle leavers](../functions/external.md#connect-mailboxes-for-the-whole-company-and-handle-leavers)

### "My assistant and my acting person need my mailbox"
**Goal behind it:** mail of a position is handled while its holder is away.
- **Position mailbox shared with the position's helpers** - after connecting, the mailbox is available to the assistants (referents) and acting persons of the position.
  - How to switch it on: profile, "Email інтеграції".
  - Source: -12
- **Every path (by hand, template, rule, API, import):** [Connect mailboxes for the whole company and handle leavers](../functions/external.md#connect-mailboxes-for-the-whole-company-and-handle-leavers)

### "An employee left: stop their mailbox"
**Goal behind it:** no more import or sending from a mailbox that is no longer used.
- **"Деактивувати" (deactivate)** - stops import and sending, keeps the settings; the trash icon disconnects fully.
  - How to switch it on: employee profile -> "Email інтеграції"; an administrator can do it for any employee in the position card in "Організаційна структура".
  - Source: -46
- Practice: [P9 Staff change: an employee leaves or moves](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Connect mailboxes for the whole company and handle leavers](../functions/external.md#connect-mailboxes-for-the-whole-company-and-handle-leavers)

## Connecting another system: key and access

### "How do we connect our CRM, accounting system or ERP?"
**Goal behind it:** another program works with Schrift documents without people copying data.
- **External API** - address `https://<company domain>.ostrean.com/api/v1/External` (or the company's own domain); the catalog and OpenAPI document are at api-docs.ostrean.com.
  - How to switch it on: tick the external API option on the "Акаунт компанії" page ("Інтеграції" -> "Використання зовнішніх API", on by default per -17); the external API and webhooks are on every tariff, Free included (-44).
  - Source: api, -44, -17
- **Employee API key** - works like a login and password: the program acts on behalf of a position with the same access as the employee in the web app; one key per program lets you see requests per program; for a working integration use a separate key on a regular staff position with template access, your own key only for tests.
  - How to switch it on: employee profile, tab "Мої посади" (my positions) -> "Створення API ключа" (create API key); the role needs the right to change "Об'єкти - Дії" (objects - actions); a position without an assigned employee cannot get a key.
  - Source: -12, -44, api, api-concepts
- **Integrator recipe** - one key on a position with exactly the rights the program needs; send the header `Idempotency-Key` on creating requests (document, task, chat, plan item, note, message, files) - a repeat with the same key and the same request within 24 hours creates nothing and returns the first answer with `Idempotent-Replayed: true`; always tell the programmer the tariff request limit - per minute and per day, answer 429 with `Retry-After` (see "Will our integration get blocked?"); with webhooks verify the signature of every message over the raw body bytes (see "Tell our system the moment something changes").
  - How to switch it on: the header on the request; no setting.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Switch on the external API and give a program a key](../functions/external.md#switch-on-the-external-api-and-give-a-program-a-key)

### "A key that does not depend on a real person"
**Goal behind it:** the integration keeps working when people leave or move.
- **Integration position + technical employee** - a separate position (for example "Інтеграція CRM"), a technical employee with a staff assignment and a company email; history shows that the integration did the action. The technical employee takes a user seat in the tariff.
  - How to switch it on: create the position, invite the employee, give roles and template access; the technical employee creates the key himself (an administrator cannot create it for another person), optionally "Тільки для читання" (read-only) or "Для ШІ" (for AI).
  - Source: -17, api, api-concepts
- **Who did it** - in an event made through a key, "В особі співробітника" (on behalf of the employee) shows the employee and the key name in brackets.
  - How to switch it on: automatic.
  - Source: api
- **Every path (by hand, template, rule, API, import):** [Switch on the external API and give a program a key](../functions/external.md#switch-on-the-external-api-and-give-a-program-a-key)

### "The integration must see all company documents"
**Goal behind it:** export to accounting or CRM regardless of who works on a document.
- **Right "Super Admin API"** (group "Адміністрування") - read level reads all objects without position access check; change level acts without position access.
  - How to switch it on: add the right to the role of the technical employee; the help advises it only when really needed.
  - Source: -17
- **Every path (by hand, template, rule, API, import):** [Switch on the external API and give a program a key](../functions/external.md#switch-on-the-external-api-and-give-a-program-a-key)

### "Switch off a key we no longer trust"
**Goal behind it:** a contractor changed or a key may have leaked.
- **Delete the key** - requests with it stop and the key cannot be restored; a key also stops when its assignment ends. A key made in the contractor's test company does not work in yours.
  - How to switch it on: the technical employee, tab "Мої посади" -> "API ключі" (API keys) -> "Видалити ключ" (delete key).
  - Source: -17, api-concepts
- **Every path (by hand, template, rule, API, import):** [Switch on the external API and give a program a key](../functions/external.md#switch-on-the-external-api-and-give-a-program-a-key)

### "Will our integration get blocked?"
**Goal behind it:** a steady integration within the company's limits.
- **Company request limits** - per minute / per day: Free 100 / 100 000, Pro 300 / 300 000, Premium 500 / 500 000, Enterprise individual; multiplied by employee count in the last invoice (x1 up to 100, +0.1 per started hundred); separate from web app limits; a traffic limit applies to file routes.
  - How to switch it on: automatic; on HTTP 429 wait the seconds given in `Retry-After`.
  - Source: api, -12
- **Batches** - the help suggests splitting large loads into batches of 200-300 operations per request to avoid timeouts.
  - Source: api
- **Error answers** - codes 400/401/403/404/409/422/429 with a readable label; "Функція недоступна у поточному тарифному плані" (function not available on the current tariff) means the tariff lacks the function.
  - Source: api-concepts, api-glossary
- **Every path (by hand, template, rule, API, import):** [Stay inside the API limits](../functions/external.md#stay-inside-the-api-limits)

## Documents between the accounting system or ERP and Schrift

### "Work with an accounting or another system"
**Goal behind it:** send documents from the accounting system or ERP the person works in for approval and signing, also with counterparties.
- **External API for accounting systems** - create documents by template, track changes (Documents/Changes, Documents/ByEvents), use external keys. Content is a printed form in pdf, xlsx or docx; the integration module offers at least "Відправити документ у Шрифт" (send to Schrift), document status, "Оновити стан документа і відомості про підписання" (refresh status and signing details), "Перейти за посиланням на документ" (open the document link).
  - How to switch it on: tick the external API option on the "Акаунт компанії" page; on every tariff, Free included (-44); API key in the employee profile; for a working integration use a separate key on a regular staff position with template access.
  - Source: -44, -12, api, api-scenarios
- **Document by template with files** - file upload, then document creation from a company template; the template defines journal, mailing, signers, access; without recipients only the creator sees the document; files not attached within 3 days are deleted.
  - How to switch it on: API calls in "Сценарії інтеграції" (integration scenarios), section "Документ за шаблоном з облікової системи".
  - Source: api, api-scenarios, api-concepts
- **Usual Schrift process afterwards** - any document-flow process; changes of status, files and signers go back to the accounting system.
  - How to switch it on: automatic after creation.
  - Source: -44
- For the accounting system or ERP the person works in, do not name any specific product yourself; say: Schrift has a developed external API, and many clients quickly set up a good integration with their ERP themselves or with their own AI and the help center.
- Practice: [P24 Supplier invoices and acts of completed work against a contract](../best-practices.md#procurement-invoices-payment-tender)
- **Every path (by hand, template, rule, API, import):** [Create documents and tasks from another system](../functions/external.md#create-documents-and-tasks-from-another-system)

### "The integration made a document - hand it to a real employee"
**Goal behind it:** a person owns and signs what the program created.
- **Change of executor** - the document passes to the chosen employee; the integration's position stays an observer and can no longer delete it; issued signing tasks are revoked; signing can start right after the transfer.
  - How to switch it on: API call ChangeDocumentExecutor (the owner cannot be set at creation); the employee can be found by your own code (external key).
  - Source: api-concepts, api-scenarios
- **Every path (by hand, template, rule, API, import):** [Create documents and tasks from another system](../functions/external.md#create-documents-and-tasks-from-another-system)

### "Match Schrift documents with our own records"
**Goal behind it:** find the Schrift document for a record in your system and back.
- **External keys** - your own code on documents, employees, positions, departments, counterparties; a key group per database, unit or legal entity (values 0-99 reserved, use 100+). Keys are not unique: re-sending creates a second document, so keep the Schrift document id.
  - How to switch it on: API, at creation or later.
  - Source: -44, api-concepts, api-scenarios
- **Every path (by hand, template, rule, API, import):** [Create documents and tasks from another system](../functions/external.md#create-documents-and-tasks-from-another-system)

### "Show the Schrift status and signatures in our system"
**Goal behind it:** people see signing progress without opening Schrift.
- **Document and its signing route** - state (draft, signing, registered, archive, rejected, deleted...), number and date; each signature, visa or approval with its state and dates.
  - How to switch it on: API document and plans requests.
  - Source: api
- **Change feed** - what changed since the last poll (the help suggests every few minutes; covers the last 7 days), or documents changed in a period; who did what through the events list.
  - How to switch it on: API Documents/Changes, Documents/ByEvents, events list.
  - Source: -44, api-concepts, api-scenarios, api-operations
- Practice: [P4 Contract register with details](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Read statuses, signatures and changes in your own system](../functions/external.md#read-statuses-signatures-and-changes-in-your-own-system)

### "Tell our system the moment something changes"
**Goal behind it:** no constant polling.
- **Webhooks** - signed HTTPS calls on events (document created or updated, task updated); only events the key's position can see; up to 3 subscriptions per key, 50 per company; retries for about 3 days; test, pause, resume, redeliver.
  - How to switch it on: API, or profile -> position -> block "API ключі" -> button "Веб-хуки" (webhooks) in the key row; needs a tariff with external API access and an HTTPS receiver on port 443.
  - Source: api, api-operations
- **Every path (by hand, template, rule, API, import):** [Get told the moment something changes (webhooks)](../functions/external.md#get-told-the-moment-something-changes-webhooks)

### "Keep accounting reports in Schrift"
**Goal behind it:** stock balances, production, period totals stored and searchable.
- **Report documents from the accounting system** - stored as electronic documents with full-text search.
  - How to switch it on: through the same accounting integration.
  - Source: -44

## Directories, staff data and settings from another system

### "Keep counterparties, employees and structure in sync with our system"
**Goal behind it:** one source of truth for lists, no double typing.
- **Batch import and single operations** - counterparties, contacts, employees, positions, organizations, departments, assignments, tags, custom directories, nomenclature; batch for the first load and nightly sync, single operations for one-off changes; results with statuses.
  - How to switch it on: API ImportDictionaries or per-record operations.
  - New employees are not invited by the import: the integration sends `SendEmployeeInvitation` for each person separately; the person needs an e-mail and an assignment already in effect.
  - Source: api-concepts, api-operations, api, -22
- **Organization structure from an HR or accounting system** - organization, department, position, employee, assignment in that order; journal access of positions; find who sits on a position by your own code.
  - How to switch it on: API, see "Сценарії інтеграції".
  - Source: api-scenarios
- **Custom directories** - for example contract types, used in document attributes.
  - How to switch it on: API.
  - Source: api-scenarios
- Practice: [P9 Staff change: an employee leaves or moves](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Load directories from Excel or from another system](../functions/documents.md#load-directories-from-excel-or-from-another-system); [Load counterparties from Excel or keep them in sync with another system](../functions/external.md#load-counterparties-from-excel-or-keep-them-in-sync-with-another-system); [Keep directories, structure and employee data in sync](../functions/external.md#keep-directories-structure-and-employee-data-in-sync)

### "Show employees their vacation balance from our HR system"
**Goal behind it:** an employee sees their own data from the accounting system or ERP in Schrift.
- **Block "Дані з зовнішньої системи" (data from an external system)** - read-only, only in the employee's own profile (vacation balance, schedule, personnel number); each send replaces the whole block; there is no block if nothing was sent.
  - How to switch it on: the integration sends the data in the employee record through the API.
  - Source: -12, api-scenarios
- Practice: [P21 Vacation and business-trip requests and orders](../best-practices.md#hr-documents-absences-and-personal-files)
- **Every path (by hand, template, rule, API, import):** [Keep directories, structure and employee data in sync](../functions/external.md#keep-directories-structure-and-employee-data-in-sync)

### "Put tags on documents from our system"
**Goal behind it:** documents are grouped by the codes of your system.
- **Tags through the API** - read and replace tags of documents and tasks, create tags; creating needs access to the tag directory and is limited by the company tag-creation setting.
  - How to switch it on: API.
  - Source: -35, api-scenarios, api-operations
- **Every path (by hand, template, rule, API, import):** [Put tags, files and links on objects from a program](../functions/external.md#put-tags-files-and-links-on-objects-from-a-program)

### "Change automation rules from an integration"
**Goal behind it:** rules are maintained by a program or an AI assistant.
- **Rules through the API** - read, create, change, copy, enable and disable rules, steps and actions; history shows the same as for changes in the web app.
  - How to switch it on: API, "Операції API" section "Правила автоматизації" (automation rules).
  - Source: -48
- **Delete a rule, a step or an action through the API** - `DeleteAutoRule`, `DeleteAutoRuleStep`, `DeleteAutoRuleStepPlanItem`; the rule, step or action is gone for good. To only stop a rule, deactivate it by `UpdateAutoRule` instead: the rule stays and can be turned back on. Neither keeps the open results: at the next automation pass over a document, what the rule made there and no other rule takes over (signing rows without a valid signature, sending and SEV OVV rows, events) can be removed; after a deactivated rule is turned on again, the next pass over each document creates them anew. Say this to the user before turning a rule off, then count them (the skill's "Checks at the moment of a change"). A key "Для ШІ" (for AI) gets 422 `Exceptions.ApiKeyIrreversibleOperationNotAllowed` on a delete until "Дозволити ШІ незворотні дії" (allow AI irreversible actions) is switched on for it. Deleting is an irreversible operation: name the consequences and ask first (the skill's "Irreversible operations").
  - How to switch it on: API, "Операції API" section "Правила автоматизації" (automation rules).
  - Source: API documentation (DeleteAutoRule, DeleteAutoRuleStep, DeleteAutoRuleStepPlanItem, UpdateAutoRule); automation cleanup in the Docum code (21.12.2026)
- **Every path (by hand, template, rule, API, import):** [Maintain automation rules, templates and settings from a program](../functions/external.md#maintain-automation-rules-templates-and-settings-from-a-program)

## Your own AI assistant

### "Can I connect ChatGPT or Claude to Schrift?"
**Goal behind it:** your own AI assistant works in Schrift for you.
- **Key "Для ШІ" (for AI)** - the AI acts with exactly the rights of your position; no new employee, position or tariff seat; Schrift does not supply the AI (own subscription, the AI must send HTTP requests with the key header); everything the AI reads goes to the AI provider. The marks cannot be changed later - delete the key and create a new one.
  - How to switch it on: choose the position in the positions menu -> profile, tab "Мої посади" -> "Створення API ключа" -> name, tick "Для ШІ" (and if you want "Тільки для читання") -> "Згенерувати та скопіювати" (generate and copy); only the employee himself, for his own position. No button if "Використання зовнішніх API" is off; the external API is on every tariff, Free included.
  - Source: -1904621295
- **Its own share of limits** - AI-key requests first use a separate 30 % of the company's minute and day limits, then the common limit.
  - How to switch it on: automatic.
  - Source: api
- **Every path (by hand, template, rule, API, import):** [Connect your own AI assistant](../functions/external.md#connect-your-own-ai-assistant)

### "Teach the AI how Schrift works"
**Goal behind it:** the AI answers and acts correctly from the first message.
- **Help and API catalog as reading** - the help center and api-docs.ostrean.com; key articles "Робота із зовнішніми API", "Поняття API", "Сценарії інтеграції", "Словник API"; a ready first-message text, including "show me before any change and wait for confirmation".
  - How to switch it on: paste the text as the first message; the key goes into the AI's secret settings, not into the chat.
  - Source: -1904621295
- **Every path (by hand, template, rule, API, import):** [Connect your own AI assistant](../functions/external.md#connect-your-own-ai-assistant)

### "Let the AI check and prepare work for me"
**Goal behind it:** routine control and triage done by the AI, decided by you.
- **Assignment control** - "Контроль доручень" (assignment control): the AI finds stalled or near-deadline assignments; "Тільки для читання" is enough.
  - Source: -1904621295
- **Reminders in Schrift** - the AI writes to executors in the task feed that a deadline is near or passed.
  - Source: -1904621295
- **Triage of incoming** - the AI reads new incoming documents and prepares tasks for executors for you to check.
  - How to switch it on: a key without "Тільки для читання"; the help suggests starting read-only and making a separate changing key later.
  - Source: -1904621295
- Practice: [P7 A manager's resolution on an incoming document](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Connect your own AI assistant](../functions/external.md#connect-your-own-ai-assistant)

### "A bot answers an employee only with what that employee sees"
**Goal behind it:** no one learns from the bot what they could not open themselves.
- **Right "API лише ActAs (читання очима посад)" (read through the eyes of positions)** - the agent's key reads with the access of the positions named in the header `X-Act-As-Position-Ids`; a key with "Super Admin API" can do the same; the integration code takes those positions from the verified sender of the conversation; without the header the agent acts only from its own position.
  - How to switch it on: a separate position for the agent with a role holding this right; only the Owner adds this right to a role.
  - Source: -16, api-scenarios, api
- **Every path (by hand, template, rule, API, import):** [Connect your own AI assistant](../functions/external.md#connect-your-own-ai-assistant)

## Encryption agent and own servers

### "Install the encryption agent"
**Goal behind it:** company data is encrypted by an agent the company runs.
- **Step-by-step connection** - agent folder with docker-compose.yml and settings.env (domain name and company ID from "Інформація про компанію" (company information)), start with docker compose, open the agent page http://localhost:5014 (local only, 20 languages), paste the key in "Підключення агента" (agent connection) -> "Підключити" (connect).
  - How to switch it on: Docker Engine 25+ on x86-64, or Mac M1+ with Docker Desktop; stable always-on internet, no inbound ports; Pro tariff or higher with the Schrift Encryption add-on ordered; the owner or an administrator with the right to manage security.
  - Source: schrift-encryption-1
- **Every path (by hand, template, rule, API, import):** [Encrypt the company's documents](../functions/documents.md#encrypt-the-companys-documents)

### "Where do I get the agent's key and how do I keep it?"
**Goal behind it:** the agent is linked to the company and the link is not lost.
- **"Отримати API-ключ доступу" (get access API key)** - shown only once, keep it like a password; one agent key per company; id, creation date and "Термін дії" (validity) shown under it; a key from this button does not expire. "Видалити ключ" deletes it at once without confirmation and the agent stops.
  - How to switch it on: menu "···" -> "Адміністрування" -> "Акаунт компанії" -> tab "Безпека" (security), block "Шифрування - Schrift Encryption"; the owner or an administrator with the right to manage security.
  - Source: schrift-encryption-1

### "We have no computer that is always on"
**Goal behind it:** encryption works without an office PC.
- **Agent in a data centre or cloud** - a virtual machine with Docker (the help gives kamatera.com as an example, Azure Container Apps or Amazon ECS also possible, image ostrean/encryptionagent:latest); location Germany suggested, as Schrift servers are there; minimum 1 vCPU, 1 GB RAM, 10 GB disk for up to 20 employees; the /app/logs folder must be on persistent storage because the keys are there.
  - How to switch it on: copy settings.env and docker-compose.yml to the machine and start with docker compose; open the agent page through an SSH tunnel to port 5014.
  - Source: -39, schrift-encryption-1

### "Move the agent to another computer"
**Goal behind it:** replace hardware without losing encryption.
- **Copy the folder** - stop the agent, copy its whole folder (including encryptionagent.db), start it on the new machine; with a valid key in the database it starts by itself. Only one agent installation per company works at a time; a second one waits.
  - How to switch it on: commands in the article.
  - Source: schrift-encryption-1, -39

### "Who keeps the agent up to date?"
**Goal behind it:** no manual updates.
- **Update service** - checks for a new version every minute and updates automatically, keeping keys and settings; older installations without it need a new docker-compose.yml.
  - How to switch it on: automatic.
  - Source: schrift-encryption-1

### "Can we install Schrift on our own server?"
**Goal behind it:** the system runs inside the company's infrastructure.
- **Enterprise tariff** - all Premium capabilities plus on-premise installation on the client's server by separate agreement; price agreed individually.
  - How to switch it on: "Відправити запит" (send request) on the Enterprise card of the tariff page. Installation on the client's own server is by separate agreement (product owner, 17.12.2026).
  - Source: -19
