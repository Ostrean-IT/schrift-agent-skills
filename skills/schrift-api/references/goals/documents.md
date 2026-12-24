# Documents and templates

Goals around making, filling, registering, changing, finding, sharing and keeping documents and their files. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

## Creating documents

### "How do we make everyone create documents the same way?"
**Goal behind it:** standard documents without improvisation or forgotten signers.
- **Document templates** - "Шаблони документів" (document templates) preset type, direction, subject, description, files, signing route, registration, mailing, access, tags and attributes; a new company already has ready templates; any number of templates; a template can be copied.
  - How to switch it on: "Адміністрування" (administration) -> directory "Шаблони документів" -> "+Шаблон" or copy; owner, administrator, department administrator or a custom role with access to the directory; a role with this right lets chosen employees maintain templates.
  - Source: -20, -40, -10
- **Ban on documents without a template** - company option "Дозволити створення документів без використання шаблонів" (allow documents without templates).
  - How to switch it on: "Акаунт компанії" (company account) -> general settings; who can open company settings: the owner, an administrator or a custom role with that right.
  - Source: -15, -40, -51
- **Hints for the person who fills it** - "Призначення" (purpose) and "Внутрішня інструкція" (internal instruction). Template settings. Source: -20
- **Type and direction fixed by the template** - "Тип документа", "Напрямок" (direction), "Додаткові типи" (extra types to pick); fixed once the first document exists. Template settings. Source: -20
- **Locked signers and mailing** - "Жорсткі атрибути шаблонів" (fixed template attributes, the "замок" lock): users cannot remove or change those planned signatures and mailing; the right "Особливі права в документах" (special rights in documents) bypasses it.
  - How to switch it on: template settings, or the lock in a signature row for users with the right.
  - Source: -20, -28
- **Template only when ready** - a new or copied template is not offered to employees until access to it is granted; a template whose "Рівень доступу" (confidentiality level) is above the employee's level is hidden from that employee.
  - How to switch it on: template settings -> access; level in the template.
  - Source: -20, -40
  - Correction (22.12.2026): the help statement "not offered to employees until access to it is granted" (-20) is outdated: a new or copied template stays hidden until its switch "Доступен сотрудникам для выбора" (available to employees for selection) is turned on; the access list ("Хто може створювати документи за шаблоном") only narrows who may use it, and an empty list means everyone.
- **Retiring a template** - delete (only if unused) or deactivate to "Архів". Source: -20
- Practice: [P1 Contract approval sheet](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Start every document of one kind with the same data](../functions/control.md#start-every-document-of-one-kind-with-the-same-data); [Limit who may use a template, archive or copy it](../functions/control.md#limit-who-may-use-a-template-archive-or-copy-it); [Create a new document (by hand, from a template, from another system)](../functions/documents.md#create-a-new-document-by-hand-from-a-template-from-another-system); [Allow or forbid documents without a template](../functions/documents.md#allow-or-forbid-documents-without-a-template)

### "Documents fill in by themselves"
**Goal behind it:** less retyping.
- **Templates with content fields** - "Контент-поля" in a DOCX template pull system data (number, name, date, parties, counterparty data) and filled attributes into the file; free fields are typed by hand; "Зберегти поля" refreshes values after data change.
  - How to switch it on: directory "Шаблони документів" (owner, administrator, department administrator or a role with access); open the template's DOCX in the editor and drag fields from the right panel; after creating it, turn on the template's "available for selection" switch (and set access if only some people may use it).
  - Source: -20, -1
- **Ready counterparty fields** - when the template uses "Поле Сторони", the field panel offers ready fields "Контрагент: …" filled from the first counterparty among the document's parties: "Ідентифікатор" (company code ЄДРПОУ or personal tax number), "Повна назва чи ім'я", "Міжнародна назва", "Адреса", "Коментар", "Телефон", "Email", "Основна контактна особа: телефон" / "email", and every active attribute of the counterparty card; an empty value stays empty. So the buyer's name, address and code come into the contract by picking the buyer in the parties. Whether a field typed over by hand in the file is refreshed later is not described - do not promise either way.
  - How to switch it on: open the template's DOCX in the editor, drag the "Контрагент: …" fields from the right panel; the template must have the parties field on.
  - Not described in the help (22.12.2026).
- **Prefilled parties and signing route in a template** - "Поле Сторони" (parties; the block can also be hidden), signature route, registration and distribution preset; template files can be downloaded as "Друкована форма" (PDF) or "Оригінальний файл".
  - How to switch it on: template settings.
  - Source: -20
- **Rule action "Змінити документ"** - applies a template, sets attributes, statuses, subject by formulas, adds parties automatically (for example on a document from an external system); flags "Замінювати значення, заповнені попереднім шаблоном" and "Замінювати значення, внесені вручну" decide what gets overwritten; formulas go into "Тема документа" by typing "/".
  - How to switch it on: directory "Правила автоматизації" (automation rules).
  - Source: 899539613, -48
- **Default value of a list** - see "Pick values from a list instead of typing".
- **Create and sign in one step** - with only your own signature and automatic registration, "Створити і підписати" (create and sign) opens signing, then the document is registered and sent out. How to switch it on: not described beyond the creation form. Source: -40
- **Table part in a template** - a document template can carry specification (table) types; the row sum and the sum with tax are computed from quantity, price and tax rate when those columns are on (there is no discount column), and a hand-typed value that differs from the computed one is refused.
  - How to switch it on: template card, block «Типы спецификаций» (specification types).
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Rule action: change the document (type, template, status, fields, parties, tags, links)](../functions/control.md#rule-action-change-the-document-type-template-status-fields-parties-tags-links); [Create a new document (by hand, from a template, from another system)](../functions/documents.md#create-a-new-document-by-hand-from-a-template-from-another-system)

### "Make a new document like an old one"
**Goal behind it:** no retyping of participants, files and details.
- **Copy a document** - subject, description, files to sign, signing route, mailing, participants and attribute values carry over (not attributes you may not set; mailing lines added by automation are not copied, signing lines are); "Копіювати підписи?" (copy signatures?) can carry ready signatures that have a signature file.
  - How to switch it on: document action menu -> "Скопіювати" / "Створити копію"; anyone with access to the source document.
  - Source: -40, -8
- **Copy into another kind of document** - in the copy form choose another "Шаблон документа" (request -> act, offer -> contract); the new document is offered a link to the source.
  - How to switch it on: "Створити копію" -> dropdown "Шаблон документа".
  - Source: -40
- Practice: [P2 Supplementary agreement to a contract](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Copy a document, also into another kind of document](../functions/documents.md#copy-a-document-also-into-another-kind-of-document)

### "Write letters from a template"
**Goal behind it:** same greeting, signature and language every time.
- **Letter templates** - built like document templates; placeholders `<employee name_int>`, `<employee name_ext>`, `<employee position_name>`, `<employee org_address>`, `<employee org_employee_phones>` insert your name, position and contacts; template can be re-picked in the creation form.
  - How to switch it on: create a letter template, give employees access, add placeholders at the end of the text; who can: not described in the help.
  - Source: -46
- **Draft and evidence copy** - save as "Чернетка" (draft); any letter downloads as .eml (place not described in the help). Source: -46
- **Every path (by hand, template, rule, API, import):** [Write letters from an e-mail template](../functions/control.md#write-letters-from-an-e-mail-template)

### "Where did the document I just created go?"
**Goal behind it:** land on the new object at once.
- **Jump to the created object** - notice "Перейти до документа"; the flag "Завжди переходити до створеного об'єкта" opens a new document, task, valuable, folder or letter that is not in the current list; remembered in this browser.
  - How to switch it on: "Профіль співробітника" -> "Налаштування оформлення" -> "Інші налаштування"; every employee for themself.
  - Source: -40, -12

## Files of a document

### "Attach or create a file right in the document"
**Goal behind it:** everything for the case sits in one place.
- **Add a file** - from the device or from files already in Schrift (a separate copy; identical content counted once for storage).
  - How to switch it on: file window of the document, task or chat; on mobile tab "Файли" -> "+Файл".
  - Source: -1, -30, schrift
- **Create a file inside Schrift** - image from the clipboard ("З буфера обміну"), Word (.docx), Markdown (.md), HTML.
  - How to switch it on: tab "Файли" -> "+Файл" -> "Створити".
  - Source: -1, -24
- **Files from a counterparty** - a guest views, downloads and uploads files. Source: -13
- **Every path (by hand, template, rule, API, import):** [Attach or create a file in a document](../functions/documents.md#attach-or-create-a-file-in-a-document)

### "Which files are signed and which are just for reference?"
**Goal behind it:** signers see what they sign; supporting material stays apart.
- **Signable files** - visible to everyone with access to the document, marked with an icon; added by an employee with the right to edit the document; new versions by any member of the work group or counterparty contact.
  - How to switch it on: add at creation or in tab "Деталі".
  - Source: -1, -40
- **"Додаткові файли" (supporting files)** - not signed; the author of each file decides who sees it.
  - How to switch it on: tab "Деталі", right part.
  - Source: -40, -1, -3
- **Document card PDF** - generated automatically, updates when the main details change; opened by double click or context menu.
  - How to switch it on: automatic.
  - Source: -40, -8
- **Every path (by hand, template, rule, API, import):** [Attach or create a file in a document](../functions/documents.md#attach-or-create-a-file-in-a-document)

### "Edit a contract file together, without breaking the wording"
**Goal behind it:** agreed text, controlled changes.
- **Word editing inside Schrift** - a DOCX is edited on the user's device, data does not go to outside servers; for a restricted file "Зберегти як..." makes a new version.
  - How to switch it on: open the DOCX in the viewer; users with the right to change the file.
  - Source: -1
- **Content fields limit editing** - only the defined fragments can be changed; values come from attributes while the file value is empty.
  - How to switch it on: content fields in the template (see "Documents fill in by themselves").
  - Source: -1, -20
- **File versions** - "поточна" (current), "на розгляді" (under review), "відхилена" (rejected); the owner of the current version is notified and accepts or rejects; no new version in a signed and registered document.
  - How to switch it on: add a new version to the file; anyone with access proposes.
  - Source: -1
- **Pre-agreement stage and version comparison** - discussing versions before signing and comparing them are named in the product overview; how to switch it on: not described in the help.
  - Source: schrift, -26
- Practice: [P3 Changing a contract after it is signed](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Versions of a file and accepting changes](../functions/documents.md#versions-of-a-file-and-accepting-changes)

### "Did my edit replace the file?"
**Goal behind it:** know whether the old text is still there.
- **"Зберегти" or "Зберегти як..."** - in the file editor "Зберегти" overwrites the same file without a new version, so the previous text is not kept as a version; "Зберегти як..." adds a new file or a new version and keeps the old one.
- **"Трекінг змін" (track changes)** - in the editor, for a Word file that is being signed, it is on from the start while the document is a draft, on review, signing or registration: insertions and deletions are shown with their author, also after "Зберегти" over the same file. The employee can turn it off; it is off for additional files and for a registered document. So look at the marked changes before saying that the old text is gone.
  - Checked against the product (24.12.2026).

### "Look at files without downloading them"
**Goal behind it:** quick reading.
- **Preview** - most formats; arrows switch files; list or tile view; large Excel shown as a PDF preview with text search; sort by file date or date added; button "Переглянути" (view).
  - How to switch it on: tab "Файли"; on mobile tap the file icon, swipe left for actions.
  - Source: -1, -24, -30
- **Which event added the file** - file menu "Перейти до події". Source: -1
- **Every path (by hand, template, rule, API, import):** [View, edit and download a file](../functions/documents.md#view-edit-and-download-a-file)

### "Send a colleague a link to a file"
**Goal behind it:** share without widening access by mistake.
- **Copy link** - opens in view mode; copying does not widen access: file access equals access to the event that added it; signed files are always open to the work group.
  - How to switch it on: hover the file row or thumbnail -> quick actions -> copy link.
  - Source: -1, -24, -3
- **Group actions** - select several files: share, delete, download as zip. Source: -1
- **Every path (by hand, template, rule, API, import):** [View, edit and download a file](../functions/documents.md#view-edit-and-download-a-file)

### "Is it safe? Will my text be lost?"
**Goal behind it:** no viruses, no lost work.
- **Antivirus and web protection** - uploads are checked; an infected file is marked and blocked for download; XSS protection; links to outside sites are proxied to hide the user's IP.
  - How to switch it on: automatic.
  - Source: -1, -6
- **Unsaved text restored** - after a reload or power cut unsaved edits (docx and html too) are offered back; unsent message text is kept up to 30 days in this browser.
  - How to switch it on: automatic.
  - Source: -5, -24
- **Every path (by hand, template, rule, API, import):** [Trash for files and protection of files](../functions/documents.md#trash-for-files-and-protection-of-files)

## Registration and numbering

### "Give the document an official number and date"
**Goal behind it:** a signed draft becomes an official document that can go out.
- **Registration** - number and date from a "журнал реєстрації" (registration journal); possible when all planned signatures are in and at least one "Підпис" or "Печатка" row exists (incoming documents do not need signatures); before it the document is a draft; registration starts the mailing at once.
  - How to switch it on: button "Зареєструвати" (register); an employee whose position has the registration right in the journal.
  - Source: -27, -21, -40
- **What registration needs** - a signed document with a type, finished automation rules, filled mandatory attributes and a journal the position may register in. Automatic registration is switched off after the first attempt, successful or not: after a failure the document stays signed and is registered by hand.
- **QR stamp** - after registration every signed file shows a stamp with a QR code (link, organization, date, number, file count); scanning opens the document for those with access; the stamp can be dragged in preview.
  - How to switch it on: automatic after registration.
  - Source: -27, -24
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Register a signed document (number and date)](../functions/signing.md#register-a-signed-document-number-and-date)

### "Who registers: me, a clerk, or nobody?"
**Goal behind it:** registration fits the company's way of working.
- **Three registration methods** - by the owner; by another position (a secretary checks formatting and may refuse); automatically in a chosen journal after the last planned signature, once automation rules have run (paused while automation is stopped).
  - How to switch it on: method and journal in the template or in the document.
  - Source: -27, -8
- **Refusal of registration** - the registering position refuses a badly formatted document; the refuser can delete the event in "Події", or the initiator sends it again.
  - How to switch it on: in the registration task; exact button not described in the help.
  - Source: -27
- **Rule action "Зареєструвати документ"** - registers in a given journal regardless of the document's method, even if the responsible person lacks journal access; the journal can be chosen by a function; an administrator can run the rule by hand.
  - How to switch it on: directory "Правила автоматизації".
  - Source: 899539613, -27
- **Every path (by hand, template, rule, API, import):** [Rule action: register the document](../functions/control.md#rule-action-register-the-document); [Choose who registers: owner, another position, automatically](../functions/signing.md#choose-who-registers-owner-another-position-automatically)

### "Number documents in our format"
**Goal behind it:** numbers like the company is used to.
- **Numbering per journal** - sequence, journal index, department code, separators, order by drag and drop, manual number if allowed, periodic reset (for example yearly).
  - How to switch it on: directory "Журнали реєстрації" -> journal settings.
  - Source: -21, -27
- **Which number comes next** - the largest number in the journal's series plus one; in an empty series the first is 1. To continue a paper journal, register the first document with the next number by hand (if the journal allows manual numbers), and the series goes on from it. A taken number is refused; a gap is not filled by itself.
  - Checked against the product (24.12.2026).
- **"From January the numbers start at 1" (periodic reset)** - the period becomes part of the series, so turning the yearly reset on starts a new series at once: the next document gets 1 the same day, not in January. To keep this year's numbers going, turn it on after the last registration of the old year and before the first one of the new year; never put it into one request to the administrator together with "continue from our last number". Without the reset the numbers do not start over by themselves.
  - Checked against the product (24.12.2026).
- **Digits and prefix** - "Правила нумерації об'єктів": number of digits (5 -> 00001) and prefix.
  - How to switch it on: "Акаунт компанії" -> general settings.
  - Source: -15, -27
- **Number reserved in advance** - the owner reserves a number (date from today up to 9 days after today) to put into the text or tell a client; it is assigned at registration.
  - How to switch it on: in the document; exact place not described in the help.
  - Source: -27
  - Correction (22.12.2026): the help statement "up to 10 days ahead" (-27) is outdated: with registration-data control on, the planned date may be at most the end of the day nine days after today.
- **Every path (by hand, template, rule, API, import):** [Number objects in the company format](../functions/signing.md#number-objects-in-the-company-format)

### "Number and date must match the accounting records"
**Goal behind it:** the same requisites in Schrift, in accounting and on paper.
- **Any date and number** - option "Дозволити встановлення будь-якої дати та номера реєстрації документа"; without it the date lies between the signature date and today; automatic registration without a reserved number takes the date of the last signature (also for documents imported from integrations).
  - How to switch it on: "Акаунт компанії" -> general settings.
  - Source: -27, -15
- **Counterparty's own number and date for incoming** - option "Використання дати та номера вхідного документа для відображення в інтерфейсі"; the date filter then uses the incoming date; corrected in the document's edit mode.
  - How to switch it on: "Акаунт компанії" -> general settings.
  - Source: -27, -15, 1012483370

### "Undo a wrong registration"
**Goal behind it:** register again with the right number or date.
- **A wrong number after registration** - the number is not edited in place. First way, no company setting needed: the person who registered deletes their own registration action in the document's history, the document becomes a project again and is registered with the right number. When that action cannot be deleted (for example, tasks of a mailing it started are already done), "Скасувати реєстрацію" below. The history keeps the trace; do not promise an invisible correction, and do not advise deleting the document to hide a number.
  - Checked against the product (24.12.2026).
- **"Скасувати реєстрацію" (cancel registration)** - document returns to "Реєстрація"; already started mailing stays; only when the "any date and number" option is on.
  - How to switch it on: action in the document; the owner and everyone who may assign tasks to the owner.
  - Source: -27, -15
- **Delete the registration event** - also deletes the mailing events; later events may block it.
  - How to switch it on: tab "Події"; the author of the registration event.
  - Source: -27
- **Every path (by hand, template, rule, API, import):** [Undo a registration](../functions/signing.md#undo-a-registration)

### "Set up registration journals"
**Goal behind it:** separate incoming, outgoing, internal documents and valuables.
- **Journals directory** - a set is created for a new company; per department; statistics tab "Відомості"; direction of a journal limits which documents can be registered in it, only matching journals are offered.
  - How to switch it on: "+Журнал" in directory "Журнали реєстрації" or in "Організаційна структура" (department row, tab "Журнали"); owner, administrator, department administrator or a custom role with the directory.
  - Source: -21, -51
- **Own journals for a new department** - when creating a department choose to create its own set of journals; otherwise give its positions access to other journals.
  - How to switch it on: "+Підрозділ" in the organization structure; owner, administrator or a configured role.
  - Source: -17
- **Who may register where** - a position gets the journals of the department where it was created; other journals by hand.
  - How to switch it on: directory "Журнали реєстрації" or "Організаційна структура"; administrator.
  - Source: -10
- **Retiring a journal** - delete (only if empty and unused) or archive (no new registration, read access stays, filter "Архів").
  - How to switch it on: directory "Журнали реєстрації".
  - Source: -21
- **Registration right is per journal** - a position may register only in journals where it is listed among the positions with the registration right; the administrator is not limited. A new functional position gets the registration right (not the reading right) in every active journal of its department by itself; for a journal of another department add it to the journal's list.
  - How to switch it on: see "Who may register where" above.
  - Not described in the help (22.12.2026).
- Practice: [P6 File plan / nomenclature of cases](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Registration journals and who may register in them](../functions/signing.md#registration-journals-and-who-may-register-in-them)

## Changing, rejecting, deleting

### "Where is my document now?"
**Goal behind it:** see the stage at a glance.
- **Document statuses** - "Чернетка" (draft), "На підписанні" (signing), "На реєстрації" (registration), "Зареєстрований" (registered; main details are frozen), "Відхилено" (rejected), "Видалено" (deleted).
  - How to switch it on: automatic.
  - Source: -8
- **Own stages** - see "Show the real stage of a document".

### "Correct a document - before or after registration"
**Goal behind it:** fix a mistake without starting over.
- **Before registration** - the owner and everyone with the edit right (including counterparty contacts and positions that may assign tasks to the owner) change subject, description and files; each change is in the events; versions with broken signatures are kept.
  - How to switch it on: edit right from the access settings; the company default edit right is set in general settings, the author changes it per document.
  - Source: -37, -15, -26
- **After registration** - open the registered document for editing from its context menu; if you are not the only "Підпис" signer or the owner's manager, all signers are asked and editing opens after all agree; the number stays unless manual registration data is on; the request shows its status.
  - How to switch it on: document context menu; exact item name not described in the help.
  - Source: -37, -24
- **Amount and dates after registration** - "Сума", "Дата початку", "Дата закінчення" are changed in "Деталі" without reopening; not for intercompany documents.
  - How to switch it on: tab "Деталі"; a position with "Особливі права в документах" (by default owner, administrator) or Superadmin.
  - Source: -37, -51
- **Manual change while automation runs** - a switch in the document "freezes" rule application so rules do not change signers meanwhile; on switching back the state follows the rules again; while a required attribute is empty rules keep what they did and the header warns "Не всі правила автоматизації виконуються...".
  - How to switch it on: switch in the document card (exact name not described in the help); with company option "Управління етапністю підписання та правилами автоматизації в документі" only owner, administrator or a role with "Особливі права в документах".
  - Source: 717510934
- Practice: [P3 Changing a contract after it is signed](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Change the card of a document (subject, description, type, parties, attributes)](../functions/documents.md#change-the-card-of-a-document-subject-description-type-parties-attributes); [Edit a document that is already signed or registered](../functions/documents.md#edit-a-document-that-is-already-signed-or-registered)

### "Stop a duplicate or outdated document"
**Goal behind it:** close it and free colleagues from its tasks.
- **"Відхилити документ" (reject)** - any not yet registered document gets status "Відхилено", all its active tasks close; undo by deleting the rejection event in "Події".
  - How to switch it on: document action; the owner and everyone with the right to change the document.
  - Source: -8
- **Rejection by a rule** - rule action "Відхилити документ" for drafts; no reversal described.
  - How to switch it on: directory "Правила автоматизації".
  - Source: -48, 717510934
- **Every path (by hand, template, rule, API, import):** [Reject (cancel) a document that is not registered](../functions/documents.md#reject-cancel-a-document-that-is-not-registered)

### "A document vanished: find it, restore it, see who did what"
**Goal behind it:** recover and trace.
- **Trash and restore** - deleted documents get status "Видалено"; actions "Відновити" and "Видалити остаточно"; only the owner (author) deletes, and not after others have acted in it or the company time limit has passed; rules cannot finally delete from the trash; a deleted document is deleted for good automatically 30 days after it was deleted; the contents of files in the trash are purged after 14 days by default (a company setting), only for files marked deletable.
  - How to switch it on: open the document or the filter "Видалено" in "Комунікації"; time limit in company general settings.
  - Source: -8, --, -3, -1, 717510934
- **How long a deleted document stays** - a deleted document stays in "Видалено" for 30 days, then Schrift deletes it for good by itself; before that it can be restored ("Відновити") or deleted for good by hand ("Видалити остаточно"). The contents of files in the trash are purged after 14 days by default (a company setting), only for files marked deletable. When the document had a registration number that another document has taken meanwhile, restoring through the API is refused with `Exceptions.RestoredNumberTaken` (HTTP 422; the answer names the current and the proposed number) and the document stays in the trash; `POST External/Documents/{DocumentId}/Restore?WithNumberSuffix=true` restores it with a suffix ("238/1", "238/2"). Ask before using the suffix.
  - How to switch it on: nothing to switch on.
  - Not described in the help (22.12.2026).
- **Search** - filters and universal search; full-text search from 3 characters, file text only on Premium.
  - How to switch it on: data search panel.
  - Source: copy-of
- **Events history** - "Події" tab: chronological history; "Показувати деталі змін" shows which parameters changed (stages, signers, mailing, deadlines); previous signed versions are kept with who and when.
  - How to switch it on: document, "Події" tab -> "Фільтр за типами подій".
  - Source: -7, -26
- **Access reasons** - why a document is or is not visible (rejected or deleted documents drop out of journal-based access).
  - How to switch it on: not described in the help as a setting.
  - Source: -25, -3
- **Restore recalculates the state** - restoring recalculates the document's state from its history; do not promise it returns exactly as it was (for example not always as a project). The number: while a document is deleted, its number can go to the next document of its journal. A free number is kept. A number taken meanwhile: a registered document (or a project with a reserved number) is not restored silently - the web app warns that the number is taken and offers to restore it with a suffix (238 becomes 238/1) or cancel, and the API answers `422 Exceptions.RestoredNumberTaken` until `WithNumberSuffix=true` is sent; any other object gets the next number of its series. Do not promise which number the document will have: before restoring, look in the list for another document of the same journal with that number, and after restoring read the number back.
  - How to switch it on: "Відновити" on a deleted document.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Delete a document, restore it, delete for good](../functions/documents.md#delete-a-document-restore-it-delete-for-good); [Events history of a document](../functions/documents.md#events-history-of-a-document); [Trash for files and protection of files](../functions/documents.md#trash-for-files-and-protection-of-files)

### "A document exchanged through Вчасно"
**Goal behind it:** both sides see the same, valid document.
- **PDF before signing** - dialog "Конвертувати файл у PDF?" or menu "Замінити файли для підписання на PDF", so Вчасно conversion does not break signatures; a rule flag "Запропонувати замінити файл на PDF для Вчасно" asks the approver.
  - How to switch it on: automatic dialog; the right to change the main file.
  - Source: 1012483370
- **Delete, refresh, replace** - deleting to trash removes the link (an unsigned non-incoming document is also deleted in Вчасно; incoming or signed comes back as new when changed there); "Оновити інформацію про документ" refreshes state; a replacing document is linked to the original's history.
  - How to switch it on: automatic; refresh button in the document.
  - Source: 1012483370
- **Вчасно document types** - "Отримати з Вчасно список типів документів" in integration settings. Source: 1012483370

## Fields, lists and statuses

### "Track contract amounts and validity dates"
**Goal behind it:** a contract register with sums and terms.
- **"Сума" (amount)** - for a document type; shown in the list with the total of the selection at the bottom.
  - How to switch it on: document type settings; filled in "Деталі".
  - Source: -51
- **"Період" (period)** - start and end dates; usable in filters and automation.
  - How to switch it on: document type settings; filled in "Деталі".
  - Source: -51
- Practice: [P4 Contract register with details](../best-practices.md#contract-work), [P14 Validity term and upcoming expiry](../best-practices.md#contract-work-term-renewal-claims)
- **Every path (by hand, template, rule, API, import):** [Types of documents, valuables, mail, contacts, storage places, custom statuses](../functions/documents.md#types-of-documents-valuables-mail-contacts-storage-places-custom-statuses)

### "Add our own fields to documents"
**Goal behind it:** describe documents the company's way and use it in automation.
- **Attributes** - for any entity from document type to employee; types "Текст", "Числове", "Дріб", "Дата", "Чекбокс", "Користувацький довідник"; usage statistics in the directory; any number in a template.
  - How to switch it on: "Довідники" -> "Атрибути", or template settings; who can: not described in the help.
  - Source: -49, -20
- **Numbers like 12-34/5** - type "Текст" (up to 200 characters); "Числове" takes whole numbers only; no input mask. Source: -49
- **Tidy card** - with "Для всіх записів" off an empty field is hidden; "Показувати значення радіокнопками" makes a short list one click.
  - How to switch it on: attribute card.
  - Source: -49, -20
- **Change type, retire, delete** - type changes only while no value exists (otherwise copy the attribute, swap it everywhere, "Деактивувати" the old one); a deactivated attribute keeps values read-only and rules keep working; delete only when unused.
  - How to switch it on: attribute card, "Скопіювати", "Деактивувати", "Видалити".
  - Source: -49
- **Every path (by hand, template, rule, API, import):** [Own fields (attributes) of documents and other records](../functions/documents.md#own-fields-attributes-of-documents-and-other-records)

### "Pick values from a list instead of typing"
**Goal behind it:** uniform input.
- **"Користувацькі довідники" (custom lists)** - values added with "+Значення", deactivated when outdated; a default value; list values translate automatically when the company language changes while they keep default names.
  - How to switch it on: "Довідники" -> "Користувацькі довідники"; owner, administrator or a custom role with that list.
  - Source: -49, -15
- **Facts on each value** - "Атрибути значень" (region -> oblast, responsible position, code); visible to all; read and written through the External API (`PropertyValues` in the answer, `ModifiedPropertyValues` when a value is created or changed).
  - How to switch it on: open the list -> "Атрибути значень:" -> "+"; fill via the "Атрибути" icon on the row.
  - Source: -49
- **Cascading choice** - after the oblast, the "Регіон" list shows only its regions; one match fills itself; changing the parent clears the child.
  - How to switch it on: document attribute -> "Фільтр значень (за формулою)".
  - Source: -49, -20
- **Safe removal** - a used list cannot be deleted; a used value is deactivated. Source: -49
- Practice: [P4 Contract register with details](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Pick values from a list (custom lists)](../functions/documents.md#pick-values-from-a-list-custom-lists)

### "Only certain people may change a field"
**Goal behind it:** protect key details such as a discount or a signed amount.
- **"Хто може редагувати" (who can edit)** - employees or formulas; others see the field read-only with a hint.
  - How to switch it on: attribute card or the template ("Умови редагування в шаблоні" replaces the attribute's own rules in that template).
  - Source: -49
- **"Умови редагування" (editing conditions)** - for example locked once the document goes to signing; a dependent field clears itself when its condition stops being true.
  - How to switch it on: attribute card or template.
  - Source: -49
- **"Фільтр значень (за формулою)" (value filter)** - the drop-down shows only matching values (for example only heads of a department).
  - How to switch it on: attribute card or template.
  - Source: -49
- **No bypass** - server-side checks, also for API and super-admin keys; rules and template values skip them. Source: -49
- **Every path (by hand, template, rule, API, import):** [Own fields (attributes) of documents and other records](../functions/documents.md#own-fields-attributes-of-documents-and-other-records)

### "Required fields must be filled"
**Goal behind it:** complete data without blocking creation.
- **Required after creation** - restricted required attributes are hidden in the creation form, required afterwards. Source: -49
- **Rule action "Блокування документа" (document blocking)** - no changes until the condition is met (for example a project tag); not for "Відхилено" / "Зареєстровано".
  - How to switch it on: directory "Правила автоматизації".
  - Source: 899539613, -49
- **Every path (by hand, template, rule, API, import):** [Block a document until a condition is met](../functions/documents.md#block-a-document-until-a-condition-is-met)

### "Show the real stage of a document"
**Goal behind it:** "На оплаті", "Оплачений", "На доопрацюванні" visible in the list.
- **Custom statuses** - directory "Кастомні статуси": object type, allowed system state, name, order, active; shown as a badge; the list filters by them; a rule can set them ("Змінити документ").
  - How to switch it on: directory "Кастомні статуси"; menu path and who can: not described in the help.
  - Source: -1376258795, -8, 899539613
- Practice: [P25 Payment status of an invoice](../best-practices.md#procurement-invoices-payment-tender)
- **Every path (by hand, template, rule, API, import):** [Types of documents, valuables, mail, contacts, storage places, custom statuses](../functions/documents.md#types-of-documents-valuables-mail-contacts-storage-places-custom-statuses)

### "Link an invoice to its contract"
**Goal behind it:** pick the related document from a list.
- **Attribute of type "Документ"** - "Системний довідник" = "Документ": a list with search by number and subject, filter by type, attribute or "Той самий контрагент"; only accessible documents; without access only the number shows.
  - How to switch it on: attribute card of a document, template or type.
  - Source: -49
- Practice: [P24 Supplier invoices and acts against a contract](../best-practices.md#procurement-invoices-payment-tender)

## Finding and grouping

### "Find a document quickly"
**Goal behind it:** no digging through folders.
- **Full-text search** - names, positions, words of events, numbers, dates, tags; a word from 3 characters matches inside words; option "Шукати за будь-якою частиною слова"; only what you may see; file text on Premium; voice input by the microphone icon.
  - How to switch it on: search line in any section.
  - Source: copy-of, -5, --
- **"Універсальний пошук та фільтрація"** - direction, type, journal, party, status, access, attributes, amount and date ranges; chips remove criteria; categories such as "Очікують мій підпис", "Мої документи".
  - How to switch it on: "ФІЛЬТРИ" next to the search line in "Документи", "Задачі", "Пошта" and directories.
  - Source: copy-of
- **Events filters** - by employee, contact, tag, date, event type, object type, "Обрані".
  - How to switch it on: "Комунікації", tab "Події".
  - Source: -7
- **On the phone** - header search with recent queries and filters. Source: -30
- **Every path (by hand, template, rule, API, import):** [Find documents with filters and saved selections](../functions/documents.md#find-documents-with-filters-and-saved-selections); [Search everything you may see (global search)](../functions/documents.md#search-everything-you-may-see-global-search); [Search inside file text](../functions/documents.md#search-inside-file-text)

### "My usual selection in one click"
**Goal behind it:** "my contracts on signing" without rebuilding the filter.
- **"Мої фільтри" (my filters)** - saved per section, visible only to you; relative periods stay relative; the search text is not saved.
  - How to switch it on: filter window -> blue plus -> name -> green tick.
  - Source: copy-of, -46
- **Every path (by hand, template, rule, API, import):** [Find documents with filters and saved selections](../functions/documents.md#find-documents-with-filters-and-saved-selections)

### "A list of documents in Excel - a register for the accountant"
**Goal behind it:** a monthly register (for example, of tax invoices) without copying rows by hand.
- **Export the document list to Excel** - the list with the current filter goes to Documents.xlsx (sheet Data): the first 300 documents the person can see; the rows can be sorted by date, status, executor or number of files. Narrow the filter (type, period) so the month fits into 300.
  - How to switch it on: the document list, Excel export; not described in the help.
- **Columns of the file** - «Номер», «Тема», «Дата», «Статус», «Исполнитель», «Подписанты», «Стороны», «Файлы», «Журнал регистрации», «Сумма» (number format #,##0.00); only objects the person may see.
  - How to switch it on: document list, button «xlsx» (hint «Отчеты») or «Экспортировать список в XLSX», window «Скачать отчет».
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Export the document list to Excel](../functions/documents.md#export-the-document-list-to-excel)

### "Group documents by project without folders"
**Goal behind it:** one document in several groups.
- **There is no "document in a folder"** - a tag on a document is its folder: one document sits in any number of "folders", and tag search works in any dimension, unlike a file-explorer tree where a file lies in one folder.
  - Source: product owner, 17.12.2026
- **Tags** - any number per object, visible to everyone with access; type a name in "Теги" and press Enter; filter panel includes or excludes tags; a star pins key tags.
  - How to switch it on: field "Теги"; anyone with access to the object.
  - Source: -35, copy-of
- **AI tags** - a sparkles button and automatic tagging of new documents, letters, tasks, events, only from tags marked "AI-категорія", up to 5 at once, from title and description (not file content).
  - How to switch it on: company general settings; mark tags in the tag directory, fill "Опис для AI"; not on the free tariff and not in companies with encryption.
  - Source: -35, -15
- **Tidy tags** - "Довідник тегів": merge, split, rename, delete, deactivate to "Архів", XLSX export; option "Створювати нові теги можуть лише користувачі з доступом до довідника тегів".
  - How to switch it on: "Адміністрування" -> "Довідники" -> "Теги"; option in company general settings.
  - Source: -35, -15
- Practice: [P6 File plan / nomenclature of cases](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Tags on documents, tasks and files](../functions/documents.md#tags-on-documents-tasks-and-files); [Folders (a container object)](../functions/documents.md#folders-a-container-object); [Tidy tags: rename, merge, archive, export](../functions/documents.md#tidy-tags-rename-merge-archive-export)

### "Everything about one case in one place"
**Goal behind it:** contract, replies, tasks and chats together.
- **Links between objects** - "на додаток" / "у відповідь"; tab "Зв'язки" as a graph or list; tabs "Події", "Файли", "Задачі", "Доступ" gather data of the package; filter "Пакет" picks objects; letters whose thread the mail server broke can be linked by hand.
  - How to switch it on: tab "Зв'язки" -> "+ Зв'язок", or create a linked object from the object menu; anyone for objects they can access.
  - Source: -14, -46, copy-of, -7
- Practice: [P2 Supplementary agreement to a contract](../best-practices.md#contract-work)
- **Every path (by hand, template, rule, API, import):** [Create a linked object from a document (document, task, chat, folder, valuable, letter)](../functions/documents.md#create-a-linked-object-from-a-document-document-task-chat-folder-valuable-letter); [Links between documents and other objects](../functions/documents.md#links-between-documents-and-other-objects); [Open the card of a document or task](../functions/documents.md#open-the-card-of-a-document-or-task)

## Access, distribution and keeping

### "Show a document to a colleague or a counterparty"
**Goal behind it:** the right people see it at any stage.
- **"Відкрити доступ" (open access)** - at creation, with a message, with a file, or later; any employee with access opens it to employees; to counterparties only with role "Зовнішні комунікації"; the person joins the work group.
  - How to switch it on: creation form or action "Відкрити доступ"; list of who has access in "Налаштування доступу".
  - Source: -25, -3
- **Every path (by hand, template, rule, API, import):** [Share a document by a guest link](../functions/signing.md#share-a-document-by-a-guest-link)

### "A department head or secretary sees all documents of a journal"
**Goal behind it:** automatic access without asking the author.
- **Journal read right** - the position sees every document of the journal, once the journal is set in the document (seconds later), except rejected, deleted documents and objects closed to new participants; also works in encrypted companies.
  - How to switch it on: directory "Журнали реєстрації" -> access; administrator.
  - Source: -25, -27, -3, schrift-encryption, -10
- **Taking that access back** - not per document: remove the journal right, move the document to another journal (delete the registration event first) or delete it.
  - Source: -25
- Practice: [P5 Registering incoming documents in a journal](../best-practices.md#incoming-documents)

### "The registered document reaches the right people by itself"
**Goal behind it:** no manual sending after registration.
- **"Розсилка" (mailing)** - planned before registration to employees or counterparties, sent at registration on behalf of the signer; a locked mailing in a template cannot be changed.
  - How to switch it on: block "Розсилка та резолюції" of the document or template.
  - Source: -28, -25, -20
- **"Направити документ" (send further)** - extra mailing after registration.
  - How to switch it on: document menu; anyone with the right to act on the document (product owner, 17.12.2026).
  - Source: -28
- **Recipient groups** - personal or public mailing templates of positions, departments, organizations; used in mailing, messages, group signing.
  - How to switch it on: save a mailing as a template, or in template settings.
  - Source: -28
- Practice: [P7 A manager's resolution](../best-practices.md#incoming-documents)
- **Every path (by hand, template, rule, API, import):** [Keep a reusable list of recipients (recipient group, mailing template)](../functions/control.md#keep-a-reusable-list-of-recipients-recipient-group-mailing-template); [Send a document to participants, for acquaintance or further after registration](../functions/documents.md#send-a-document-to-participants-for-acquaintance-or-further-after-registration)

### "Download a document with all signatures"
**Goal behind it:** hand it to an auditor, a court or a partner.
- **"Повний архів документа" (full archive)** - zip of original files, previews with stamps, КЕП files (p7s/asice), the card; "Тільки картка" for the card only; in encrypted companies only the card.
  - How to switch it on: tab "Деталі" or "Файли" -> "..." of the card -> "Завантажити:"; a single signature file from the signature row.
  - Source: -8, -1
- **The company account's archive is not a full copy** - "Акаунт компанії" -> "Завантажити архів документів" takes a period and puts in only documents signed with a КЕП/УЕП; the rest are left out. For everything, use "Завантажити архів документів" of the document list (next line).
  - Checked against the product (24.12.2026).
- **Many documents at once** - "Завантажити архів документів" for the current filter and period; "Вибрати для архіву" gives PDFs with signature stamps and QR code for chosen documents.
  - How to switch it on: "Документи" -> "..." top right.
  - Source: -8
  - Correction (22.12.2026): the help statement "PDFs with signature stamps and QR code for chosen documents" (-8) is outdated: the archive of chosen documents is built in the browser, up to 100 documents at once; a document with a qualified signature or seal gets the "Повний архів документа" as from its card, one with only a facsimile gets a PDF with stamps, an unsigned one its original files, one without files its card; documents that could not be collected are listed in a text file inside. The archive of the current filter is built by the server.
- **Every path (by hand, template, rule, API, import):** [Download documents with their signature files (archive)](../functions/documents.md#download-documents-with-their-signature-files-archive)

### "Keep our own copy and keep documents for years"
**Goal behind it:** safety, audit, no archive hand-over.
- **"Резервне копіювання даних" (data backup)** - zip of documents and signature files for a period or all time, with the count shown first; any tariff including Free.
  - How to switch it on: "Адміністрування" -> "Акаунт компанії" -> "Інформація про компанію" -> "Зробити бекап даних"; the owner or a custom role with the right to change company general settings.
  - Source: -15, -8
- **No archive module** - registered documents stay searchable with full history; no "Передати в архів" button. Source: -8
- **Company knowledge in a "Папка" (folder)** - files with discussion and rights; how to switch it on: not described in the help. Source: -1
- Practice: [P31 Archive of completed documents](../best-practices.md#powers-of-attorney-memos-archive), [P32 Retention periods](../best-practices.md#powers-of-attorney-memos-archive)
- **Every path (by hand, template, rule, API, import):** [Archive a registered document](../functions/documents.md#archive-a-registered-document)

### "Where are the seals and original contracts?"
**Goal behind it:** know who holds valuables and where.
- **"Цінності" (valuables)** - responsible employee, storage place, scans or photos; registered in a journal allowed for valuables; read access to the journal shows the valuables of departments.
  - How to switch it on: "Створити" in the valuables section; the position needs access to such a journal.
  - Source: -9, -21
- **Every path (by hand, template, rule, API, import):** [Register a valuable and keep its history](../functions/documents.md#register-a-valuable-and-keep-its-history)
