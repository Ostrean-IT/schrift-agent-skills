# Counterparties, outside parties and exchange

Goals about people and companies outside your Schrift company: who may talk to them, the counterparty directory, documents for people without Schrift, partner companies in Schrift, and exchange through Вчасно, M.E.Doc (ПТАХ) and СЕВ ОВВ. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Who talks to counterparties and how we look to them

### "Who in our company may write to counterparties?"
**Goal behind it:** only chosen employees deal with the outside world.
- **Organization switch** - tab "Зовнішні комунікації" (external communications) in the organization card turns contact with counterparties on or off for all its positions. On by default in a new company.
  - How to switch it on: "Довідники" -> "Організаційна структура" -> organization -> tab "Зовнішні комунікації"; the owner ("Власник"), an administrator or a configured role.
  - Source: -17, intercompany
- **Role "Зовнішні комунікації" on a position** - direct work with other companies (Intercompany), the "Контрагенти" (counterparties) directory, signing stages with external contacts, a mailbox on the position. The founder's position has it.
  - How to switch it on: "Довідники" -> "Ролі" -> "Зовнішні комунікації" -> tab "Посади"; the owner, an administrator or a department administrator.
  - Source: -16, intercompany, 1565648315
- **Default role "Зовнішні комунікації"** - added to every new position while the company setting "Додавати роль «Зовнішні комунікації» при створенні нової посади" is on (it is on by default); the owner or an administrator tunes it per position or employee. Some texts still call it "Комунікації з контрагентами" or "Комунікація із зовнішніми контрагентами" - it is the same role.
  - Source: -15, -16, product owner, 17.12.2026
  - Correction (22.12.2026): the help statement "added to every new position" (-15, -16) is outdated: the role is added only while this company setting is on.
- **Every path (by hand, template, rule, API, import):** [Decide who in the company may deal with outside parties](../functions/external.md#decide-who-in-the-company-may-deal-with-outside-parties)

### "Can the counterparty see our internal structure?"
**Goal behind it:** show the outside world only what we choose.
- Close goal: which of our people a partner sees and how to show more - ["Who of us does the partner see?"](#who-of-us-does-the-partner-see).
- **Hide the organization** - hides its name and position names from external contacts; they can then answer only inside documents they received, and a partner in Schrift sends documents back only by a guest link, which you move into your company.
  - How to switch it on: a setting of the organization in "Організаційна структура"; the exact field and who can are not described in the help.
  - Source: -17, intercompany
- **"Юридична структура" (legal structure)** - positions get a "дзеркало" (mirror) in a legal-structure organization; external contacts see the legal company and position names, and so does the QR code of a registered document.
  - How to switch it on: create an organization with the flag "Юридична структура", link each position to its mirror; the position needs role "Зовнішні комунікації"; the owner, an administrator or a configured role.
  - Source: -17, intercompany, -38
- **Every path (by hand, template, rule, API, import):** [Show a partner only what we choose about our company](../functions/external.md#show-a-partner-only-what-we-choose-about-our-company)

### "Foreign partners should see names in Latin"
**Goal behind it:** a partner from another country reads familiar names and letters.
- **International names** - of the organization, position and employee; shown when the partner's language and country differ from yours.
  - How to switch it on: additional fields in the organization, position and employee cards.
  - Source: -17, intercompany, -38
- **Localized letters** - letters to guest contacts follow the country in the contact data; English if there is no localization.
  - How to switch it on: set the country in the contact data.
  - Source: intercompany
- **Every path (by hand, template, rule, API, import):** [Show a partner only what we choose about our company](../functions/external.md#show-a-partner-only-what-we-choose-about-our-company)

## The counterparty directory and checks

### "Where is the list of all our counterparties?"
**Goal behind it:** one list of companies and their people.
- **Directory "Контрагенти"** - per counterparty: objects shared, how they work with you (Intercompany, guest link, outside the system), last contact date per person; extra columns (country, statuses "Доданий"/"Валідований", key in an external system, custom attributes) and attribute filters.
  - How to switch it on: "Адміністрування" -> "Контрагенти", "Додати стовпець" (add column), "Фільтри"; roles "Власник", "Адміністратор", "Адміністратор підрозділу", "Зовнішні комунікації" or any role with this directory.
  - Source: -22
- **From the employee profile** - section "Зовнішні комунікації": edit counterparty and contact data, block or unblock communication.
  - Source: -12, -22
- **Every path (by hand, template, rule, API, import):** [Keep one list of counterparties and find them fast](../functions/external.md#keep-one-list-of-counterparties-and-find-them-fast)

### "How do I add a new counterparty quickly?"
**Goal behind it:** start with a new partner without filling forms first.
- **Just type an email** - an unknown email in "Одержувачі" (recipients) creates the counterparty and its first contact; the contact gets a letter and fills in own data when signing.
  - How to switch it on: when opening access, sending a message or sending for signature; an employee with the external communications right.
  - Source: -22
- **"+Одержувач", "+Контрагент", "+Контакт"** - buttons next to the recipients field add a counterparty or contact without leaving the document.
  - Source: -22
- **Details by tax code** - after ЄДРПОУ (company code) or РНОКПП (personal tax number) data comes from open state registries; for a person only if a sole proprietor or company participant.
  - Source: -22
- **Duplicate code and registry fill** - the form refuses to save a counterparty whose code (ЄДРПОУ / РНОКПП) already belongs to an active counterparty or own organization of the same country; the registry fills data only for a Ukrainian code (8 digits - organization, 10 - person); if the registry gives nothing, fill the fields by hand. Excel upload only adds records, it never updates existing ones; a code already in use rejects the whole file.
  - How to switch it on: automatic in the creation form.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Add a counterparty without filling forms](../functions/external.md#add-a-counterparty-without-filling-forms)

### "The counterparty has a director, an accountant and a lawyer"
**Goal behind it:** talk to each person separately.
- **Several contacts** - unlimited, also for an individual; each message, access and signature goes to one contact, with separate chats and access.
  - How to switch it on: "+Контакт" next to the recipients, or counterparty window -> contacts -> add.
  - Source: -22
- **"Новий контакт надасть свої дані" (new contact will give their data)** - send when you do not know the person yet; after the email check a real contact appears.
  - How to switch it on: choose this contact kind as the recipient.
  - Source: -29
- **Every path (by hand, template, rule, API, import):** [Several contacts per counterparty and their contact details](../functions/external.md#several-contacts-per-counterparty-and-their-contact-details)

### "Fix or clean up counterparty data"
**Goal behind it:** correct data without duplicates.
- **Edit and archive** - in the directory, the profile or the info window; a counterparty or contact can be archived (deactivated), deleted only if there was no communication.
  - Source: -22
- **Merge duplicates** - linked data and access move to the remaining record; the removed one cannot be restored; "Поміняти місцями" (swap) picks which stays.
  - How to switch it on: counterparty card -> three dots -> "Об'єднати з дублікатом"; contacts: tab "Контакти" -> icon ⇄; who can is not described in the help.
  - Source: -22, -24
- **Every path (by hand, template, rule, API, import):** [Fix, archive, merge or delete counterparty records](../functions/external.md#fix-archive-merge-or-delete-counterparty-records)

### "A contract with our own employee as an individual"
**Goal behind it:** a civil-law contract with a person who is also on staff.
- **Counterparty from employee data** - type "Фізична особа" -> "Заповнити даними співробітника".
  - How to switch it on: counterparty creation form.
  - Source: -22
- Practice: [P23 Employment contracts and other personal HR documents](../best-practices.md#hr-documents-absences-and-personal-files)

### "Don't sign anything with an unchecked company"
**Goal behind it:** deals only with verified counterparties.
- **Counterparty validation** - "validated or not" in the counterparty window and directory; restrictions set in automation rules by document type, business direction, attributes, contract amount.
  - How to switch it on: "Акаунт компанії" -> "Загальні налаштування" -> "Валідація контрагентів"; a counterparty is validated by the owner or a role with the validation right; rules by the owner, an administrator or a custom role with that right.
  - Source: -47, -15, -32
- **Security step only for unvalidated** - rule condition counterparty attribute "Валідований" = "Ні".
  - Source: 335545140
- **White list** - compare parties with the allowed list by "Дорівнює" (works as intersection) and react on False, not "Не дорівнює".
  - Source: 717510934
- **Every path (by hand, template, rule, API, import):** [Check counterparties and refuse unchecked ones](../functions/external.md#check-counterparties-and-refuse-unchecked-ones)

### "Stop a document with incomplete counterparty data"
**Goal behind it:** nothing goes on without a tax code or a person to send to.
- **No tax code** - conditions "Об'єкт.Сторона.Кількість контрагентів" > 0 and "Об'єкт.Сторона.Держ. Ідентифікатор" empty.
  - Source: 717510934
- **No active contact** - "Об'єкт.Сторона.Кількість контактів" with action "Блокувати документ"; inactive contacts and own organizations are not counted.
  - Source: 899539613
- **Only contacts with an email** - executor formula "Усі контакти за заданими умовами" with "Контакт.Має email" = "Так".
  - Source: 899539613
- How to switch it on: "Довідники" -> "Правила автоматизації" (automation rules), step conditions; the owner, an administrator or a custom role.
- **Every path (by hand, template, rule, API, import):** [Stop a document with incomplete counterparty data](../functions/external.md#stop-a-document-with-incomplete-counterparty-data)

### "The document's parties should fill in automatically"
**Goal behind it:** parties without retyping.
- **Field "Сторони" (parties)** - tab "Деталі"; signers are shown automatically, others added; removing a party offers to remove its unsigned rows; a party with signed, Вчасно or Intercompany rows stays.
  - How to switch it on: "Сторони документа" in company "Загальні налаштування"; a template can hide the field.
  - Source: -8, -15, 899539613
- **From the subject** - option "Додавати контрагентів, названих у темі документа" in rule action "Змінити документ": "Договір поставки з Альфа Груп" adds that counterparty; only adds; not in companies with encryption.
  - Source: 899539613
- **Counterparty signer from the card** - attribute "Підписант контрагента" plus a rule.
  - Source: 335545140
- **Every path (by hand, template, rule, API, import):** [Fill the parties of a document automatically](../functions/external.md#fill-the-parties-of-a-document-automatically)

## Documents for people without Schrift

### "Get a document signed by an outside party"
**Goal behind it:** the counterparty is not in Schrift.
- Answered in [signing.md](signing.md#get-a-document-signed-by-an-outside-party): counterparty contact as a signer, personal guest link, public link, "Шрифт.Підпис", external communications.

### "What does the outside person see?"
**Goal behind it:** the guest sees only what is meant for them.
- **Guest view** - subject, description, files to sign, signatures of type "Підпис", owner, number; approvals, tags, other events and files only if given.
  - Source: -8, -13, -38
- **No account and, the first time, no code** - a personal guest link opens at once on the first visit: no registration and no code from an e-mail, because the link itself was sent to that contact. From another device later, Schrift asks to confirm the e-mail. Whoever has the link gets in first, so send it only to that person.
  - Checked against the product (24.12.2026).
- **Counterparties hidden from each other** - two contacts see each other only in one shared event (one row of "До відома"); separate rows make separate events.
  - Source: -13
- **Markers** - globe icon "Зовнішній доступ" (external access) on objects counterparties see; square avatars are counterparties, round are employees.
  - Source: -38
- **A guest can write but not add people** - a guest invited by link may send messages and change files in their own name, but only to people who already have access to the document or task; adding a new participant or a contact by e-mail is refused.
  - How to switch it on: automatic for a guest link.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Give an outside person access to a document](../functions/external.md#give-an-outside-person-access-to-a-document); [Share a document by a guest link](../functions/signing.md#share-a-document-by-a-guest-link)

### "Contracts with many clients through one link"
**Goal behind it:** publish a document, everyone signs or reads it.
- **"Загальний доступ" (public link)** - one link for publishing or for a group of contacts: anyone who has it can read the document until the link is deactivated, strangers included once it is forwarded. Paid tariffs only.
  - How to switch it on: recipients -> "Загальний доступ" -> "Усі, хто має посилання", create the event, copy the link.
  - Source: -29
- **Group signing** - signer "Загальний доступ" in the route: each identified person gets an own copy carrying the company's signature and lands in "Контрагенти" as a new counterparty.
  - Source: -32, -29
- **Stop new signers** - status "Процес завершено" stops new copies; verified guests still write in the parent document until the link is deactivated.
  - Source: -32
- **Every path (by hand, template, rule, API, import):** [Give an outside person access to a document](../functions/external.md#give-an-outside-person-access-to-a-document)

### "I have no company in Schrift, but need signatures"
**Goal behind it:** sign and collect signatures without an account.
- **"Шрифт.Підпис"** - free: files of any format up to 50 MB, КЕП/УЕП (file, cloud incl. Дія.Підпис, token); key and password stay in the browser; one signature covers all files.
  - How to switch it on: public.ostrean.com -> "Підписати документ".
- **Signers by email** - "Надіслати" (send) per signer; everyone signs at once; "Надіслати ще раз" (resend), "Скасувати запит на підпис" (cancel).
- **Move into your company** - "Продовжити у Шрифт" moves all documents of the confirmed email to a chosen company and position (Schrift password, not company SSO).
- **Delete from the server** - "Видалити з сервера" (irreversible; signers keep copies); otherwise deleted after 365 days without activity (+90 if unsigned), warning 14 days before.
- Difference from group signing: here everyone signs one document; in group signing each person signs an own copy.
- Source: -443962181, -23, -29, -32
- **Every path (by hand, template, rule, API, import):** [Collect signatures without a Schrift company](../functions/external.md#collect-signatures-without-a-schrift-company); [Public signing for people without a company](../functions/signing.md#public-signing-for-people-without-a-company)

### "The counterparty won't open our links"
**Goal behind it:** the signature is collected anyway.
- **Signature import** - send the file any way, they sign in their own system and send the signature file back, you import it.
  - How to switch it on: signing process of the document.
  - Source: -23, -32
- **Every path (by hand, template, rule, API, import):** [Collect signatures without a Schrift company](../functions/external.md#collect-signatures-without-a-schrift-company)

### "Talk to an outside person by voice or video"
**Goal behind it:** a meeting or call with someone without an account.
- **Guest link to a meeting** - the guest enters a name and waits; "Допустити" (admit) / "Відхилити"; up to 10 guests.
  - How to switch it on: copy "Гостьове посилання" of the Room ID; any participant admits by default, the organizer can restrict.
  - Source: -1752433352, -11
- **Call a document guest** - rings only while the guest page is open, otherwise "Пропущений дзвінок" in the feed; no email or push.
  - Source: -1752433352

## Partner companies in Schrift and closing contact

### "Our partner also uses Schrift"
**Goal behind it:** both sides work in their own accounts on one document.
- **Intercompany** - the partner presses "Продовжити у Шрифт" (continue in Schrift) in the guest interface and moves the document to a position with role "Зовнішні комунікації"; each company keeps its own synchronized copy. Staying a guest is allowed.
  - Source: intercompany, -13
- **Everything comes along** - all documents from that counterparty are imported and the source can no longer restrict them; a move can be blocked if the source put the contact into another organization.
  - Source: -13
- **Notice of guest links** - your company interface shows guest links you received, and their data can be imported.
  - Source: -24
- **Encrypted companies** - the encryption agent decrypts for a company without encryption, or hands the key to the other agent.
  - Source: schrift-encryption
- **Every path (by hand, template, rule, API, import):** [Work with a partner who also uses Schrift (Intercompany)](../functions/external.md#work-with-a-partner-who-also-uses-schrift-intercompany)

### "Who of us does the partner see?"
**Goal behind it:** control which colleagues and data are exposed.
- Close goal: hide the whole organization or show a legal structure - ["Can the counterparty see our internal structure?"](#can-the-counterparty-see-our-internal-structure).
- **Visible positions** - a position is visible once it started the contact or shared an event with it; working-group access does not expose; write a "Повідомлення" (message) to the contact with colleagues to expose them.
  - How to switch it on: check in profile -> "Зовнішні комунікації" or the organization tab "Зовнішні комунікації".
- **Limits** - partner employees see only what was given; your staff list is not disclosed; event details show when they read it.
- Source: intercompany
- **Every path (by hand, template, rule, API, import):** [Show a partner only what we choose about our company](../functions/external.md#show-a-partner-only-what-we-choose-about-our-company)

### "Signing order with another company"
**Goal behind it:** one route across two companies.
- **Common order** - each company has its copy; partner rows shown as copies; with "Може редагувати" (can edit) you reorder copies, recall and send own rows; partner's internal approvals stay hidden.
  - Source: -26, -32
- **Every path (by hand, template, rule, API, import):** [Work with a partner who also uses Schrift (Intercompany)](../functions/external.md#work-with-a-partner-who-also-uses-schrift-intercompany)

### "Change a contract after the counterparty signed"
**Goal behind it:** fix the document openly.
- **Signers' permission** - after signatures of your company and Intercompany contacts each such signer presses "Дозволити зміну документа" (allow change); a guest signer does not block; signatures are collected again.
  - Source: -37, -26, -32
- Practice: [P3 Changing a contract after it is signed](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Work with a partner who also uses Schrift (Intercompany)](../functions/external.md#work-with-a-partner-who-also-uses-schrift-intercompany)

### "Find all my correspondence with a person"
**Goal behind it:** nothing from a counterparty is lost.
- **Filter "Переписка" (correspondence)** in "Комунікації" by a contact; all incoming from counterparties lands in "Розібрати" (to sort).
- **Quick recipient** - type a name or use the globe tab; the popover shows whether the contact is online.
- Source: -38
- **History survives** - if a partner company is deleted its contact returns to guest mode; documents open again after they move back.
  - Source: intercompany
- **Every path (by hand, template, rule, API, import):** [Find all correspondence with a person or a company](../functions/external.md#find-all-correspondence-with-a-person-or-a-company)

### "Close a document from the counterparty"
**Goal behind it:** take back access at any moment.
- **Close access** - form "Налаштування доступу" (access settings), or event details for one event; after the contact acted in Intercompany only some events can be closed.
  - Source: intercompany, -13
- **Deactivate the guest link** - stops viewing; "Створити та скопіювати" turns it on again; closing access stops the link, but deactivating the link does not formally close access.
  - Source: -29
- **Every path (by hand, template, rule, API, import):** [Give an outside person access to a document](../functions/external.md#give-an-outside-person-access-to-a-document)

### "Stop all contact with this company or person"
**Goal behind it:** end communication with an unwanted party.
- **Block for one position** - mutual, only for your position; a guest-only contact loses what was sent.
  - How to switch it on: employee profile or the counterparty contacts window.
  - Source: -33, -12
- **Deactivate for the whole company** - for all positions and from their side; they can still get updates through other counterparties with access.
  - How to switch it on: "Контрагенти" or tab "Зовнішні комунікації" of "Організаційна структура"; who can is not described in the help.
  - Source: -33, -22, -38
- **Every path (by hand, template, rule, API, import):** [Stop contact with a company or a person](../functions/external.md#stop-contact-with-a-company-or-a-person)

### "Counterparty letters go to spam"
**Goal behind it:** partner mail is never lost.
- **Trusted address** - an email in an external contact's data skips the spam filter; delete it or deactivate the contact to filter again.
  - Source: -46
- **Encrypted mail** - with "Schrift Encryption" mail goes through the encryption agent; a sender without own mailbox gets an error. Schrift Encryption is an add-on from the Pro tariff, priced per user (2 EUR, 72 UAH; product owner, 17.12.2026).
  - Source: -46
- **Every path (by hand, template, rule, API, import):** [Keep spam out and block senders](../functions/external.md#keep-spam-out-and-block-senders)

## Вчасно

### "Exchange documents through Вчасно"
**Goal behind it:** work with Вчасно counterparties from Schrift.
- **Connect** - API key from the Вчасно cabinet and ЄДРПОУ; one key per organization, any number of integrations, one internal organization per document.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "Інтеграція з Вчасно" -> "Підключити"; a paid API option on the Вчасно side; the right to change integrations.
- **Only some categories** - table "Типи документів Вчасно" (under "Додатково") limits receiving and sending.
- **State sync** - option "Автоматично синхронізувати стан документів між Шрифтом та Вчасно" (from Вчасно about once a minute); Schrift turns it off if Вчасно refuses the key twice.
- Source: 1012483370
- **PDF for Вчасно** - rule action "Погодження" can offer "Запропонувати замінити файл на PDF для Вчасно" (КЕП signatures are then requested again).
  - Source: 717510934, -23
- Practice: [P24 Supplier invoices and acts of completed work](../best-practices.md#procurement-invoices-payment-tender)
- **Every path (by hand, template, rule, API, import):** [Connect Вчасно and set who receives incoming documents](../functions/external.md#connect-вчасно-and-set-who-receives-incoming-documents); [Send, sign and recall a document through Вчасно](../functions/external.md#send-sign-and-recall-a-document-through-вчасно)

### "Incoming from Вчасно should reach the right person"
**Goal behind it:** incoming documents have a signer and an owner.
- **Default signer and responsible** - "Підписувач за замовчуванням", "Відповідальний співробітник"; history by "Завантажити документи за період з Вчасно"; counterparty cards created by code.
  - How to switch it on: integration card, "Налаштування роботи з документами".
  - Source: 1012483370
- **Owner by our signer** - formula "Об'єкт.Інтеграції.Наш підписант Вчасно за email.Посада" with "Записати посаду в атрибут контрагента" and "Змінити власника".
  - Source: 899539613, 717510934
- **Every path (by hand, template, rule, API, import):** [Connect Вчасно and set who receives incoming documents](../functions/external.md#connect-вчасно-and-set-who-receives-incoming-documents)

## M.E.Doc through ПТАХ

### "Our counterparties work in M.E.Doc"
**Goal behind it:** exchange acts, invoices, waybills, contracts without them using Schrift.
- **"Інтеграція з ПТАХ"** - prepared and signed in Schrift, seen and signed by them in M.E.Doc; incoming come into Schrift.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "ПТАХ"; a Windows 10+ computer, API.ПТАХ with a Linkos licence, Docker Desktop, the company seal key, company administrator rights. Tariff on the Schrift side not described in the help.
- **The key stays with you** - the agent runs on your computer, makes only outgoing HTTPS requests; staff sign with own КЕП.
- **Nothing lost while it is off** - queues on both sides, except "Результат невідомий" (result unknown).
- **Who may send** - organization allowed external contact, role "Зовнішні комунікації", counterparty with ЄДРПОУ.
- Source: 1565648315
- **Tax documents stay in the tax program** - the exchange carries primary documents (acts, invoices, waybills, contracts). Schrift does not process tax documents: in "Налаштування роздільного прийому" of the company's M.E.Doc settings cabinet the СЕА rows (ПН, РК, ТТН; АН, РК) stay with the program where the company works with tax documents. So tax invoices do not come into Schrift from M.E.Doc by themselves, and Schrift does not register them with the tax authority - say both plainly when asked where to keep tax invoices. To keep copies in Schrift: a document type of their own (for example "Податкова накладна", added by an administrator in the document types), each invoice a document of that type with its PDF and counterparty, linked to its act; the list of documents finds them by type, period and counterparty.
  - How to switch it on: nothing to switch on for the exchange; the separate-reception settings are made in M.E.Doc.
  - Source: 1565648315
- **One system per ЄДРПОУ** - never run M.E.Doc and API.ПТАХ at the same time for one ЄДРПОУ: with two installations in parallel documents are lost; keep only one. Schrift shows this warning when the organization is chosen in the ПТАХ settings.
  - How to switch it on: "Інтеграції" -> "ПТАХ" (company administrator).
  - Not described in the help (22.12.2026).
- Practice: [P24 Supplier invoices and acts of completed work](../best-practices.md#procurement-invoices-payment-tender)
- **Every path (by hand, template, rule, API, import):** [Exchange documents with counterparties who use M.E.Doc (ПТАХ)](../functions/external.md#exchange-documents-with-counterparties-who-use-medoc-птах)

### "Send a document to M.E.Doc and see where it is"
**Goal behind it:** track an outgoing document.
- **Sending** - own signers at stage 1 (КЕП only), counterparty row at stage 2 with "Платформа" = "ПТАХ"; first file PDF, up to 30 attachments of 50 MB.
- **States** - from "Підготовка XML" to "Підписано отримувачем" / "Відхилено отримувачем".
- **Sent by mistake** - "Відкликати", "Відкликати з ПТАХ", "Відв'язати від ПТАХ"; for an unknown result check with them, then "Повторити відправлення в ПТАХ?".
- **Why it is blocked** - the article lists system messages and what to do.
- Source: 1565648315
- **Every path (by hand, template, rule, API, import):** [Exchange documents with counterparties who use M.E.Doc (ПТАХ)](../functions/external.md#exchange-documents-with-counterparties-who-use-medoc-птах)

### "Accept a document that came from M.E.Doc"
**Goal behind it:** incoming documents reach the right signer.
- **Receiving position and default signer** - fields in the card "ПТАХ", block "Організації".
- **Accept or reject** - "Надіслати" to the signer, then "Прийняти" (КЕП) or "Відхилити" with a reason.
- **Only selected senders** - "Налаштування роздільного прийому" in the M.E.Doc settings cabinet.
- **Read only** - "Лише читання: не підтверджувати отримання вхідних документів" when another system handles incoming.
- **Help the counterparty** - setup instructions for M.E.Doc to forward to them.
- Source: 1565648315
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Exchange documents with counterparties who use M.E.Doc (ПТАХ)](../functions/external.md#exchange-documents-with-counterparties-who-use-medoc-птах)

### "Is the ПТАХ exchange working?"
**Goal behind it:** keep the integration healthy.
- **Status** - block "Агент" ("На зв'язку"/"Немає зв'язку") and "Організації" (licence, last document).
- **Maintenance** - "Вимкнути"/"Видалити" an organization; "Створити ключ"/"Відкликати ключ"; move to another computer; image check for IT security.
- Source: 1565648315
- **Every path (by hand, template, rule, API, import):** [Exchange documents with counterparties who use M.E.Doc (ПТАХ)](../functions/external.md#exchange-documents-with-counterparties-who-use-medoc-птах)

## Government bodies and other systems

### "Send documents to state bodies"
**Goal behind it:** official exchange with guaranteed delivery.
- **СЕВ ОВВ** - the official bus (Schrift is in the Дія list); events: sent, received, registered or rejected.
  - How to switch it on: join СЕВ ОВВ on the Дія portal ("Інтеграція"); then "Адміністрування" -> "Акаунт компанії" -> "Інтеграції": organization with ЄДРПОУ, "СЕВ ОВВ ID" and "Пароль"; Дія confirms. Who can and tariff: not described in the help.
  - Source: -45, -24
- **Signature rules** - CAdES detached, exactly one "Підпис" (approvals and visas may be added).
  - Source: -23
- **Every path (by hand, template, rule, API, import):** [Exchange documents with state bodies through СЕВ ОВВ](../functions/external.md#exchange-documents-with-state-bodies-through-сев-овв)

### "Work with an accounting or another system"
**Goal behind it:** exchange documents and data with other systems.
- Answered in [intake.md](intake.md#work-with-an-accounting-or-another-system): external API, document by template, the usual process afterwards.
- **Access for outside parties by API** - open access or guest access to a document or task.
  - Source: api-operations
- Also exchange channels with Вчасно, ПТАХ, СЕВ ОВВ (see above).
