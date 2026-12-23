# Functions: Signing, registration and document access

Every path to each function, from the product specification (22.12.2026). How to use: [../functions.md](../functions.md).

## Signing, approval and routes

### Send a document for approval and signing with a route of people
- **Manually:** web app, document form or card, block "Процес підписання" (signing process) - add rows, then "Направити" (send) / "Відкликати" (recall); the mobile app shows the signing task and signs
- **Template:** the signing-process block of a document template is formed in every new document; the owner can still edit it
- **Automation rule:** rule step action adds signature rows (signer by formula, kind, stage, deadline)
- **API:** `GET External/Documents/{DocumentId}/Plans`, `POST External/Documents/{DocumentId}/Plans`, `PATCH`/`DELETE External/Documents/Plans/{PlanItemId}`; `PlanItems[]` in `POST External/Documents` plans the route at creation
- **Import:** no import of a route
- **Grows into:** one-off manual route -> route in a template -> rule table that picks signers -> external system drives the route through the API
- **Goals:** [How do I send a document for approval and signing](../goals/signing.md#how-do-i-send-a-document-for-approval-and-signing) | not in the help: which people may add rows (the spec ties row editing to controlling the document's executor and to the right to change the main file)
- **Spec:** routes (ROUTE-01, ROUTE-02, ROUTE-04, ROUTE-06), routes-ui (ROUTE-UI-03, ROUTE-UI-05), signing (SIGN-01)

### Sequential and parallel signing (stages)
- **Manually:** rows of one stage run in parallel, stages run in order; stage number field, drag handle, "Об'єднати" (merge) / "Розділити тут" (split here)
- **Template:** stage numbers of template rows are copied into the document
- **Automation rule:** the second signer goes into a separate step with the step condition "Підписант" (signer) in state "поставлено" (placed); stage number modes of a rule row: basic, current/next with shift, by signer code, "Захищений" (protected)
- **API:** plan-item `Stage` in `POST`/`PATCH` of plan items; `PUT External/Documents/Plans/{PlanItemId}/Stage` changes the stage of a row
- **Grows into:** manual stage numbers -> stages fixed in a template -> stage control for the whole company
- **Goals:** [Who signs first and who after](../goals/signing.md#who-signs-first-and-who-after---and-who-at-the-same-time)
- **Spec:** routes (ROUTE-03, ROUTE-05), routes-ui (ROUTE-UI-04)

### Choose the kind of mark: signature, approval, visa, confirmation, review
- **Manually:** menu "Додати" (add) in the signing-process block; "Підпис" and "Погодження" are always there, "Віза", "Затвердження", "Рев'ю" appear when the company switches them on
- **Template:** a template row carries any of the kinds that are switched on
- **Automation rule:** the rule row has the same kinds
- **API:** the kind is the row type in plan-item requests; `AffixSigning`/`RejectSigning`, `AffixVisaing`/`RejectVisaing`, `AffixAgreement`/`RejectAgreement`, `AffixApproval`/`RejectApproval` act on the task
- **Grows into:** two basic kinds -> add visa/confirmation/review for larger companies -> rules that demand a kind by situation
- **Goals:** [Which kind of mark do I need](../goals/signing.md#which-kind-of-mark-do-i-need-signature-approval-visa)
- **Spec:** company-settings (switches "Дополнительные типы подписей и рассылки документа", defaults: visa, confirmation and review off, group signing and resolution on), routes-ui (ROUTE-UI-03)

### Add inform / execute / review rows into the same route
- **Manually:** add a row "До відома" (for information), "До виконання" (for execution) or "До розгляду" (for review) in "Процес підписання" or "Розсилка та резолюції"; after registration, later stages of these rows go out by themselves
- **Template:** mailing templates ("Шаблони розсилки") and template rows
- **Automation rule:** rule action adds the row; rule actions also add a task, open or close access, change the executor
- **API:** plan rows of the same endpoints; `POST External/Documents/{DocumentId}/PlansBySendGroup` adds rows from a mailing template; `PUT External/Documents/Plans/{PlanItemId}/LaunchResolution` sends a resolution row
- **Grows into:** a one-off mailing -> a mailing template -> sending on registration by a rule
- **Goals:** [I only want to inform someone](../goals/signing.md#i-only-want-to-inform-someone-or-give-them-a-task-inside-the-same-route)
- **Spec:** routes (ROUTE-13, ROUTE-14, ROUTE-15), routes-autoplan (ROUTE-10), send-groups

### Any one of a group may sign
- **Manually:** tick the alternative-execution mark in the row and pick several positions, a department, an organisation or a recipient group; the first to sign closes the task for the rest
- **Template:** the mark is stored in template rows
- **Automation rule:** the mark is stored in rule actions
- **API:** no External API route of its own (the mark is part of the plan row and of the task)
- **Grows into:** a row for one named person -> a row for a group "whoever is free" -> a recipient group reused in rules
- **Goals:** [Any one of them can sign](../goals/signing.md#any-one-of-them-can-sign---whoever-is-free)
- **Spec:** signing (SIGN-18); not for seals, group or joint signing, Вчасно and ПТАХ exchange

### Ask one more person to sign an existing document
- **Manually:** add a signature, approval, visa or confirmation row to the document card; also works on a signed document in the "additional signatures" part
- **Template:** not applicable
- **Automation rule:** a rule adds the missing row when the condition says so; a signed row stays, a new signer gets a new row
- **API:** `POST External/Documents/{DocumentId}/Plans`
- **Grows into:** manual extra signer -> rule that adds the extra signer by amount or counterparty
- **Goals:** [Ask one more person to sign an existing document](../goals/signing.md#ask-one-more-person-to-sign-an-existing-document)
- **Spec:** routes (ROUTE-01, ROUTE-02 duplicate-signer rule), scenario 1 of routes

### Send the document on by itself (auto-routing)
- **Manually:** toggle "Автонаправлення" (auto-routing) in the signing-process block; only for a draft (project) outside the trash
- **Template:** the auto-routing flag is stored in the template
- **Automation rule:** rule actions "Запустити" -> auto-routing and "Зупинити" (stop)
- **API:** `POST External/Documents/{DocumentId}/LaunchPlan`, `PUT External/Documents/{DocumentId}/StopAutoPlans`
- **Grows into:** a button per document -> flag in a template -> rule that starts it once conditions are met
- **Goals:** [The document should go to the next person by itself](../goals/signing.md#the-document-should-go-to-the-next-person-by-itself)
- **Spec:** routes-autoplan (ROUTE-08, ROUTE-09, ROUTE-10, ROUTE-12), routes-ui (ROUTE-UI-02)

### Send one row or a resolution by hand
- **Manually:** button "Направити" (send) on a row; send-resolution and send-all-items-of-the-resolution actions
- **API:** `PUT External/Documents/Plans/{PlanItemId}/LaunchItem`, `.../LaunchResolution`, `.../LaunchChildResolutions`
- **Grows into:** manual sending -> auto-routing
- **Goals:** not in the help
- **Spec:** routes-autoplan (ROUTE-07), routes (ROUTE-14), routes-ui (ROUTE-UI-06)

### Deadline, auto-recall and priority of a signature
- **Manually:** "Процес підписання" -> "Додаткові налаштування підпису": date/time or days from the actual send, "Відкликати з підписання після завершення терміну", priority; the row shows "Чекає підпису" (waiting for signature) / "Термін минув" (deadline passed) in the feed
- **Template:** deadline of a template row; the company default term comes from company settings ("Срок выполнения для задач подписания", 48 hours unless changed, working time only if the company asks)
- **Automation rule:** deadline in the rule row
- **API:** `DueDate` / `DueDay` of the plan row; `GET api/v1/DueDates/Preview` is a web route, not External
- **Grows into:** one deadline -> company default -> reminders with notification for the signer
- **Goals:** [The signer is late](../goals/signing.md#the-signer-is-late)
- **Spec:** routes (ROUTE-19, ROUTE-04 field list, scenario 22), company-settings

### Create the document and sign it right away
- **Manually:** creation form, button "Створити і підписати" (create and sign)
- **API:** `SelfAffix` in the create-document request path of the web form; External: `POST External/Documents/{DocumentId}/SelfAffixSigning` (also Visaing, Agreement, Approval; not yet in the public API documentation - check it before use)
- **Grows into:** one internal order signed by me -> template with automatic registration
- **Goals:** [Create the document and sign it right away](../goals/signing.md#create-the-document-and-sign-it-right-away)
- **Spec:** creation-form ("Создать и подписать"), signing (SIGN-03)

### Require a mandatory approver and keep the stage order
- **Manually:** rows in "Процес підписання"; company setting "Управління етапністю підписання та правилами автоматизації в документі" keeps the order (off by default); the lock ("замок") on a row fixes its signer
- **Template:** "Жорсткі атрибути шаблонів" (fixed template attributes) and locked rows
- **Automation rule:** protected rows ("Захищений"), rule action "Блокування документа" (document blocking)
- **API:** `IsProtected` of a plan row; `PUT External/Documents/Plans/{PlanItemId}/ViolateSign` is the admin-only cancel of a signature
- **Grows into:** one mandatory row -> locked template -> company-wide stage control
- **Goals:** [Nothing leaves or is signed without a certain person's approval](../goals/signing.md#nothing-leaves-or-is-signed-without-a-certain-persons-approval)
- **Spec:** company-settings (`StrictSendingOrder`), routes (ROUTE-04 protected row), routes-ui (ROUTE-UI-02, "Подписать" waits for its turn)

### Pick signers by department, region, project or amount
- **Automation rule:** signer formula in a rule row: a fixed value, the document owner, a lookup by a shared attribute, or a table; department hierarchy elements; step condition "Сума документа"; step condition "Підписант" (exists / none / all, by kind and state)
- **API:** rules and their tables are readable through the External rule routes; no route builds a signer by formula in one call
- **Grows into:** manual choice -> rule with a formula -> one table instead of dozens of rules
- **Goals:** [Signers should be picked by department, region, project or amount](../goals/signing.md#signers-should-be-picked-by-department-region-project-or-amount)
- **Spec:** automation-rules, automation-rules-conditions, automation-rules-execution-steps

### Counterparty's main contact and our signer added automatically
- **Automation rule:** rule row takes the "Основний" (main) contact of each counterparty of the document's "Сторони" (parties) and one position of our organisation
- **Template:** parties of the template feed the rule
- **API:** `PartyAgents[]` in `POST External/Documents`
- **Grows into:** parties by hand -> parties from a template -> rule that plans both signatures
- **Goals:** [Our signer and the counterparty's signer should be added automatically](../goals/signing.md#our-signer-and-the-counterpartys-signer-should-be-added-automatically)
- **Spec:** automation-rules-execution-steps, routes-ui

### A manual change survives rule recalculation
- **Manually:** edit the row by hand; the rule keeps signer, type, requirement and stage unless the rule or its condition changes
- **Automation rule:** row option "Зберігати раніше запланований підпис" (keep the earlier planned signature); apply a changed rule to existing documents from the card (recalculation window)
- **API:** `POST External/Documents/{DocumentId}/PlanProcessAutoRules`, `PUT External/Documents/{DocumentId}/LaunchAutoRules`, `.../StopAutoRules` (in the API documentation, not in endpoints.md)
- **Grows into:** one rule per document type -> controlled recalculation after a rule change
- **Goals:** [Will rules overwrite what I changed by hand](../goals/signing.md#will-rules-overwrite-what-i-changed-by-hand)
- **Spec:** routes (ROUTE-04, scenario 20), routes-ui (ROUTE-UI-10), automation-rules-execution

### A new person took the position - sign again
- **Manually:** add another row for the same position when the holder has not signed
- **Automation rule:** trigger "Нове штатне призначення на посаду" (new staff appointment) with the checkbox "Додавати, якщо на посаді інший працівник"
- **API:** `POST External/Documents/{DocumentId}/Plans`
- **Grows into:** manual fix -> rule on staff change
- **Goals:** [A new person took the position](../goals/signing.md#a-new-person-took-the-position---must-they-sign-again)
- **Spec:** signing (SIGN-04), routes (ROUTE-02)

### Refuse, recall and cancel a signature
- **Manually:** "Відмовити" (refuse, comment required), "Відкликати" (recall), "Скасувати підпис" (cancel a signature, with confirmation, for users with the right "Особливі права в документах"); a refused row can be sent again
- **API:** `RejectSigning`, `RejectVisaing`, `RejectAgreement`, `RejectApproval` under `External/Documents/Tasks/{TaskId}/`; `WithdrawSigning` etc. under the same prefix (in the API documentation, not in endpoints.md); `PUT External/Documents/Plans/{PlanItemId}/ViolateSign`
- **Grows into:** one refusal with a comment -> auto-routing stops and the owner decides
- **Goals:** [I want to refuse and say what to fix](../goals/signing.md#i-want-to-refuse-and-say-what-to-fix), [pull it back from signing](../goals/signing.md#i-found-a-mistake---pull-it-back-from-signing)
- **Spec:** signing (SIGN-05, SIGN-06, SIGN-07), routes-ui (MSG-RUI-15)

### Change a signed document and what happens to the signatures
- **Manually:** changing a signed file warns first and breaks signatures; "Замінити файли для підписання на PDF" keeps simple signatures; "Порівняти версії" (compare versions); a signer who blocks changes may allow them
- **API:** `PUT External/Documents/{DocumentId}/AllowViolateSign` (in the API documentation, not in endpoints.md)
- **Grows into:** edit after signing -> review stage before the final signing
- **Goals:** [What happens to the signatures if the file changes](../goals/signing.md#what-happens-to-the-signatures-if-the-file-changes), [Change a document after both sides signed](../goals/signing.md#change-a-document-after-both-sides-signed)
- **Spec:** signing (SIGN-08, SIGN-13, scenarios 18, 25), routes (ROUTE-18)

### Agree the text first (review)
- **Manually:** an administrator switches on "Рев'ю"; add a row "Рев'ю"; the review row warns when the version changed after your review
- **Template:** review row in the template
- **Automation rule:** review row in the rule
- **API:** no External API route of its own (row type of the plan)
- **Grows into:** informal chat about the text -> review stage -> locked route
- **Goals:** [Agree the text first](../goals/signing.md#agree-the-text-first-so-that-small-edits-do-not-break-approvals)
- **Spec:** routes (term "Строка ревью"), signing (scenario 26), company-settings (`IsPreApprovalUsed`, off by default)

### Several legal entities - which one signs
- **Manually:** field "Організація" (organisation) in the expanded signature or seal row
- **Template:** the field in the template row
- **Automation rule:** the field in the rule row; changeable only by a super-administrator in linked, alternative, template and rule rows
- **API:** no External API route of its own
- **Grows into:** one entity -> several entities with code checks of keys -> exchange with Вчасно/ПТАХ that requires the organisation
- **Goals:** [We have several legal entities](../goals/signing.md#we-have-several-legal-entities---which-one-signs)
- **Spec:** signing-form (SIGN-UI-05), routes (ROUTE-02a)

### Signature policy of the company
- **Manually:** company settings "Загальні налаштування": "Використовувати тільки КЕП / УЕП" (qualified only), facsimile restrictions, "Підписання документа співробітником, який не обіймає посаду…", stamps ("Штампи")
- **Template:** "Тільки КЕП" and the required signature format in the template row
- **Automation rule:** the same requirements in the rule row
- **API:** `GET External/Customers/Settings` reads the settings
- **Grows into:** facsimile for everybody -> qualified only for chosen rows -> company-wide qualified only
- **Goals:** [Only qualified signatures](../goals/signing.md#only-qualified-signatures-and-the-same-looking-facsimile-for-everybody), [Where does the signature stamp appear](../goals/signing.md#where-does-the-signature-stamp-appear-on-the-pdf)
- **Spec:** company-settings (`UseQESOnly`, `AllowImportQES`, `StrictSendingOrder`), signing (SIGN-12)

## Signing itself

### Sign with a facsimile, a key file, a token or a cloud key
- **Manually:** "Підписати" in the row opens the signing panel: tab for the simple signature (facsimile) or "КЕП / УЕП (Сертифікат)" with file key, hardware token and cloud key (Дія.Підпис, SmartID, Вчасно.КЕП, АЦСК Україна); the key can be saved on the device
- **API:** `POST External/Documents/Tasks/{TaskId}/AffixSigning` (and Visaing, Agreement, Approval) with a ready signature file; the signing itself is computed on the client
- **Import:** a ready signature file can be imported instead (see below)
- **Grows into:** facsimile for internal papers -> qualified signature for contracts -> saved key pair and mass signing
- **Goals:** [Sign with a key file, a token or a cloud key](../goals/signing.md#sign-with-a-key-file-a-token-or-a-cloud-key), [What kinds of signature are there](../goals/signing.md#what-kinds-of-signature-are-there-and-which-has-legal-force)
- **Spec:** signing-form (SIGN-UI-01 - SIGN-UI-05, SIGN-UI-09), signing (SIGN-02, SIGN-12)

### Make my own facsimile
- **Manually:** employee profile "Факсиміле підписи" (generated from a font, drawn or uploaded) or at the moment of signing
- **API:** `GET`/`PUT External/Documents/Positions/{PositionId}/Facsimile` (not yet in the public API documentation - check it before use)
- **Grows into:** one facsimile per position -> company facsimile policy
- **Goals:** [What kinds of signature are there](../goals/signing.md#what-kinds-of-signature-are-there-and-which-has-legal-force)
- **Spec:** signing-facsimile-import (SIGN-UI-07), signing (SIGN-17)

### Import a signature made elsewhere
- **Manually:** company option on, then drag the signature files (.p7s, .xml, .asice) into the document at creation or into "Деталі"
- **API:** `AffixSigning` with the signature file, or a plan row with a nested signature (needs the signing right)
- **Import:** the signature is matched to a position or contact by РНОКПП/ЄДРПОУ
- **Grows into:** one-off import -> a counterparty who signs in another system keeps its signature in the card
- **Goals:** [The counterparty signed in another system](../goals/signing.md#the-counterparty-signed-in-another-system)
- **Spec:** signing-facsimile-import (SIGN-UI-08), signing (SIGN-04)

### Sign without being on the position
- **Manually:** button "sign without being assigned to this position"; needs the company option
- **API:** a plan row with a nested signature (the key needs the right `DocumentSign`)
- **Grows into:** one-off exception -> a standing arrangement of the company
- **Goals:** [We have several legal entities](../goals/signing.md#we-have-several-legal-entities---which-one-signs)
- **Spec:** signing (SIGN-04), signing-facsimile-import

### Seal and "Підпис + Печатка" in one click
- **Manually:** row type "Печатка" (seal) in "Процес підписання"; the saved pair of file keys is one tile; a seal cannot be signed with a cloud key
- **Template:** seal row in the template
- **Automation rule:** seal row in the rule
- **API:** no External API route of its own
- **Grows into:** seal by a named employee -> saved pair -> company seal applied through the service
- **Goals:** [Signature and company seal in one click](../goals/signing.md#signature-and-company-seal-in-one-click)
- **Spec:** signing-form (SIGN-UI-03, saved pair), routes-ui (pseudo-type "Печать")

### Sign many documents at once
- **Manually:** central feed -> "Перевірити наявність документів для підписання" -> tick documents -> "Підписати"; a mass refusal also exists
- **API:** no External API route for the batch (sign each task)
- **Grows into:** one signature -> mass signing with a saved key
- **Goals:** [Sign many documents at once](../goals/signing.md#sign-many-documents-at-once)
- **Spec:** signing-form (SIGN-UI-01, SCR-SIGN-01 mass mode)

### Sign from the phone
- **Manually:** the signer gets an event in the mobile app and signs from the signing task
- **API:** no External API route of its own
- **Goals:** [Sign from the phone in the mobile app](../goals/signing.md#sign-from-the-phone-in-the-mobile-app)
- **Spec:** signing (mobile signing module is part of its code area); the key list of the app is not fixed in the spec

### Prove that a signature is valid and choose its file format
- **Manually:** signer name and icon in the row, "Отримати протокол перевірки підпису"; "Поєднувати підписи" (combine signatures: not / by organisation / whole document) and the format of the signature file in the row ("Необхідний формат підпису")
- **Template:** format and combine mode in the template row
- **Automation rule:** the same in the rule row
- **API:** `GET External/Documents/Plans/HasQES` (in the API documentation, not in endpoints.md) tells whether a participant already has a qualified signature
- **Grows into:** one check -> required format for partners
- **Goals:** [Prove the signature is valid](../goals/signing.md#prove-the-signature-is-valid), [Which signature file will the counterparty be able to open](../goals/signing.md#which-signature-file-will-the-counterparty-be-able-to-open)
- **Spec:** routes (ROUTE-17, ROUTE-20), signing (SIGN-14, SIGN-19, SIGN-UI-06)

## Outside parties

### Get a document signed by a counterparty or by many people
- **Manually:** add the contact's signature row ("Тільки КЕП" optional), a personal guest link for a contact, "Загальний доступ" (public link, paid tariffs), group signing (a child document per signer), joint signing (one document for everybody with the link)
- **Template:** group-signing row and recipient groups in a template
- **Automation rule:** rows for the main contact of each counterparty
- **API:** `POST External/Documents/{DocumentId}/OpenGuestAccess`; plan rows for the signer
- **Import:** the contact's ready signature file
- **Grows into:** one contact by link -> group signing for employees or clients -> signing through an exchange operator
- **Goals:** [Get a document signed by an outside party](../goals/signing.md#get-a-document-signed-by-an-outside-party), [Each employee or client signs their own copy](../goals/signing.md#each-employee-or-client-signs-their-own-copy), [The counterparty must sign with a qualified signature](../goals/signing.md#the-counterparty-must-sign-with-a-qualified-signature)
- **Spec:** signing (SIGN-09, SIGN-16), guest-links, routes (ROUTE-01 joint-signer rules)

### Public signing for people without a company
- **Manually:** public.ostrean.com, "Підписати документ" ("Шрифт.Підпис"): upload files, add signers by e-mail, sign, download the protocol; the draft can be moved into Schrift
- **API:** no External API route (a separate public facade)
- **Grows into:** free one-off signing -> own company in Schrift with the same document
- **Goals:** [I have no company in Schrift, but need signatures](../goals/external.md#i-have-no-company-in-schrift-but-need-signatures)
- **Spec:** public-signing (PUBSIGN-01 - PUBSIGN-21)

## Registration

### Register a signed document (number and date)
- **Manually:** card block "Реєстрація": choose the journal, number and date, "Зареєструвати"; before it, a "reserve number" action keeps a number; registration is possible only after the document is signed
- **Template:** journal and registration mode of the template (auto, other position, owner)
- **Automation rule:** rule action sets registration mode and journal (or a journal formula)
- **API:** `PUT External/Documents/{DocumentId}/Register`, `GET .../GetRegisterNumber`, `.../VerifyRegisterNumber`, `PUT .../ReserveNumber` (in the API documentation, not in endpoints.md); `JournalId` in `POST External/Documents`
- **Import:** no import of numbers
- **Grows into:** owner registers by hand -> clerk with a registration task -> automatic registration after signing
- **Goals:** [Give the document an official number and date](../goals/documents.md#give-the-document-an-official-number-and-date)
- **Spec:** registration (REG-01, REG-04, REG-06), registration-ui

### Choose who registers: owner, another position, automatically
- **Manually:** registration mode in the card block: owner of the document, another position, automatically; the task goes to the chosen position, who can close it, cancel it or refuse it
- **Template:** the template sets the mode when the document is created
- **Automation rule:** rule action sets the mode
- **API:** `PUT External/Documents/{DocumentId}/RegistrationMode`, `POST .../CancelRegistration`, `.../RejectRegistration` (in the API documentation, not in endpoints.md)
- **Grows into:** a clerk -> automatic registration after the last signature (a missing journal stops it and is written to the history)
- **Goals:** [Who registers: me, a clerk, or nobody](../goals/documents.md#who-registers-me-a-clerk-or-nobody)
- **Spec:** registration (REG-02, REG-03, REG-04, REG-05), routes-autoplan (ROUTE-11)

### Undo a registration
- **Manually:** deregistration with a confirmation window; needs the company option "Любая дата и номер регистрации документа"
- **API:** `PUT External/Documents/{DocumentId}/Deregister` (in the API documentation, not in endpoints.md)
- **Goals:** [Undo a wrong registration](../goals/documents.md#undo-a-wrong-registration)
- **Spec:** registration (REG-07), registration-ui

### Registration journals and who may register in them
- **Manually:** the directory of journals; right to register and to view per position
- **API:** `GET External/Dictionaries/Journals`, `PATCH External/Dictionaries/Journals` (`UpdateJournalPositions`), `GET .../JournalPositions`
- **Import:** no import
- **Grows into:** one journal -> journals per direction and per organisation -> access to documents by journal (see access)
- **Goals:** [Set up registration journals](../goals/documents.md#set-up-registration-journals)
- **Spec:** registration (REG-09), access-automation

### Number objects in the company format
- **Manually:** company numbering formulas per kind of object (prefix, suffix); a number is given at creation and a draft number can be reserved
- **API:** the number is in the document answer
- **Goals:** [Number documents in our format](../goals/documents.md#number-documents-in-our-format)
- **Spec:** registration (REG-08, REG-10 number on restoring from the trash)

## Access and document events

### Give a colleague or an outside contact access to a document
- **Manually:** "Відкрити доступ" (open access) in the work-group chip of the card; recipient types: receiver, copy, additional access; silent access gives no notification; a group of contacts or a recipient group can be named
- **Template:** access of a template to recipients on creation
- **Automation rule:** rule actions "Відкрити доступ" and "Закрити доступ"; access also opens by a journal and by the document hierarchy
- **API:** `POST External/Documents/{DocumentId}/OpenAccess`, `.../Tasks/{TaskId}/OpenAccess`, `.../CloseAccess`; `GET External/Documents/{DocumentId}/Accesses`
- **Grows into:** one person by hand -> recipient group in a mailing -> journal or hierarchy gives access to everybody who must see it
- **Goals:** [Give a colleague or an outside contact access](../goals/people.md#give-a-colleague-or-an-outside-contact-access-to-a-document)
- **Spec:** access (rules 5, 6, 7), access-automation, workgroup

### See who has access and switch between viewing and editing
- **Manually:** work-group chip -> participant list; change a participant's right, change the owner
- **API:** `GET External/Documents/{DocumentId}/Accesses`; `PUT .../EditingShared` (in the API documentation, not in endpoints.md)
- **Goals:** [See who has access and switch between view and edit](../goals/people.md#see-who-has-access-and-switch-between-view-and-edit)
- **Spec:** access (rule 17), workgroup

### Take access back or leave a document
- **Manually:** close a participant's access; "Вийти з робочої групи" (leave the work group) for oneself; a journal position or the executor of a draft cannot leave
- **API:** `.../CloseAccess` and `GET .../CanCloseAccess` (in the API documentation, not in endpoints.md)
- **Goals:** [Take back access given by mistake](../goals/people.md#take-back-access-given-by-mistake), [I no longer want to see this document](../goals/people.md#i-no-longer-want-to-see-this-document)
- **Spec:** access (rules 11, 12, 13), workgroup

### Keep a document confidential (access level)
- **Manually:** "Рівень доступу" of the document: secret, confidential, normal; the new level reaches events, tasks and files
- **API:** `PUT External/Documents/{DocumentId}/ChangeAccessLevel` (in the API documentation, not in endpoints.md); `AccessLevel` in `POST External/Documents`
- **Grows into:** one confidential document -> default level by template -> private object that forbids new participants
- **Goals:** [Keep confidential documents among trusted people](../goals/people.md#keep-confidential-documents-among-trusted-people)
- **Spec:** access (rule 16, 5), workgroup

### Share a document by a guest link
- **Manually:** activate a link for a contact or a counterparty in the work group; deactivate it; "Загальний доступ" gives a public link; a new event can send the link by e-mail
- **API:** `POST External/Documents/{DocumentId}/OpenGuestAccess`
- **Grows into:** link for one contact -> public link for a mass contract -> exchange with a partner who uses Schrift
- **Goals:** [Show a document to a colleague or a counterparty](../goals/documents.md#show-a-document-to-a-colleague-or-a-counterparty), [What does the outside person see](../goals/external.md#what-does-the-outside-person-see)
- **Spec:** guest-links (rules 1 - 7), access (rules 18 - 20)

### A department head or auditor sees every document of a journal
- **Manually:** rights of a position in the journal directory
- **Automation rule:** not needed - access opens by the journal
- **API:** `PATCH External/Dictionaries/Journals` (changes access to many documents at once)
- **Goals:** [A clerk or auditor sees every document of a journal](../goals/people.md#a-clerk-or-auditor-sees-every-document-of-a-journal)
- **Spec:** access-automation (rules 1 - 4)

### Favourites and watching a document or a task
- **Manually:** star ("Обране") a document, task, event or file; switch watching on or off to get notices of every action; the author watches by default
- **API:** no External API route (personal marks of the employee)
- **Goals:** not in the help
- **Spec:** favorites-notifications (rules 1 - 6)

### Send a message or a note inside a document
- **Manually:** write in the feed; choose recipients, quote, react, mark important; a message can be made shared with the whole work group; the author edits or deletes a message within the company time limit
- **Template:** a template can send a message by mailing rows
- **Automation rule:** rule action sends a message or notice
- **API:** `POST External/Documents/{DocumentId}/SendMessage`, `.../AddNote`; the same under `Tasks/{TaskId}`
- **Grows into:** a message -> a standard recipient list -> automatic notices
- **Goals:** [Discuss a document right in it](../goals/notifications.md#discuss-a-document-right-in-it-not-in-a-messenger), [Reply, quote, react, forward](../goals/notifications.md#reply-quote-react-forward), [Fix or take back a message I sent](../goals/notifications.md#fix-or-take-back-a-message-i-sent)
- **Spec:** document-events (create, share, delete, reactions), event-screens

### See who got an action and whether they read it
- **Manually:** open the action: recipients, access and read marks; copy the text or a link; a long message goes as a file
- **API:** `GET External/Documents/Events`, `GET External/Documents/Changes`; `PUT .../Events/MarkAsRead` (in the API documentation, not in endpoints.md)
- **Goals:** [Did they read it](../goals/notifications.md#did-they-read-it)
- **Spec:** event-screens, document-events

### Follow what happens to documents from an external system
- **API:** `GET External/Documents/Changes` (change feed) and `External/Webhooks/endpoints` (subscriptions to events)
- **Goals:** [Manage tasks and rules from our own system](../goals/control.md#manage-tasks-and-rules-from-our-own-system) | not in the help for webhooks of signing events
- **Spec:** external-api-routes (change feed, webhooks)
