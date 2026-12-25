# Signing and approval

Goals behind short questions about signatures, approvals and the signing route, with the capabilities that serve them. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Building the route

### "How do I send a document for approval and signing?"
**Goal behind it:** the right people see the document in the right order.
- **"Процес підписання" (signing process)** - rows of approvals and signatures on the document; actions "Направити" (send) and "Відкликати" (recall).
  - How to switch it on: web app, document creation form or document card, block "Процес підписання"; employees who can edit the document.
  - Source: -26, -40
- **Signing task for the signer** - when the document reaches the signer, a task "Підписання" (signing) appears; the signer presses "Підписати" (sign) or "Відмовити" (refuse).
  - Source: -26
- **On the phone** - the signer can sign in the mobile app (iOS, Android), starting from the event; which keys work there: ["Sign from the phone in the mobile app"](#sign-from-the-phone-in-the-mobile-app).
  - Source: -30
- Practice: [P1 Contract approval sheet](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Send a document for approval and signing with a route of people](../functions/signing.md#send-a-document-for-approval-and-signing-with-a-route-of-people)

### "Who signs first and who after - and who at the same time?"
**Goal behind it:** a sequential and parallel route without manual juggling.
- **Stages** - rows in one block run in parallel, blocks run one after another top to bottom; drag handle "⠿", "Об'єднати" (merge), "Розділити тут" (split here), field "Черговість" (order);.
  - How to switch it on: block "Процес підписання" in the creation form or document card.
  - Source: -26, -40
- **Sequential rows from rules** - a rule puts the second signer (for example the director after the lawyer) in a separate step with the condition "Підписант" (signer) in state "поставлено" (placed). Rows of one step appear at once.
  - How to switch it on: directory "Правила автоматизації" (automation rules), step conditions.
  - Source: -48, 717510934
- **Every path (by hand, template, rule, API, import):** [Sequential and parallel signing (stages)](../functions/signing.md#sequential-and-parallel-signing-stages)

### "Which kind of mark do I need: signature, approval, visa?"
**Goal behind it:** each person gives the kind of consent their role needs.
- **"Підпис" (signature)** - the official signature of an authorized person; without a "Підпис" or "Печатка" (seal) a document cannot be registered (incoming documents excepted); the only kinds visible to counterparties.
  - Source: -40, -15
- **"Погодження" (approval)** - a check by responsible people, usually parallel, before the signature; not visible to counterparties.
  - Source: -40
- **"Віза" (visa)** - an internal mark on one aspect (technical terms, figures), not the whole document.
  - Source: -40
- **"Затвердження" (confirmation)** - a manager's decision "ready for signing" / "allowed to execute".
  - Source: -40
- **"Рев'ю" (review)** - see "Agree the text first so that small edits do not break approvals".
- **Which kinds the company uses** - "Додаткові типи підписів документів" (additional signature types): on by default "Підпис", "Погодження", "Групове та спільне підписання" (group and joint signing), "Резолюція" (resolution) - these can be switched off; "Віза", "Затвердження", "Рев'ю" are switched on when needed.
  - How to switch it on: "Акаунт компанії" (company account) -> tab "Загальні налаштування" (general settings); who can open company settings: the owner, an administrator or a custom role with that right.
  - Source: -15, -40
- **Every path (by hand, template, rule, API, import):** [Choose the kind of mark: signature, approval, visa, confirmation, review](../functions/signing.md#choose-the-kind-of-mark-signature-approval-visa-confirmation-review)

### "I only want to inform someone, or give them a task, inside the same route"
**Goal behind it:** one route for signatures, notices and work.
- **Row kinds "До відома" (for information), "До виконання" (for execution), "До розгляду" (for review, result is a management decision)** - work together with signatures, regardless of registration.
  - How to switch it on: add a row of that kind in "Процес підписання".
  - Source: -40, 1012483370, api-glossary
- Practice: [P8 An order that employees acknowledge](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Add inform / execute / review rows into the same route](../functions/signing.md#add-inform--execute--review-rows-into-the-same-route)

### "Any one of them can sign - whoever is free"
**Goal behind it:** the document does not wait for one busy person.
- **"Альтернативне виконання" (alternative execution)** - several positions, a department or a recipient group in one row; one executes, the others' tasks close. "Усі з групи" (everyone in the group) makes a separate row each, "Будь-хто один з групи" (any one) - one alternative row. For visa, approval, confirmation, signature; not for seal or group signing; not for Вчасно and ПТАХ documents.
  - How to switch it on: tick the mark in the route row and pick several executors; also in templates and rule actions.
  - Source: -26
- **Leave or rejoin** - "Вийти з групи" (leave the group; notifications stop), "Повернутися до участі" (rejoin).
  - Source: -26
- **Every path (by hand, template, rule, API, import):** [Any one of a group may sign](../functions/signing.md#any-one-of-a-group-may-sign)

### "Ask one more person to sign an existing document"
**Goal behind it:** add a signer without rebuilding the route.
- **"Додатковий підпис" (additional signature)** - as approval or signature, or visa / confirmation if switched on; Віза, Погодження, Затвердження stay internal, Підпис is visible to counterparties; any employee with access to the document can request it. Also after registration ("Додаткові підписи").
  - How to switch it on: on the document; the menu path is not described in the help.
  - Source: -26, -32
- **No duplicate signers** - one position or contact cannot be in two signature rows of one block; exceptions "Рев'ю", "Печатка"; "До виконання" / "До розгляду" unlimited.
  - Source: -40, -26
- **Every path (by hand, template, rule, API, import):** [Ask one more person to sign an existing document](../functions/signing.md#ask-one-more-person-to-sign-an-existing-document)

### "The document should go to the next person by itself"
**Goal behind it:** no manual forwarding, nothing stuck between stages.
- **"Автонаправлення" (auto-routing)** - after a stage is done the system sends the next one. It stops on "Відкликати", on a refusal, when a row is added to the current stage, when a row failed to send, or when a row's deadline is already past. After signing or sending, the system offers to switch it on; the offer can be declined for good.
  - How to switch it on: toggle in block "Процес підписання", or accept the offer; turning it off asks "Скасувати заплановані задачі підписання?". Who can: the document owner or whoever may assign tasks to the owner.
  - Source: -40, -26, -37
- **From a rule** - rule action "Запустити" -> "Автонаправлення"; works once per rule, so a person who refused does not get it again.
  - How to switch it on: directory "Правила автоматизації".
  - Source: 899539613
- **Every path (by hand, template, rule, API, import):** [Send the document on by itself (auto-routing)](../functions/signing.md#send-the-document-on-by-itself-auto-routing)

### "The signer is late"
**Goal behind it:** signatures come on time.
- **Deadline per signature** - date/time or days from the actual send, fractions allowed (0.2 = 5 hours); the company default comes from the company account.
  - How to switch it on: "Процес підписання" -> "Додаткові налаштування підпису" (additional signature settings); the document owner and those with the right to change it.
  - Source: -26, -24, -15
- **Auto-recall** - checkbox "Відкликати з підписання після завершення терміну" (recall from signing after the deadline).
  - Source: -26
- **High priority** for the signing task - same settings.
  - Source: -26, -24
- **Feed labels** "Чекає підпису" (waiting for signature) and "Термін минув" (deadline passed).
  - Source: --
- **The deadline alone notifies nobody** - reaching a deadline sends no notification or push in Schrift (the help says the executor is notified - the product does not do it). A notification comes at the moment of a reminder ("нагадування") marked to notify, for the people added to it. The deadline still matters: the task appears in "На сьогодні" (for today), in the morning e-mail "Контрольні задачі на сьогодні" for those who turned it on, and is marked "Прострочена" (overdue) once it passes. So: a signing deadline on each row (or in the template) for control, plus a reminder with notification when the signer must be nudged at a set time.
  - Correction (22.12.2026): the help statement "надсилає автоматичне сповіщення Виконавцю" (-41) is outdated.
- **A nudge to the signer** - there is no separate built-in recurring mailing to signers. Send the signer a message in the document: it reaches them as a new event; a mobile push and an e-mail while it is unread come as the signer's own settings allow (push may be off, e-mail every 1 or 4 hours or off - [Too many or too few notifications](notifications.md#too-many-or-too-few-notifications)), so do not promise a channel or a time. The daily email about today's tasks counts every overdue task too - the only built-in repeat after the deadline; offer it, do not drop it. It goes only to someone active in the company within the last day (details: [Staying on top](control.md#staying-on-top-today-reminders-boards)).
  - How to switch it on: document, write a message to the signer.
- **Every path (by hand, template, rule, API, import):** [Deadline, auto-recall and priority of a signature](../functions/signing.md#deadline-auto-recall-and-priority-of-a-signature)

### "Create the document and sign it right away"
**Goal behind it:** an internal order only I sign, done in one step.
- **"Створити і підписати" (create and sign)** - opens signing at once; afterwards the document is registered in the chosen journal and distributed if planned. Available only when your own signature is planned; with only your signature and automatic registration the work is finished at once.
  - How to switch it on: document creation form.
  - Source: -40
- **A document without files** - the document card (PDF) is signed; subject, description and specifications are signed content, so changing them later breaks signatures (warned before saving).
  - Source: -40
- **Every path (by hand, template, rule, API, import):** [Create and sign in one step](../functions/documents.md#create-and-sign-in-one-step); [Create the document and sign it right away](../functions/signing.md#create-the-document-and-sign-it-right-away)

### "Call the route from our own system"
**Goal behind it:** an external system plans, launches and completes approvals.
- **External API** - add, change, list and delete route rows, launch auto-routing, sign or refuse tasks, close execution, follow progress through the change feed.
  - How to switch it on: external API option plus an API key; details in the API articles.
  - Source: api-concepts, api-operations, api-scenarios, api-glossary

## Route by rules and company policy

### "Nothing leaves or is signed without a certain person's approval"
**Goal behind it:** a mandatory approver on the document route.
- Close goal: users must not switch off the rules in a document - [control.md](control.md#nobody-switches-off-the-rules-in-a-document).
- **Mandatory stage in the signing route** - types "Підпис", "Погодження", "Віза", "Затвердження"; "Рев'ю" appears only if an admin enables "Додаткові типи підписів" (additional signature types) in company general settings.
  - How to switch it on: document creation form / "Процес підписання"; registration is possible only after the required signatures (incoming documents excepted).
  - Source: -40
- **Stage control** - the system refuses manual sending to a later stage until earlier stages are signed; sending to an earlier stage cancels active later tasks; automation cannot add rows before stages that already have signatures.
  - How to switch it on: company setting "Управління етапністю підписання та правилами автоматизації в документі" (off by default); exceptions need the right "Особливі права в документах".
  - Source: -15, -26
- **Lock ("замок") on required signatures** - in a template or rule the signer rows can be locked so users cannot remove them without the right; the row's participants, kind and signature requirements are fixed, while subject, comment, deadline, priority and stage number can change.
  - How to switch it on: template "Жорсткі атрибути шаблонів" (fixed template attributes), or the lock in the signature row for users with the right ("Особливі права в документах", by default the owner and the administrator).
  - Source: -20, -37, 899539613
- **Rule action "Блокування документа"** - restricts changes until conditions are met; also a rule can forbid work with counterparties not validated (for example the director's signature waits until the counterparty is "Валідований").
  - How to switch it on: directory "Правила автоматизації" (automation rules), rule with trigger, condition, action; rules are created by the owner, an administrator or a custom role with that right.
  - Source: -48, 899539613, -47, 335545140
- Not described in the help: one single "approval before sending outside" switch; the above are the building blocks.
- **Every path (by hand, template, rule, API, import):** [Require a mandatory approver and keep the stage order](../functions/signing.md#require-a-mandatory-approver-and-keep-the-stage-order)

### "Every contract of this type should get the same route"
**Goal behind it:** nobody builds the route by hand.
- **Route in the template** - block "Процес підписання" in the template is formed in every new document; the owner can still edit it; the block can be hidden in the creation form.
  - How to switch it on: directory "Шаблони документів" (document templates).
  - Source: -20, -26
- **Automation rules** - rules run top to bottom, steps with conditions and "Наступний крок" (next step), actions add signature rows, mailing, access, owner change.
  - How to switch it on: directory "Правила автоматизації"; the owner, an administrator or a custom role with that right.
  - Source: 717510934, -48, schrift
- Practice: [P1 Contract approval sheet](../best-practices.md#contract-work)

### "Signers should be picked by department, region, project or amount"
**Goal behind it:** the right lawyer or budget owner is added without naming people.
- **Signer formulas** - a fixed value, a system value (the document owner), a lookup by an attribute shared by the person and the document (a lawyer for the counterparty's region), or a table (project -> department head); tables can be edited without access to rules.
  - How to switch it on: action of a rule step.
  - Source: 717510934
- **Department hierarchy and functional manager** - formula elements "З ієрархією вниз" / "З ієрархією вгору" (department with children / chain of superiors) and "Посада.Посада Функц. керівника" (a leave request goes to the functional manager).
  - Source: 899539613
- **Amount threshold** - a step condition on "Сума документа" adds the budget owner above a sum; the route is cleaned if the amount falls below it (purchase contract case).
  - Source: 335545140
- **Rule by signatures already given** - step condition "Підписант": є / немає / усі (exists / none / all) by kind, state (поставлено, відмова, недійсний, не поставлено) and signer properties.
  - Source: 717510934
- Practice: [P11 Approval above an amount threshold](../best-practices.md#procurement), [P21 Vacation and business-trip requests](../best-practices.md#hr-documents-absences-and-personal-files)
- **Every path (by hand, template, rule, API, import):** [Pick signers by department, region, project or amount](../functions/signing.md#pick-signers-by-department-region-project-or-amount)

### "Our signer and the counterparty's signer should be added automatically"
**Goal behind it:** the document goes straight to the right person on each side.
- **Counterparty's main contact** - a rule plans the signature of the "Основний" (main) contact of each counterparty in "Сторони" (parties), a row per counterparty; the main contact is set in the counterparty card.
  - Source: 899539613
- **One contact by a condition, not only the main one** - the formula "Усі контакти за заданими умовами" (all contacts by conditions) with the counterparty of the document and, for example, an email. It plans a signature for every contact found, so several contacts get several requests; "Лише один результат" (only one result) leaves one for the whole document, not one per counterparty: the "Основний" (main) contact if it meets the conditions, otherwise the first by name. With several counterparties in one document use the main contact of each (the point above). Tell the person whom the system will pick when nobody is marked as main, and offer to mark one.
  - Before switching it on, find the counterparties with no suitable contact: their documents get no signature row for the counterparty while the other actions of the rule go on. By default this is an error in the rule journal, but only when no counterparty of the document has a suitable contact; with "Пропускати дію, якщо отримувача не знайдено" (skip the action if no recipient is found) there is no error either.
  - "Фільтр значень" (value filter) limits only whom a person may choose by hand, not whom the rule puts in.
- **Our organisation's signer** - a rule adds one position of our organisation from "Сторони" ("Лише один результат", only one result).
  - Source: 899539613
- **Every path (by hand, template, rule, API, import):** [Rule action: add a signer or approver (visa, agreement, approval, signing)](../functions/control.md#rule-action-add-a-signer-or-approver-visa-agreement-approval-signing); [Counterparty's main contact and our signer added automatically](../functions/signing.md#counterpartys-main-contact-and-our-signer-added-automatically)

### "Will rules overwrite what I changed by hand?"
**Goal behind it:** manual corrections and given signatures survive rule updates.
- **Manual changes kept** - signer, type, КЕП requirement, stage stay unless the rule or its condition changes; manually added rows are untouched; with stage control on, only the signer can change. A signed row stays, and a new row is added for a new required signer.
  - Source: 827971532
- **No duplicate rows** - a manually added signer is matched to the rule's row; rule option "Зберігати раніше запланований підпис" (keep the earlier planned signature).
  - Source: 827971532, 717510934
- **Stage number modes in rules** - basic, current/next with shift, by signer code (ЄДРПОУ/РНОКПП), "Захищений" (protected).
  - Source: 827971532
- **Every path (by hand, template, rule, API, import):** [A manual change survives rule recalculation](../functions/signing.md#a-manual-change-survives-rule-recalculation)

### "A new person took the position - must they sign again?"
**Goal behind it:** documents signed by the previous holder get the new holder's signature.
- **Another row for the same position** - can be added when earlier rows are signed and the current holder has not signed; in group signing a child document is created; not for seals, ПТАХ, intercompany.
  - How to switch it on: add the row by hand, or rule trigger "Нове штатне призначення на посаду" (new staff appointment) with checkbox "Додавати, якщо на посаді інший працівник".
  - Source: -26, 717510934, -40
- Practice: [P9 Staff change](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [A new person took the position - sign again](../functions/signing.md#a-new-person-took-the-position---sign-again)

### "Only qualified signatures, and the same-looking facsimile for everybody"
**Goal behind it:** a company-wide signature policy.
- **"Використовувати тільки КЕП / УЕП"** (only qualified signatures) - facsimile unavailable for employees and counterparties.
  - How to switch it on: "Загальні налаштування" -> block "Обмеження для підписів і факсиміле"; who can open company settings: the owner, an administrator or a custom role with that right.
  - Source: -15
- **"Факсиміле лише з літер одним шрифтом"** (facsimile only as letters in one font) - with "Шрифт підпису" (signature font); employees cannot draw or upload; applies at their next login; not for external guest signers.
  - Source: -15
- **"Тільки КЕП" per row** - see "The counterparty must sign with a qualified signature".
- **Every path (by hand, template, rule, API, import):** [Signature policy of the company](../functions/signing.md#signature-policy-of-the-company)

## Signing itself

### "Sign from the phone in the mobile app"
**Goal behind it:** sign a document when no computer is at hand.
- **Signing in the mobile app** (iOS, Android) - when a document is sent for signing, the signer gets an event; from that event row they go to the signing task or the document and sign it in the app.
  - How to switch it on: install the app, log in with the account login and password.
  - Source: -30
- **Keys in the app** - the mobile app signs with keys of Ukrainian and European issuers (providers); a file key is copied to the phone. The help's mobile app article does not list the keys, so before promising one particular key on the phone, suggest a test on a non-urgent document first.
  - Source: -30, product owner, 17.12.2026
- **Not the same as a cloud key on the phone** - with a cloud key (["Sign with a key file, a token or a cloud key"](#sign-with-a-key-file-a-token-or-a-cloud-key)) the document is signed in the signing window of the web app, and the phone only confirms it in the provider's app by the QR code. What the web app can do is not a promise for the mobile app: say that this is web-app signing, not the mobile app.
  - Source: -23
- **Every path (by hand, template, rule, API, import):** [Sign from the phone](../functions/signing.md#sign-from-the-phone)

### "What kinds of signature are there and which has legal force?"
**Goal behind it:** choose a signature that fits the document.
- **"Електронний підпис системи Шрифт" (facsimile, simple)** - the look of a handwritten signature: generated from a font (including "Рутенія"), drawn or uploaded; for quick internal signing and approval.
  - How to switch it on: employee profile, "Факсиміле підписи", or at the moment of signing; a referent with the role signs for the position holder but cannot change the look.
  - Source: -40, -12, -23
- **КЕП / УЕП** (qualified / advanced signature) - based on a qualified certificate; a "позначка часу" (time stamp) is added automatically, so the signature stays provable after the certificate expires or is revoked.
  - How to switch it on: "Тільки КЕП" (КЕП only) in the route row.
  - Source: -23, -40
- Asked "is it valid in court?" or "do we need a seal?": say what Schrift puts on the document and leave the conclusion to the company's lawyer ("Safety rules" in `SKILL.md`).
- Every kind is an electronic signature, the facsimile included; the higher levels - "удосконалена" (advanced) and "кваліфікована" (qualified) - belong to a signature based on a qualified certificate. So a facsimile fits internal approvals, and a document that needs a higher level is signed with a key. Source: product owner, 17.12.2026.
- **Every path (by hand, template, rule, API, import):** [Sign with a facsimile, a key file, a token or a cloud key](../functions/signing.md#sign-with-a-facsimile-a-key-file-a-token-or-a-cloud-key); [Make my own facsimile](../functions/signing.md#make-my-own-facsimile)

### "Sign with a key file, a token or a cloud key"
**Goal behind it:** sign with whatever key the person has, without installing programs.
- These are the web app's ways; for the mobile app see ["Sign from the phone in the mobile app"](#sign-from-the-phone-in-the-mobile-app) - do not promise them there.
- **In the browser** - computed locally; keys and passwords never go to Schrift servers; the key stays read until page refresh.
  - Source: -23
- **File key** (.dat, .jks, .pk8, .zs2) - signing window -> "КЕП/УЕП (сертифікат)" -> tab "Файловий ключ" -> key, issuer, password, "Зчитати ключ" (read key), "Підписати".
  - Source: -23
- **Save the key on this device** - flag "Зберегти ключ на цьому пристрої (браузері)"; list "Ключі, збережені на пристрої"; delete with the bin icon.
  - Source: -23, -24
- **Cloud keys** - four Ukrainian providers: "Дія.Підпис", "SmartID (ПриватБанк)", "Вчасно.КЕП", "АЦСК Україна"; European providers are being connected. In the signing window of the web app: tab "Хмарний ключ", scan the QR code in the provider's app. A cloud key gives a qualified signature. There is no ban on several signed files in one document, on enveloped formats or on ASiC containers; an issuer may still not support a particular format. No XAdES. Дія.Підпис is free in the "Дія" app (needs an ID card or a foreign passport). The help's older line "SmartID and Вчасно.КЕП - for 2+ files only CAdES detached" is outdated.
  - Source: -23, -24, product owner, 17.12.2026
  - Correction (22.12.2026): the help statement "no ban on several signed files in one document, on enveloped formats or on ASiC containers" (-23) is outdated for "АЦСК Україна": the web app signs with it one document at a time, only detached CAdES without an ASiC container, not in mass signing, not at a second stage and not for Вчасно documents - the form blocks "Підписати" until the mode or the provider is changed. A cloud key also cannot sign a seal ("Печатка") row.
- **USB token / smart card** - tab "Апаратний носій" (hardware), UA mode: a one-time web library extension, PIN, "Зчитати ключ".
  - Source: -23, -24
- **European token / ID card** - "Апаратний носій" -> menu "..." -> "EU", through the Fortify program installed on the computer.
  - Source: -23, -36
- **Every path (by hand, template, rule, API, import):** [Sign with a facsimile, a key file, a token or a cloud key](../functions/signing.md#sign-with-a-facsimile-a-key-file-a-token-or-a-cloud-key)

### "Signature and company seal in one click"
**Goal behind it:** fewer clicks for the director.
- **"Підпис + Печатка"** - two file keys applied at once; the pair is saved on the device and chosen by one tile.
  - How to switch it on: the system offers to save the pair during the first combined signing.
  - Source: -23
- **"Печатка" (seal) row** - an electronic seal on a qualified certificate; can be the only mark without a person's signature; name the employee who applies it.
  - How to switch it on: row type "Печатка" in "Процес підписання".
  - Source: -40, -24
- **Every path (by hand, template, rule, API, import):** [Seal and "Підпис + Печатка" in one click](../functions/signing.md#seal-and-підпис--печатка-in-one-click)

### "Sign many documents at once"
**Goal behind it:** a stack of documents signed in one go.
- **"Масове підписання" (mass signing)** - this is the answer to "one button to sign everything": yes, for the documents the person has read. Central feed -> "Перевірити наявність документів для підписання" -> tick documents -> "Підписати"; works with a saved key pair. The documents are signed independently: an error on one does not stop the others, so afterwards look at which ones were not signed and repeat only those (24.12.2026, checked against the product). Remind the person to read the documents first.
  - Source: -26, -23
- **Every path (by hand, template, rule, API, import):** [Sign several documents from the list](../functions/documents.md#sign-several-documents-from-the-list); [Sign many documents at once](../functions/signing.md#sign-many-documents-at-once)

### "We have several legal entities - which one signs?"
**Goal behind it:** the signature is made for the right company.
- **Field "Організація" (organisation)** in the signature or seal row - by default the organisation of the signer's position; required for Вчасно and ПТАХ; red "Оберіть організацію" if unresolved; changeable only by a super-administrator in rows linked to an integration, alternative rows, templates and rules.
  - How to switch it on: expand the signature row.
  - Source: -23, 1012483370
- **Key checks** - the ЄДРПОУ of an organisation key is checked against the chosen organisation; a personal КЕП is accepted if its РНОКПП matches the employee's code; the first successful signing fills a missing code, a mismatch gives a warning; an administrator fixes wrong codes.
  - Source: -23
- **Signing without being on the position** - option "Підписання документа співробітником, який не обіймає посаду, від якої очікується підписання документа" lets an authorised person sign with the company key (not with a personal key).
  - How to switch it on: "Загальні налаштування".
  - Source: -23, -15
- **Every path (by hand, template, rule, API, import):** [Several legal entities - which one signs](../functions/signing.md#several-legal-entities---which-one-signs); [Sign without being on the position](../functions/signing.md#sign-without-being-on-the-position)

## Counterparties and many signers

### "Get a document signed by an outside party"
**Goal behind it:** the counterparty is not in Schrift.
- **Counterparty contact as a signer** - add the contact's signature in the creation form or "Деталі" -> "Процес підписання"; settings: any signature or only КЕП, wait term, auto-recall; import of an already made signature if the contact refuses to sign in Schrift.
  - How to switch it on: web app, signing process of the document.
  - Source: -32
- **Personal guest link for a contact** - the contact opens the document by link without an account. **The contact has an email:** the link comes by email and the first visit needs no code, neither to read nor to sign; a code from an email is asked only later, when the link is opened from another device. **The contact has no email:** you pass the link yourself, any way you like (an employee with the role "Зовнішні комунікації" can copy it); anyone who has it can read the document until the first email verification, and to sign or write the person confirms an email with a 6-digit code.
  - How to switch it on: add the contact to the document; the link comes with it. Giving out links needs the role "Зовнішні комунікації": tell a person who may not have it to ask the administrator.
  - Source: -29, -32
- **"Загальний доступ" (public link)** - one link for publishing or for a group of contacts: anyone who has it can read the document until the link is deactivated. Paid tariffs only. In a group chat or after forwarding, strangers open it too and can sign where signing by the link is offered: say this whenever you name this way, and when it matters who signs, recommend a personal guest link for each person.
  - How to switch it on: document -> "Загальний доступ" -> "Усі, хто має посилання".
  - Source: -29
- **"Шрифт.Підпис"** - free service, no company or account needed: upload files, sign with КЕП/УЕП, add signers by email, check the signature protocol.
  - How to switch it on: public.ostrean.com, "Підписати документ".
  - Source: -443962181
- **Intercompany / external communications** - enable the organization function and role "Зовнішні комунікації"; the counterparty may continue in Schrift ("Продовжити у Шрифт").
  - How to switch it on: org setting plus role.
  - Source: intercompany
- Also exchange channels with Вчасно, ПТАХ, СЕВ ОВВ (see accounting goal).
- **Every path (by hand, template, rule, API, import):** [Get a document signed by a counterparty or by many people](../functions/signing.md#get-a-document-signed-by-a-counterparty-or-by-many-people)

### "The counterparty must sign with a qualified signature"
**Goal behind it:** a legally strong signature from the other side.
- **"Тільки КЕП" (КЕП only)** for the row - otherwise a guest may sign with КЕП or a Schrift facsimile.
  - How to switch it on: "Додаткові налаштування підпису" before sending.
  - Source: -32, -13, -40, 335545140
- **"Необхідний формат підпису" (required signature format)** - key type "КЕП чи УЕП" (default) or "Тільки КЕП"; algorithms RSA, ECDSA; container "З контейнером або без" (default), "Без контейнера", "Тільки контейнер ASIC-E"; flag "Тільки вибраний формат". A non-matching signature cannot be placed.
  - How to switch it on: route row of the document, template or automation rule; the document owner or an administrator.
  - Source: -23
- **Every path (by hand, template, rule, API, import):** [Get a document signed by a counterparty or by many people](../functions/signing.md#get-a-document-signed-by-a-counterparty-or-by-many-people)

### "The counterparty signed in another system"
**Goal behind it:** keep the signature made elsewhere with the document.
- **Import of ready КЕП** (.p7s, .xml, .asice) - matched to a position or contact by РНОКПП/ЄДРПОУ and checked like native ones. Load the files first, then the signatures; the signature file name contains the signed file name ("Договір.pdf.p7s"); PAdES import is limited.
  - How to switch it on: the option in "Загальні налаштування", then drag the signature files into the document on creation or into "Деталі".
  - Source: -23, -32, -36, -40, -24, -15
- **Every path (by hand, template, rule, API, import):** [Import a signature made elsewhere](../functions/signing.md#import-a-signature-made-elsewhere)

### "Sign with a European partner"
**Goal behind it:** a signature valid across the border.
- **Ukrainian and European КЕП** (ECDSA or RSA) - send for signing with КЕП expected; our side chooses ECDSA when signing. A Ukrainian КЕП with an international certificate (Дія.Підпис) works in both; the Ukrainian DSTU algorithm is not used in the EU.
  - Source: -36, -24, schrift
- **Check** - in Schrift, or on czo.gov.ua/verify-eu and the European Commission DSS validator.
  - Source: -36

### "Each employee or client signs their own copy"
**Goal behind it:** one standard document (NDA, safety instruction, service contract) signed by many people separately.
- **"Групове підписання" (group signing)** - a child document per signer; ordinary signatures already on the parent are copied into each child (the director signs once); participants: positions, departments, organisations, recipient groups or "Загальний доступ"; signers can be added after the start; each participant sees only their own document.
  - How to switch it on: row type "Групове підписання" (needs "Групове та спільне підписання" in company settings).
  - Source: -40, -32, -26, -24
- **"Спільне підписання" (joint signing)** - everyone who follows the link and identifies signs the same document; no child documents; one group or joint row per document.
  - Source: -40
- **Acknowledgement signature** - either additional signatures (everyone sees everyone) or group signing (each sees only their own).
  - Source: -28
- Practice: [P8 An order that employees acknowledge](../best-practices.md#hr-documents)
- **Every path (by hand, template, rule, API, import):** [Get a document signed by a counterparty or by many people](../functions/signing.md#get-a-document-signed-by-a-counterparty-or-by-many-people)

### "Send for signing through Вчасно"
**Goal behind it:** the counterparty signs in Вчасно, the document stays in Schrift.
- **Row with platform "Вчасно"** - sent by auto-routing or by "Надіслати у Вчасно" (document menu) / "Надіслати" (row).
  - Source: 1012483370
- **Requirements** - one participant per stage, one counterparty participant, one signed file, only КЕП in CAdES detached; the full list is in the article.
  - Source: 1012483370
- **Correct or withdraw** - changing the main file or the Вчасно signers before any signature recalls the document automatically; "Відкликати з Вчасно" (recall) or "Відв'язати від Вчасно" (unlink); the counterparty's rejection comment arrives as an event.
  - Source: 1012483370
- **Internal approvals on an incoming Вчасно document** - can be added; they do not affect Вчасно.
  - Source: 1012483370

## Changes, refusals and recall

### "I want to refuse and say what to fix"
**Goal behind it:** the team sees the reason and the document goes back.
- **"Відмовити" (refuse)** - a comment is required and visible in "План підписів" to all with access; auto-routing stops. Not final (unlike "Відхилення", rejection of the document); the owner can send it to the same person again, with history kept.
  - Source: -26
- **Every path (by hand, template, rule, API, import):** [Refuse, recall and cancel a signature](../functions/signing.md#refuse-recall-and-cancel-a-signature)

### "I found a mistake - pull it back from signing"
**Goal behind it:** stop signing before anyone signs a wrong version.
- **"Відкликати" (recall)** - the initiator recalls the document at any moment before it is signed.
  - Source: -26
- **Change the signer or requirement** - a planned row can change its type (unless added by a rule); the signer can be replaced even while the signature is awaited.
  - Source: -40
- **"Скасувати підпис" (cancel a signature)** - the row returns to "Не надіслано"; recorded in events. Needs the right "Особливі права в документах" and being the owner or able to assign tasks to the owner; a signer cannot cancel their own; not for counterparty rows, Вчасно rows, public signing.
  - Source: -26
- **Every path (by hand, template, rule, API, import):** [Refuse, recall and cancel a signature](../functions/signing.md#refuse-recall-and-cancel-a-signature)

### "What happens to the signatures if the file changes?"
**Goal behind it:** know before an edit breaks signatures.
- **Signatures become invalid** when signed files change; the system warns before saving.
  - Source: -26, -37, -1
- **"Замінити файли для підписання на PDF"** (replace files for signing with PDF) - simple signatures and approvals stay valid, only КЕП break. Not in companies with encryption, incoming documents, or documents sent to Вчасно, ПТАХ.
  - How to switch it on: document menu; employees who can change the document.
  - Source: -1, -26
- **Compare versions** - "Порівняти версії" in the signature row shows added and deleted text against the signed version, with authors.
  - Source: -1
- **Date** - the document takes effect from the date in the signed file, not from the signature date.
  - Source: -26
- Practice: [P3 Changing a contract after it is signed](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Change a signed document and what happens to the signatures](../functions/signing.md#change-a-signed-document-and-what-happens-to-the-signatures)

### "Agree the text first so that small edits do not break approvals"
**Goal behind it:** final signing without disputes.
- **"Рев'ю" (preliminary approval)** - the help's product overview calls it "Стадія передпогодження"; a separate first stage; new file versions do not invalidate review marks; the row shows a mark if the version changed after your review, with a compare button.
  - How to switch it on: an administrator enables "Рев'ю" in "Загальні налаштування"; then add a row "Рев'ю".
  - Source: -40, -1
- **Every path (by hand, template, rule, API, import):** [Agree the text first (review)](../functions/signing.md#agree-the-text-first-review)

### "Change a document after both sides signed"
**Goal behind it:** fix a signed contract properly.
- **Return to change** - possible with consent of all counterparties who signed.
  - Source: -24, -37
- Practice: [P3 Changing a contract after it is signed](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Change a signed document and what happens to the signatures](../functions/signing.md#change-a-signed-document-and-what-happens-to-the-signatures)

## Proving and showing a signature

### "Prove the signature is valid"
**Goal behind it:** evidence for a court, auditor or bank.
- **Signature details** - signer name and КЕП icon next to the date; hover shows owner, РНОКПП, organisation, issuer, validity, format.
  - Source: -23, -443962181
- **"Отримати протокол перевірки підпису"** (get signature verification protocol) - a PDF with the result, files, signers, certificate check.
  - How to switch it on: signed row, button with a check mark.
  - Source: -23, -443962181
- **Independent check** - download the signature file or the document archive and check on ID.GOV.UA; any user can download signatures.
  - Source: -23, -36
- **Every path (by hand, template, rule, API, import):** [Prove that a signature is valid and choose its file format](../functions/signing.md#prove-that-a-signature-is-valid-and-choose-its-file-format)

### "Which signature file will the counterparty be able to open?"
**Goal behind it:** a format any viewer opens.
- **Formats** - ASIC-E (.asice), CAdES detached and enveloped (.p7s), XAdES (.xml), PAdES (.pdf, opens in any PDF reader).
  - Source: -23
- **"Поєднувати підписи"** (combine signatures) - "Не поєднувати", "У межах організації" (by ЄДРПОУ), "По всьому документу"; same format only, not XAdES.
  - How to switch it on: route row of the document, template or rule.
  - Source: -23
- **Every path (by hand, template, rule, API, import):** [Prove that a signature is valid and choose its file format](../functions/signing.md#prove-that-a-signature-is-valid-and-choose-its-file-format)

### "Where does the signature stamp appear on the PDF?"
**Goal behind it:** a tidy printed or downloaded document.
- **Stamp in the preview** for "Підпис" (КЕП and facsimile) - a checkbox hides it, drag to move.
  - Source: -26, -24
- **"Штампи" (stamps)** - per group "Підписи", "Печатки" (count, first/last/every page) and "QR-код"; applies to view, "PDF зі штампами", print, archives and guests.
  - How to switch it on: "Загальні налаштування" -> "Штампи"; users with the right to change company settings.
  - Source: -15
- **Every path (by hand, template, rule, API, import):** [Place signature, seal and QR stamps on the PDF](../functions/documents.md#place-signature-seal-and-qr-stamps-on-the-pdf); [Signature policy of the company](../functions/signing.md#signature-policy-of-the-company)
