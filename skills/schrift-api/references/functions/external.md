# Functions: Counterparties, exchange, mail and integrations

Every path to each function, from the product specification (22.12.2026). How to use: [../functions.md](../functions.md).

## Counterparties

### Keep one list of counterparties and find them fast
- **Manually:** "Контрагенти" [Counterparties] directory: tabs "Всі / Schrift Intercompany / Доступ за посиланням / Інші", search, attribute filters, own columns, active/archive switch; the same list is also in the employee profile section "Зовнішні комунікації" [External communications].
- **Template:** a template can preset parties and recipients of a new document, so the counterparty is picked once per template.
- **Automation rule:** conditions on the counterparty (count of parties or contacts, tax code empty, attribute "Валідований" [Validated]); see "Stop a document with incomplete counterparty data".
- **API:** `GET External/Dictionaries/Agents`, `.../Agents/{AgentId}`, `.../Agents/{AgentId}/Persons`, `.../Persons`, `.../Contacts`; documents of a counterparty: `GET External/Documents?AgentId=` (access) or `PartyAgentId=` (party).
- **Import:** Excel upload "Масове завантаження контрагентів" [bulk counterparty upload] or API import (see "Load counterparties from Excel or keep them in sync").
- **Grows into:** manual directory -> custom attributes and filters -> validation rules -> sync from the accounting system.
- **Goals:** [Where is the list of all our counterparties?](../goals/external.md#where-is-the-list-of-all-our-counterparties)
- **Spec:** Контрагенты (counterparties.md, counterparties-ui.md), Внешний API (external-api-routes.md).

### Add a counterparty without filling forms
- **Manually:** type an unknown email into the recipients field (creates the counterparty and the first contact), or "+Одержувач" / "+Контрагент" / "+Контакт" in the document; or "Контрагент" button in the directory; a ЄДРПОУ (8 digits) or РНОКПП (10 digits) fills the card from the state registry.
- **Template:** recipients preset in the template; the recipient kind "Новий контакт надасть свої дані" [new contact will give own data] covers a person you do not know yet.
- **Automation rule:** action "Змінити документ" [Change document], option "Додавати контрагентів, названих у темі документа" [add counterparties named in the subject] - only adds, not in companies with encryption.
- **API:** `POST External/Dictionaries/Agents` (CreateAgent), then `POST .../Persons`, `POST .../Contacts`; or name the party in `PartyAgents[]` of `POST External/Documents`.
- **Import:** Excel template or `POST External/Dictionaries/Import`; counterparties also arrive on their own from Вчасно, M.E.Doc (ПТАХ) and СЕВ ОВВ documents (found by country and tax code, created if missing).
- **Grows into:** one-off typing -> template with the usual parties -> rule that adds parties from the subject -> import from the accounting system.
- **Goals:** [How do I add a new counterparty quickly?](../goals/external.md#how-do-i-add-a-new-counterparty-quickly)
- **Spec:** counterparties.md (создание контрагента, поиск в госреестре, CP-CODE-UNIQUE), counterparties-ui.md (сценарии 2, 4, 13), vchasno.md, sev-ovv.md.

### Prevent a duplicate counterparty code
- **Manually:** the create/edit form warns before saving when an active counterparty or own organization with the same code (ЄДРПОУ / РНОКПП) exists in the same country; archived records and individuals are not compared.
- **API:** the same check refuses the duplicate with 422 `Exceptions.AgentStateCodeNotUnique` on CreateAgent and UpdateAgent.
- **Import:** imports and the integrations do not refuse a duplicate the same way (integrations reuse the active counterparty found by code).
- **Grows into:** warning in the form -> clean-up by merging (next function).
- **Goals:** not in the help
- **Spec:** counterparties.md (CP-CODE-UNIQUE), counterparties-ui.md (проверка дубля).

### Several contacts per counterparty and their contact details
- **Manually:** "+Контакт" next to the recipients, or counterparty window -> contacts -> add; one contact can be marked as the main one (used by automation rules); phone, email, messenger and address are separate contact details; archive or edit a contact.
- **Template:** a send group (recipient group) bundles recipients for repeated use; the recipient kind "Новий контакт надасть свої дані" [new contact will give own data] covers a person you do not know yet.
- **Automation rule:** executor formula "Усі контакти за заданими умовами" [all contacts by conditions], e.g. only contacts with an email; the main contact is used by rules.
- **API:** `POST/PATCH/DELETE External/Dictionaries/Persons` and `.../Contacts`, `GET .../ContactTypes`.
- **Import:** Excel template carries contacts and their contact details; `Import` batch.
- **Grows into:** contacts by hand -> main contact + rules choosing contacts -> contacts synchronised from the CRM.
- **Goals:** [The counterparty has a director, an accountant and a lawyer](../goals/external.md#the-counterparty-has-a-director-an-accountant-and-a-lawyer)
- **Spec:** counterparties-persons.md, counterparties-ui.md (сценарии 9-10), send-groups.md.

### Fix, archive, merge or delete counterparty records
- **Manually:** edit in the directory or info window; "Архівувати" (archive) closes the guest access of the counterparty and its contacts; delete only a record with no references; card menu "Об'єднати з дублікатом" [merge with duplicate] with "Поміняти місцями" [swap which stays] - irreversible; contacts merge the same way.
- **API:** `PATCH` and `DELETE External/Dictionaries/Agents`; no External API route for merging.
- **Import:** a batch can change and archive records (a code change to a duplicate together with archiving is refused).
- **Grows into:** one-off clean-up -> regular de-duplication when the directory is fed by an import.
- **Goals:** [Fix or clean up counterparty data](../goals/external.md#fix-or-clean-up-counterparty-data)
- **Spec:** counterparties.md (CP-MERGE-01, CP-DEL-01, архивирование), counterparties-ui.md (сценарии 5, 7, 8).

### See the history of changes of a counterparty
- **Manually:** counterparty card -> history (who added, changed, archived, deleted or merged a counterparty, contact or contact detail); needs the extended-administration part of the tariff.
- **API:** no External API route for the counterparty history (company change log is a separate read).
- **Grows into:** audit of directory changes after an import goes wrong.
- **Goals:** not in the help
- **Spec:** counterparties.md (CP-LOG-01), counterparties-ui.md (сценарий 12).

### Check counterparties and refuse unchecked ones
- **Manually:** "Валідувати" in the counterparty card menu (with an optional expiry date and a note; after the date the counterparty shows as not validated), "Скасувати валідацію", "Змінити дату валідації"; the feature is switched on in company settings ("Валідація контрагентів"); needs the validation right.
- **Automation rule:** condition on the counterparty attribute "Валідований" = "Ні", then block, add a security step or send for approval; also by document type, direction, attributes or amount.
- **API:** validation fields on `POST/PATCH External/Dictionaries/Agents`; need the validation right (without it 422 `AccessIsDenied`).
- **Import:** the same fields in a batch, same right.
- **Grows into:** manual check -> expiry dates -> rules that stop deals with unchecked parties -> white list of allowed parties.
- **Goals:** [Don't sign anything with an unchecked company](../goals/external.md#dont-sign-anything-with-an-unchecked-company)
- **Spec:** counterparties.md (валидация, правила 9-11), counterparties-ui.md (сценарии 6, 12), automation rules (ARULE-VCH-01, условия по контрагенту).

### Stop a document with incomplete counterparty data
- **Automation rule:** conditions "Об'єкт.Сторона.Кількість контрагентів", "...Держ. Ідентифікатор" (tax code empty), "...Кількість контактів" with action "Блокувати документ" [block document]; inactive contacts and own organizations are not counted.
- **API:** `GET External/Documents/{DocumentId}/Parties` shows what the rule sees; rules themselves by API (see "Maintain automation rules, templates and settings from a program").
- **Grows into:** one rule for contracts -> rule table per document type -> same checks run on documents arriving from integrations.
- **Goals:** [Stop a document with incomplete counterparty data](../goals/external.md#stop-a-document-with-incomplete-counterparty-data)
- **Spec:** automation-rules.md, automation-rules-conditions.md (условия по сторонам), counterparties.md.

### Fill the parties of a document automatically
- **Manually:** field "Сторони" [Parties] on tab "Деталі" [Details]; signers appear there by themselves; removing a party offers to remove its unsigned rows, a party with signed, Вчасно or Intercompany rows stays.
- **Template:** the template presets parties and can hide the field; "Сторони документа" in company "Загальні налаштування" switches the field.
- **Automation rule:** "Змінити документ" action: parties from the document subject; "Записати посаду в атрибут контрагента" [write a position into a counterparty attribute] to keep the counterparty's signer on its card.
- **API:** `PartyAgents[]` in `POST External/Documents`; read with `GET External/Documents/{DocumentId}/Parties`; filter documents by `PartyAgentId`.
- **Import:** documents from Вчасно, ПТАХ and СЕВ ОВВ bring their parties.
- **Grows into:** parties by hand -> template parties -> rule from the subject -> parties set by the integration at creation.
- **Goals:** [The document's parties should fill in automatically](../goals/external.md#the-documents-parties-should-fill-in-automatically)
- **Spec:** документы: стороны (creation-form.md, templates.md), automation-rules-ui.md (parties_by_subject), external-api-routes.md.

### Load counterparties from Excel or keep them in sync with another system
- **Manually:** counterparty directory -> "Завантажити з файлу" -> "Завантажити шаблон файлу", fill, upload; the same loader exists for the organization structure.
- **API:** `POST External/Dictionaries/Import` (batch: counterparties, contacts, employees, positions, organizations, departments, assignments, tags, custom directories, nomenclature) or single `POST/PATCH/DELETE` per kind; groups and items of the nomenclature also by `POST External/Dictionaries/NomenclatureItems/Import`.
- **Import:** the batch is the import: external keys make a repeated load update rather than duplicate; results come per item with statuses.
- **Grows into:** one Excel load -> nightly batch from the accounting system or CRM -> single operations for changes during the day.
- **Goals:** [Load existing lists instead of typing](../goals/intake.md#load-existing-lists-instead-of-typing); [Keep counterparties, employees and structure in sync with our system](../goals/intake.md#keep-counterparties-employees-and-structure-in-sync-with-our-system)
- **Spec:** dictionaries-import.md, dictionaries-import-kinds.md, dictionaries-import-ui.md, counterparties-ui.md (сценарий 11), external-api-routes.md (справочники).

### Find all correspondence with a person or a company
- **Manually:** filter "Переписка" [Correspondence] in "Комунікації" by contact; letters from counterparties land in "Розібрати" [to sort]; a quick recipient search by name or the globe tab shows if the contact is online; section "Пошта" lists letters of a contact.
- **API:** `GET External/Documents?PersonId=` / `AgentId=` for documents and events; letters appear as `EntityType` 50.
- **Grows into:** a saved filter in the mail section -> a rule that routes letters of a counterparty to a responsible person.
- **Goals:** [Find all my correspondence with a person](../goals/external.md#find-all-my-correspondence-with-a-person)
- **Spec:** email-documents.md (списки, поиск писем контакта), inbox.md, external-api-routes.md.

## Outside parties and partner companies

### Decide who in the company may deal with outside parties
- **Manually:** three switches: the organization tab "Зовнішні комунікації" (contact with counterparties on or off for all its positions), the role "Зовнішні комунікації" on a position (also needed to send letters and to integrate mail), and the company setting that adds this role to every new position (on by default).
- **Template:** a template's executors and recipients still need the role to reach counterparties.
- **API:** `GET External/Dictionaries/Roles`; roles of an assignment are returned in the assignment answers; no External API route to change an organization switch.
- **Import:** roles of assignments can be set by the assignments batch.
- **Grows into:** a few trusted people -> role granted by default to every new position -> organization-level switches per legal entity.
- **Goals:** [Who in our company may write to counterparties?](../goals/external.md#who-in-our-company-may-write-to-counterparties)
- **Spec:** roles-permissions.md (ROLE-24), company-settings.md ("Добавлять роль «Внешние коммуникации» при создании новой должности"), structure.md.

### Show a partner only what we choose about our company
- **Manually:** hide the organization (the partner sees no names and can answer only inside received documents); a legal-structure organization with a mirror position shows legal names and positions (also in the QR code of a registered document); international names of organization, position and employee are shown to a partner of another country; guest letters follow the country of the contact.
- **API:** no External API route for these settings.
- **Grows into:** default visibility -> legal structure for outside use -> international names for foreign partners.
- **Goals:** [Can the counterparty see our internal structure?](../goals/external.md#can-the-counterparty-see-our-internal-structure); [Foreign partners should see names in Latin](../goals/external.md#foreign-partners-should-see-names-in-latin); [Who of us does the partner see?](../goals/external.md#who-of-us-does-the-partner-see)
- **Spec:** intercompany.md, intercompany-transfer.md (видимость должностей), structure.md.

### Give an outside person access to a document
- **Manually:** put the counterparty or contact into recipients when opening access or sending a message; "Налаштування доступу" [access settings] closes access; a personal guest link is issued for a contact that already has access and can be deactivated and turned on again; one link for everybody ("Загальний доступ" [public access]) is available on paid tariffs only.
- **Template:** recipients and signers with outside contacts preset in the template; the public-access signer lets many people sign their own copy.
- **Automation rule:** a rule step can name a counterparty contact as executor or recipient; the guest link then goes to a contact with an email by itself when an event is addressed to the contact.
- **API:** `POST External/Documents/{DocumentId}/OpenAccess`, `.../OpenGuestAccess` (guest link code for a contact who already has access), `.../CloseGuestAccess`, `GET .../Accesses`; the same for tasks under `External/Documents/Tasks/{TaskId}/`.
- **Grows into:** one guest link -> template with outside signers -> public link for mass contracts -> Intercompany when the partner moves into Schrift.
- **Goals:** [What does the outside person see?](../goals/external.md#what-does-the-outside-person-see); [Contracts with many clients through one link](../goals/external.md#contracts-with-many-clients-through-one-link); [Close a document from the counterparty](../goals/external.md#close-a-document-from-the-counterparty)
- **Spec:** guest-links.md, workgroup.md, tariff-limits.md (FREE-06), external-api-routes.md.

### Collect signatures without a Schrift company
- **Manually:** public site "Шрифт.Підпис": upload files, add signers by email, everyone signs one document; the creator can "Продовжити у Шрифт" [continue in Schrift] and move everything to a company; unfinished documents are deleted after a period of inactivity with a warning; a counterparty that cannot open links can sign in its own system and send the signature file back.
- **API:** no External API route (the site has its own public interface).
- **Import:** import of an outside signature file into the signing row.
- **Grows into:** free one-off signing -> own company with templates and routes.
- **Goals:** [I have no company in Schrift, but need signatures](../goals/external.md#i-have-no-company-in-schrift-but-need-signatures); [The counterparty won't open our links](../goals/external.md#the-counterparty-wont-open-our-links)
- **Spec:** public-signing.md (PUBSIGN-19, PUBSIGN-21), signing-facsimile-import.md, companies.md (срок жизни песочницы).

### Work with a partner who also uses Schrift (Intercompany)
- **Manually:** the partner presses "Продовжити у Шрифт" in the guest view and moves the document to a position with the role "Зовнішні комунікації"; each company then keeps its own synchronised copy (documents, tasks, files, routes, signatures); a common signing order is shown with copies of partner rows; "Дозволити зміну документа" [allow change] after signatures; the Communications list per position shows who talks to whom.
- **API:** the shared document is read as any document; access and guest calls as above; no External API route for the Intercompany move itself.
- **Import:** counterparty cards of partner companies arrive by themselves and update when the partner changes its card.
- **Grows into:** guest link -> partner moves to Schrift -> both sides on one route -> shared card updates.
- **Goals:** [Our partner also uses Schrift](../goals/external.md#our-partner-also-uses-schrift); [Signing order with another company](../goals/external.md#signing-order-with-another-company); [Change a contract after the counterparty signed](../goals/external.md#change-a-contract-after-the-counterparty-signed)
- **Spec:** intercompany.md, intercompany-transfer.md, counterparties.md (CP-IC-01).

### Stop contact with a company or a person
- **Manually:** block one contact or counterparty for your own position (mutual, only for that position) in the employee profile or the counterparty window; deactivate for the whole company in the directory or the organization tab "Зовнішні комунікації"; a non-administrator can block only if the organization allows external contact and the position holds the role.
- **API:** no External API route for blocking, deactivating or archiving a counterparty.
- **Grows into:** one blocked contact -> deactivated counterparty for the company.
- **Goals:** [Stop all contact with this company or person](../goals/external.md#stop-all-contact-with-this-company-or-person)
- **Spec:** intercompany-transfer.md (блокировки коммуникаций, правила 9-14), counterparties.md (архивирование).

## Exchange services

### Connect Вчасно and set who receives incoming documents
- **Manually:** "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з Вчасно" -> "Підключити": API key and ЄДРПОУ, default signer, position that receives incoming documents, option of automatic state sync (about once a minute; Schrift turns it off after two refusals of the key in a row), field of own-side emails that must not decide the owner, table "Типи документів Вчасно" (document categories), turn the connection off or delete it.
- **Automation rule:** formula "Об'єкт.Інтеграції.Наш підписант Вчасно за email.Посада" with "Змінити власника" and "Записати посаду в атрибут контрагента" routes an incoming document to the right owner.
- **API:** no External API route for the connection settings.
- **Import:** history loads below.
- **Grows into:** one key -> categories mapped to document types -> rules by our signer's email -> history load.
- **Goals:** [Exchange documents through Вчасно](../goals/external.md#exchange-documents-through-вчасно); [Incoming from Вчасно should reach the right person](../goals/external.md#incoming-from-вчасно-should-reach-the-right-person)
- **Spec:** company-integrations.md (Вчасно, правила 17-25), vchasno-api.md, vchasno.md.

### Send, sign and recall a document through Вчасно
- **Manually:** the route has a counterparty row for Вчасно; the executor sends the prepared document (checks on file kind, route and details run first), the signer passes the signature or refusal, the sender recalls while no valid counterparty signature exists; a failed transfer stops signing and shows the error; document deleted in Вчасно is marked in Schrift.
- **Template:** a template with a Вчасно row and the "Погодження" step offering "Запропонувати замінити файл на PDF для Вчасно" (КЕП signatures are then requested again).
- **Automation rule:** the "Погодження" action offers the PDF replacement; rules react to external states.
- **API:** no External API route for the Вчасно actions; the document itself is read as usual.
- **Grows into:** manual send -> template with Вчасно row -> automatic receive and state sync.
- **Goals:** [Exchange documents through Вчасно](../goals/external.md#exchange-documents-through-вчасно)
- **Spec:** vchasno-documents.md, vchasno.md.

### Bring documents from Вчасно: history, one document, failed ones
- **Manually:** integration card -> "Додатково" [Advanced]: "Завантажити документи за період з Вчасно", "Оновити документ Вчасно в Шрифт" (by document id), "Синхронізувати з Вчасно документи, не оброблені в Шрифт", "Не оновлювати документи, що знаходяться у Вчасно на поточний момент" (before turning auto sync on); only one process runs at a time; counters show total and unprocessed.
- **API:** no External API route.
- **Import:** this is the import path for Вчасно.
- **Grows into:** history by years -> auto sync on.
- **Goals:** [Can we bring in the documents we already have in Вчасно?](../goals/intake.md#can-we-bring-in-the-documents-we-already-have-in-вчасно)
- **Spec:** company-integrations.md (правило 25), vchasno-api.md (сценарии 8-11), vchasno.md.

### Exchange documents with counterparties who use M.E.Doc (ПТАХ)
- **Manually:** "Акаунт компанії" -> "Інтеграції" -> "ПТАХ": create the agent key, install the agent on a company computer, add own organizations with the receiving position and default signer, optional "Лише читання" and auto sync; the card shows agent status ("На зв'язку" / "Немає зв'язку"), licence and last received document; outgoing: own signers first, then the counterparty row with platform "ПТАХ", PDF first, up to 30 attachments of 50 MB; states from "Підготовка XML" to "Підписано отримувачем" / "Відхилено отримувачем"; recall and retry actions; incoming: "Надіслати" to the signer, "Прийняти" (КЕП) or "Відхилити" with a reason.
- **Template:** a template route with a ПТАХ row and own signers.
- **API:** no External API route.
- **Import:** incoming documents arrive on their own while the agent is online; the queues survive a pause, except "Результат невідомий" [result unknown].
- **Grows into:** key and agent -> organizations and signers -> templates for acts and invoices -> read-only mode while another system handles incoming.
- **Goals:** [Our counterparties work in M.E.Doc](../goals/external.md#our-counterparties-work-in-medoc); [Send a document to M.E.Doc and see where it is](../goals/external.md#send-a-document-to-medoc-and-see-where-it-is); [Accept a document that came from M.E.Doc](../goals/external.md#accept-a-document-that-came-from-medoc); [Is the ПТАХ exchange working?](../goals/external.md#is-the-птах-exchange-working)
- **Spec:** ptakh.md, ptakh-settings.md, ptakh-outgoing.md, ptakh-documents.md, ptakh-signing-recall.md, ptakh-agent.md.

### Exchange documents with state bodies through СЕВ ОВВ
- **Manually:** after joining on the Дія portal, "Акаунт компанії" -> "Інтеграції": organization with ЄДРПОУ, "СЕВ ОВВ ID", password and the receiving position; up to three connection points per company, and the same organization or system id cannot be connected twice; a connection can be turned off or deleted, the receiving position changed; a participant of СЕВ ОВВ is found by name or ЄДРПОУ (also in the new-counterparty window); a manual "check now" for incoming.
- **API:** no External API route.
- **Import:** incoming messages are fetched by the background poll and become documents with files and events.
- **Grows into:** one connection -> several organizations -> templates for official correspondence.
- **Goals:** [Send documents to state bodies](../goals/external.md#send-documents-to-state-bodies)
- **Spec:** sev-ovv-api.md (точки подключения, лимит три), sev-ovv.md, company-integrations.md (СЕВ ОВВ).

## Mail intake

### Receive letters into Schrift
- **Manually:** the employee profile tab "Email інтеграції": a Schrift mailbox per position (no mail server needed), or any number of own external mailboxes over IMAP (receive, send or both; sender name; option to delete letters from the mailbox after import); Gmail needs an app password because Google sign-in is not offered; the poll is frequent for active users and rarer for idle ones; "Перевірити нову пошту зараз" checks now; administrators can check the mailboxes of chosen positions.
- **Template:** a document template can be applied when a document is made from a letter.
- **Automation rule:** rules handle a letter as any incoming document once it exists; known senders never go to spam.
- **API:** no External API route to connect or poll a mailbox; received letters are read as objects with `EntityType` 50 (`GET External/Documents`).
- **Import:** the letter and its allowed attachments are saved first, and the original is deleted from the mailbox only afterwards when the option is on; a failing mailbox is retried with growing pauses and shows its error in the profile; encrypted companies are read through the encryption agent.
- **Grows into:** personal mailbox -> mailboxes of all positions loaded from Excel -> shared mailbox of a position for assistants and acting persons -> letters turned into documents by a rule.
- **Goals:** [Can letters come straight into Schrift?](../goals/intake.md#can-letters-come-straight-into-schrift); [Why has a letter not arrived yet?](../goals/intake.md#why-has-a-letter-not-arrived-yet)
- **Spec:** incoming-mail.md (лестница опроса, повторы, удаление после загрузки), email-documents-ui.md (подключение ящика, сценарии 19-22).

### Connect mailboxes for the whole company and handle leavers
- **Manually:** "Акаунт компанії" -> tab "Інтеграція": upload the list of emails from Excel; position card in "Організаційна структура" -> "Email інтеграції" manages any position; "Деактивувати" stops import and sending and keeps the settings, the bin icon disconnects fully; the mailbox of a position is open to its assistants and acting persons.
- **API:** no External API route.
- **Import:** Excel list of mailboxes.
- **Grows into:** one mailbox -> all staff -> clean-up when people leave.
- **Goals:** [Connect mailboxes for all employees at once](../goals/intake.md#connect-mailboxes-for-all-employees-at-once); [My assistant and my acting person need my mailbox](../goals/intake.md#my-assistant-and-my-acting-person-need-my-mailbox); [An employee left: stop their mailbox](../goals/intake.md#an-employee-left-stop-their-mailbox)
- **Spec:** incoming-mail.md (сценарии 3, 10-12, 25), email-documents-ui.md, company-integrations.md (использование email).

### Write, send and reply to a letter from Schrift
- **Manually:** "Створити -> Email" (needs a Schrift or own mailbox and the role "Зовнішні комунікації" to send): recipients "Кому / Копія / Прихована копія", position signature, template choice, drafts, reply, reply all, forward; a letter with only internal recipients stays inside Schrift; the sender address must belong to the position.
- **Template:** letter templates (with versions and languages) preset the type, subject and text.
- **API:** no External API route to create or send a letter; letter templates and types can be read (`External/Templates/EMails`, `External/EMailTypes`).
- **Grows into:** one-off letter -> template -> mailing campaign.
- **Goals:** not in the help
- **Spec:** email-documents.md (создание, отправка, результат доставки), email-documents-ui.md (SCR-EM-COMPOSE), template-emails.md.

### Turn a letter into a document and keep the original
- **Manually:** letter header menu "Створити документ по email" (the letter's data is added to attributes of a chosen template), "Зберегти як файл *.eml", "Показати деталі листа"; a task is created on the basis of the letter, there is no separate "task from a letter".
- **Template:** the chosen document template gives attributes, journal, signers and access.
- **API:** `POST External/Documents` with files for a new document; downloading the eml file is a screen action only.
- **Grows into:** manual registration of every letter -> template -> rule registering letters of known senders.
- **Goals:** [Make a document or a task from a letter](../goals/intake.md#make-a-document-or-a-task-from-a-letter)
- **Spec:** email-documents-ui.md (меню письма, сценарий 18), email-documents.md.

### Keep spam out and block senders
- **Manually:** card button "В спам" [to spam] for a letter from an unknown sender (with the option to block the sender) and "Це не спам" from the actions menu; senders already known as an employee, contact or counterparty are never marked as spam automatically; "Заблоковані відправники" lists blocked addresses and domains with rule type (exact, contains, domain), on/off and history; the threshold of the mail server spam index is set in company integrations; spam disappears from lists, counters, notifications and reports and is cleaned after a retention period.
- **API:** `GET External/SpamRules` (blocked senders), `PUT External/Customers/Settings/MaxSpamRatio` (threshold); no route to add or remove a rule.
- **Grows into:** manual marking -> blocked-sender rules -> tuned threshold.
- **Goals:** [Counterparty letters go to spam](../goals/external.md#counterparty-letters-go-to-spam)
- **Spec:** spam.md (SPAM-AUTO-01, SPAM-RULE-01), email-documents-ui.md (SCR-EM-SPAM-RULES).

### Send a mailing to contacts of counterparties on a schedule
- **Template:** letter template plus mailing rows: which template, from which position, to which contacts (attribute filter), in what period and order, extra addresses; recipient groups reuse the same set.
- **Manually:** mailing rows and recipient groups are kept by an administrator; a contact who unsubscribes (or whose address the mail server disabled) is excluded from all automatic mailings of the company.
- **API:** `GET External/Templates/EMails`, `GET External/TemplateEMailItems` (read only).
- **Grows into:** one-off letter -> template -> campaign by period -> statuses (delivered, clicked, bounced) shown as events on the letters.
- **Goals:** not in the help
- **Spec:** template-emails.md, template-emails-mailing.md, email-documents.md (EM-AUTO-01, EM-UNSUB-01), send-groups.md.

## Integrations, API and import

### Switch on the external API and give a program a key
- **Manually:** "Акаунт компанії" -> "Інтеграції" -> "Використання зовнішніх API" [use of external APIs] (on by default; the card can be switched off and on again); employee profile, tab "Мої посади" -> "Створення API ключа" [create API key]; marks fixed at creation: "Тільки для читання" [read-only] and "Для ШІ" [for AI]; delete the key to stop it. Switching the company option off stops all keys of the company, including those of the encryption and ПТАХ agents.
- **API:** the key works on `https://<company domain>.ostrean.com/api/v1/External/...`; `GET External/Dictionaries/Assignments/Current` shows whom the key acts for.
- **Grows into:** your own key for tests -> a separate position and technical employee for the integration -> a key with only the rights needed (read-only, "Super Admin API", act as the positions of a verified sender).
- **Goals:** [How do we connect our CRM, accounting system or ERP?](../goals/intake.md#how-do-we-connect-our-crm-accounting-system-or-erp); [A key that does not depend on a real person](../goals/intake.md#a-key-that-does-not-depend-on-a-real-person); [Switch off a key we no longer trust](../goals/intake.md#switch-off-a-key-we-no-longer-trust); [The integration must see all company documents](../goals/intake.md#the-integration-must-see-all-company-documents)
- **Spec:** company-integrations.md (доступ по API-ключам, правила 27-30), external-api.md (ключ назначения, отметки ключа).

### Create documents and tasks from another system
- **Manually:** the integration module of the accounting system offers "Відправити документ у Шрифт", status and "Оновити стан документа і відомості про підписання".
- **Template:** upload the files, then create the document from a company template: the template defines journal, mailing, signers and access; without recipients only the creator sees it; files not attached in time are removed.
- **Automation rule:** the usual rules run after creation, as for a manual document.
- **API:** `POST External/Documents`, `External/file-storage` (upload) then `AddFiles`, `GET External/Dictionaries/Templates` (templates the key may use), `POST External/Documents/Tasks`, `PUT External/Documents/{DocumentId}/ExternalKey`, `POST .../ChangeExecutor` (hand the document to a real employee), `POST .../Plans` (signing rows).
- **Import:** files and keys of the other system are kept as external keys.
- **Grows into:** one document per call -> by template with a signing route -> two-way status sync -> hand over to a person.
- **Goals:** [Work with an accounting or another system](../goals/intake.md#work-with-an-accounting-or-another-system); [The integration made a document - hand it to a real employee](../goals/intake.md#the-integration-made-a-document---hand-it-to-a-real-employee); [Match Schrift documents with our own records](../goals/intake.md#match-schrift-documents-with-our-own-records)
- **Spec:** external-api.md (создание документа, ключ назначения), external-api-routes.md (документы, задачи, файлы).

### Read statuses, signatures and changes in your own system
- **API:** `GET External/Documents/{DocumentId}`, `.../Plans` (signing, visa, approval rows and their states), `.../Events`, `.../Files`, change feed `GET External/Documents/Changes` (`NewMaxChangeId`; many changes at once are flagged), `GET External/Documents/ByEvents`; ZIP of the files of documents by `GET External/Documents/Archive`; `Idempotency-Key` header makes a repeated create (document, task, chat, plan row, note, message, files) return the first answer for 24 hours instead of a duplicate - confirm it is available in the customer's version before promising.
- **Import:** poll the change feed every few minutes instead of re-reading everything.
- **Grows into:** polling -> webhooks (next function) -> two-way sync.
- **Goals:** [Show the Schrift status and signatures in our system](../goals/intake.md#show-the-schrift-status-and-signatures-in-our-system)
- **Spec:** external-api.md (получение изменений, повтор с ключом идемпотентности), external-api-routes.md (документы).

### Get told the moment something changes (webhooks)
- **Manually:** profile -> position -> block "API ключі" -> button "Веб-хуки" in the key row: add an address, choose events, pause, resume, test, redeliver a delivery; at most 3 subscriptions per key and 50 per company, disabled ones count; switching company external API off pauses them.
- **API:** `GET External/Webhooks/event-types`, `POST/GET/PATCH/DELETE External/Webhooks/endpoints`, `.../deliveries`, `.../redeliver`, `.../resume`, `.../rotate-secret`, `.../test`.
- **Grows into:** polling the change feed -> webhooks for signing and task events -> redelivery and secret rotation in operation.
- **Goals:** [Tell our system the moment something changes](../goals/intake.md#tell-our-system-the-moment-something-changes)
- **Spec:** webhooks-management.md (лимиты, правило 14), webhooks.md (доставка, повторы), external-api-routes.md (вебхуки).

### Keep directories, structure and employee data in sync
- **Manually:** Excel import of the organization structure ("Імпорт даних з ексель-файлу"); employee by email only (access is given at registration or SSO sign-in).
- **API:** single `POST/PATCH/DELETE External/Dictionaries/{Organizations|Departments|Positions|Employees|Assignments|CustomDictionaries|Tags}`, `PUT .../Employees/{EmployeeId}/Invitation` and `.../Login`, `POST .../Import`; read-only block "Дані з зовнішньої системи" in the employee's own profile (vacation balance, schedule) is filled through the employee record.
- **Import:** structure order: organization, department, position, employee, assignment; batch for the first load and nightly sync.
- **Grows into:** one-time Excel -> nightly sync from the HR system -> employee-visible data from the HR system.
- **Goals:** [Keep counterparties, employees and structure in sync with our system](../goals/intake.md#keep-counterparties-employees-and-structure-in-sync-with-our-system); [Show employees their vacation balance from our HR system](../goals/intake.md#show-employees-their-vacation-balance-from-our-hr-system)
- **Spec:** dictionaries-import.md, external-api-routes.md (справочники), employee-profile.md.

### Put tags, files and links on objects from a program
- **API:** `GET/PUT External/Documents/{DocumentId}/Tags`, `.../Tasks/{TaskId}/Tags`, `POST/PATCH/DELETE External/Dictionaries/Tags`; `POST .../AddFiles`, `PUT/DELETE External/Documents/Files/{FileId}`; `POST .../Links`.
- **Import:** tags created by the import follow the company tag-creation setting.
- **Grows into:** tags by hand -> tags from codes of the other system -> rules reacting to tags.
- **Goals:** [Put tags on documents from our system](../goals/intake.md#put-tags-on-documents-from-our-system)
- **Spec:** external-api-routes.md (теги, файлы, связи), dictionaries-tags.md.

### Maintain automation rules, templates and settings from a program
- **Automation rule:** the rules themselves: read, create (created switched off, without steps), change, copy, delete, plan a pass over documents, switch the automation on and off.
- **Template:** read, create, copy, delete templates and their route rows; create, change and delete attributes and recipient groups.
- **API:** `GET/POST/PATCH/DELETE External/AutoRules...`, `External/AutoRule/...Steps...`, `POST External/AutoRules/PlanProcessing`, `PUT External/AutoRules/AutomatedProcessesWorking`; `External/Templates`, `External/Properties`, `External/SendGroups`, `PUT External/Customers/Settings`; deletes are irreversible and a key "for AI" is refused them until the owner allows irreversible actions in the company integrations page.
- **Grows into:** rules edited in the web app -> rules maintained by a script -> an AI assistant that proposes and applies changes after confirmation.
- **Goals:** [Change automation rules from an integration](../goals/intake.md#change-automation-rules-from-an-integration)
- **Spec:** external-api-routes.md (правила автоматизации - запись, запись настроек, пилот), external-api.md (отметки ключа, необратимые операции), company-integrations.md (ключи для ИИ).

### Stay inside the API limits
- **API:** company limits per minute and per day (separate from the web app, grown by the number of employees), a traffic limit on file routes, an own 30 % share for keys marked "for AI"; HTTP 429 carries `Retry-After`; split big loads into batches.
- **Grows into:** steady polling -> webhooks; batch size tuned to the tariff.
- **Goals:** [Will our integration get blocked?](../goals/intake.md#will-our-integration-get-blocked)
- **Spec:** gateway-limits.md (правила 2-6), external-api.md (сценарий 7).

### Connect your own AI assistant
- **Manually:** profile -> "Мої посади" -> "Створення API ключа" -> tick "Для ШІ" (and "Тільки для читання" if wanted): the AI acts with exactly the rights of that position; the owner can allow irreversible actions per key on the company integrations page; the public skill "schrift-api" gives a terminal AI agent the commands and the error codes.
- **Template:** assignment control, reminders and triage done by the AI use ordinary tasks and notes.
- **API:** every External route above; `X-Act-As-Position-Ids` lets an agent read with the access of the positions of a verified sender (needs the "ActAs" right granted by the owner); in a company with client-side encryption a key "for AI" is refused.
- **Grows into:** read-only assistant -> assistant that prepares tasks -> assistant that changes after confirmation -> a bot answering employees only with what they may see.
- **Goals:** [Can I connect ChatGPT or Claude to Schrift?](../goals/intake.md#can-i-connect-chatgpt-or-claude-to-schrift); [Teach the AI how Schrift works](../goals/intake.md#teach-the-ai-how-schrift-works); [Let the AI check and prepare work for me](../goals/intake.md#let-the-ai-check-and-prepare-work-for-me); [A bot answers an employee only with what that employee sees](../goals/intake.md#a-bot-answers-an-employee-only-with-what-that-employee-sees)
- **Spec:** agent-skill.md, external-api.md (отметки ключа, п. 2-7), company-integrations.md (ключи для ИИ), gateway-limits.md (доля ключа для ИИ).
