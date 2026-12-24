# Functions: Documents, fields, files and search

Every path to each function (22.12.2026). How to use: [../functions.md](../functions.md).

## Creating and changing documents

### Create a new document (by hand, from a template, from another system)
- **Manually:** "Створити" in the documents section; pick a template (or an empty template: direction and type are chosen by hand); the form checks the subject, type and required fields before it lets you create.
- **Template:** a template presets type, direction, subject, files, parties, route, registration, mailing, access, tags and attributes; a template with a list of extra types lets the author pick the type.
- **Automation rule:** "Змінити документ" (modify document) applies a template, attributes, statuses and parties to a document that already exists (for example one created by an integration).
- **API:** `POST External/Documents` (CreateDocument; may carry files, plan items, parties, tags, specification rows); `GET External/Dictionaries/Templates` lists the templates the key may create from.
- **Import:** documents arriving from Вчасно, M.E.Doc and СЕВ ОВВ are created by the system, not by hand.
- **Grows into:** one-off manual document -> template -> rule that fills it -> integration that creates it.
- **Goals:** [How do we make everyone create documents the same way?](../goals/documents.md#how-do-we-make-everyone-create-documents-the-same-way) | [Documents fill in by themselves](../goals/documents.md#documents-fill-in-by-themselves)

### Allow or forbid documents without a template
- **Manually:** company settings -> general settings, option to create documents without templates (on by default).
- **API:** the same ban applies to `POST External/Documents`: a call without a template is refused.
- **Import:** documents created by the system from Вчасно, M.E.Doc, СЕВ ОВВ and public signing are not blocked, so incoming documents are not lost.
- **Grows into:** templates only -> every type has its template -> rules per template.
- **Goals:** [How do we make everyone create documents the same way?](../goals/documents.md#how-do-we-make-everyone-create-documents-the-same-way)

### Create and sign in one step
- **Manually:** the creation form offers "Створити і підписати" when the document has your own signature row; it needs a registrar or an automatic-registration journal; the signing window opens right after creation.
- **Template:** the template holds your signature row and the registration mode.
- **API:** `POST External/Documents` with plan items, then the signing actions on the task (see the signing index).
- **Grows into:** self-signed document -> template with the route -> rule that adds signers.
- **Goals:** [Create the document and sign it right away](../goals/signing.md#create-the-document-and-sign-it-right-away)

### Copy a document, also into another kind of document
- **Manually:** document menu -> "Скопіювати" / "Створити копію"; in the copy form pick another template; afterwards the form offers a link to the source; table rows (specifications) are copied too.
- **Template:** the copy is created by the chosen template; its values are taken only when it is the same template as the source's.
- **API:** no copy route; read the source and call `POST External/Documents`.
- **Grows into:** copy by hand -> template of the recurring document -> rule.
- **Goals:** [Make a new document like an old one](../goals/documents.md#make-a-new-document-like-an-old-one)

### Create a linked object from a document (document, task, chat, folder, valuable, letter)
- **Manually:** object menu -> create linked object; the "addition" link to the source is prefilled and can be changed (reply, alternative).
- **Automation rule:** a rule step can create a task for the document.
- **API:** `POST External/Documents` / `External/Documents/Tasks` / `External/Documents/Chats`, then `POST External/Documents/{DocumentId}/Links`.
- **Grows into:** linked objects by hand -> case package ("Пакет") -> template with linked tasks.
- **Goals:** [Everything about one case in one place](../goals/documents.md#everything-about-one-case-in-one-place)

### Change the card of a document (subject, description, type, parties, attributes)
- **Manually:** edit in the card ("Деталі"); before registration the owner and everyone with the edit right; each change is an event; amount and period of a registered document change in "Деталі" with the special right.
- **Template:** switching the template of an existing document asks which values may be refreshed.
- **Automation rule:** "Змінити документ" sets attributes, subject by formula, parties, status, registration mode.
- **API:** `PATCH External/Documents/{DocumentId}`; `PUT External/Documents/{DocumentId}/ExternalKey` sets your own key.
- **Grows into:** manual edit -> attribute rules ("who may edit") -> rule that fills it for everyone.
- **Goals:** [Correct a document - before or after registration](../goals/documents.md#correct-a-document---before-or-after-registration)

### Edit a document that is already signed or registered
- **Manually:** context menu -> request to open editing; the signers are asked and editing opens when all agree; the signers then re-sign; the right to edit can be switched on or off for participants.
- **API:** `POST External/Documents/{DocumentId}/OpenEditing`, then `POST External/Documents/Events/{EventId}/CloseEditing` or `.../RejectEditing` on the request event (in the API documentation, not in endpoints.md).
- **Grows into:** request by hand -> agreed text first, then signing.
- **Goals:** [Correct a document - before or after registration](../goals/documents.md#correct-a-document---before-or-after-registration)

### Block a document until a condition is met
- **Manually:** an open block on the document stops running the route; the controller or executor lifts it.
- **Automation rule:** action "Блокування документа"; a block tied to a rule row cannot be lifted by a non-administrator while rules run.
- **API:** `External/Documents/{DocumentId}/OpenBlocking` and `External/Documents/Events/{EventId}/CloseBlocking` (in the API documentation, not in endpoints.md).
- **Grows into:** block by hand -> rule with a condition -> required-fields discipline.
- **Goals:** [Required fields must be filled](../goals/documents.md#required-fields-must-be-filled)

### Reject (cancel) a document that is not registered
- **Manually:** document action "Відхилити документ"; the registration task and signing tasks close; undo by deleting the rejection event; not possible for a document in the trash.
- **Automation rule:** action "Відхилити документ" on drafts.
- **API:** `POST External/Documents/{DocumentId}/Cancel` (in the API documentation, not in endpoints.md).
- **Grows into:** manual rejection -> rule that rejects duplicates.
- **Goals:** [Stop a duplicate or outdated document](../goals/documents.md#stop-a-duplicate-or-outdated-document)

### Delete a document, restore it, delete for good
- **Manually:** "Видалити" moves it to the trash (status "Видалено"); "Відновити" and "Видалити остаточно" work from the trash; only the author deletes, within the company time limit.
- **Automation rule:** action "Видалити документ" (moves to the trash; cannot delete for good).
- **API:** `DELETE External/Documents/{DocumentId}`, `POST .../Restore`, `DELETE .../Final` (delete for good, irreversible).
- **Limits:** a document of a partner company (Intercompany), a public signing document and a registered or signed document whose content is locked cannot be deleted; a bulk delete reports the failures per document. File contents in the trash are purged after 14 days by default (a company setting), only for files marked deletable.
- **Grows into:** manual cleanup -> rule that clears duplicates -> integration that cleans its own documents.
- **Goals:** [A document vanished: find it, restore it, see who did what](../goals/documents.md#a-document-vanished-find-it-restore-it-see-who-did-what)

### Archive a registered document
- **Manually:** no menu item in the web app (the help also says there is no archive module): registered documents stay searchable.
- **API:** `POST External/Documents/{DocumentId}/Archive` and `.../NotArchive` exist (in the API documentation, not in endpoints.md).
- **Grows into:** filter "registered" in the list -> API archive for integrations.
- **Goals:** [Keep our own copy and keep documents for years](../goals/documents.md#keep-our-own-copy-and-keep-documents-for-years) (the help says there is no archive button; the API operation is not in the help)

### Send a document to participants, for acquaintance or further after registration
- **Manually:** document menu -> "Направити документ" (choose the kind of sending and recipients; one row per executor); recipient groups expand into people.
- **Template:** mailing block of the template, lockable.
- **Automation rule:** plan rows launched by a rule; the plan runs on its own after the previous stage.
- **API:** `POST External/Documents/{DocumentId}/Plans` (add a plan item); `POST External/Documents/{DocumentId}/OpenAccess`.
- **Grows into:** manual send -> mailing in the template -> rule table by document type.
- **Goals:** [The registered document reaches the right people by itself](../goals/documents.md#the-registered-document-reaches-the-right-people-by-itself)

### Hand a person's documents to another position (staff change)
- **Manually:** an authorized administrator picks the objects or the whole set and the target position; the transfer runs as a background job.
- **API:** opening the documents and tasks to the other position, without changing owners: `POST External/Positions/{PositionId}/OpenAccessToObjects` (OpenAccessToPositionObjects) (in the API documentation, not in endpoints.md), with the checks of [people-writes.md](../people-writes.md); changing the owner of all of them at once: not listed here - search the OpenAPI file.
- **Grows into:** one-off transfer -> successor access rules by position.
- **Goals:** [An employee leaves: hand their work to a successor](../goals/people.md#an-employee-leaves-hand-their-work-to-a-successor)

### Table part of a document (specification rows: goods, works, services)
- **Manually:** the document shows its tables; rows are added, edited, deleted and reordered in one batch; some columns can be hidden from outside participants; the type of table is set up in the directories.
- **Template:** the template picks the table types, so a new document already has empty tables; copying a document copies its rows.
- **API:** `POST External/Documents` accepts specification rows; `GET External/Documents/{DocumentId}/Specifications` and `POST .../Specifications/Rows` (in the API documentation, not in endpoints.md).
- **Grows into:** typed table in a template -> nomenclature directory -> integration that fills rows.
- **Goals:** not in the help

### Tags on documents, tasks and files
- **Manually:** field "Теги" in the card (type and press Enter); the filter includes or excludes tags; a sparkles button suggests tags by AI.
- **Template:** tags of the template go to new documents.
- **Automation rule:** action that adds or removes tags; AI tagging of new objects from marked categories.
- **API:** `PUT External/Documents/{DocumentId}/Tags` and `GET` (in the API documentation, not in endpoints.md); `Tags[]` in CreateDocument; filters `TagId` and `NotContainsTagId` in the lists.
- **Grows into:** free tags -> tidy tag directory -> AI categories -> rules that react to tags.
- **Goals:** [Group documents by project without folders](../goals/documents.md#group-documents-by-project-without-folders)

### Folders (a container object)
- **Manually:** create a folder from the creation window; the "Файли" section has a mode "Папки"; a folder can be copied and has its own access and registration conditions.
- **API:** `EntityType` 40 in the lists; no folder-specific route.
- **Grows into:** folder for a case -> tags as dimensions instead of one-folder trees.
- **Goals:** [Group documents by project without folders](../goals/documents.md#group-documents-by-project-without-folders) (the product owner: a tag is the folder)

### Links between documents and other objects
- **Manually:** tab "Зв'язки" -> "+ Зв'язок" (list or graph); reply and addition links; hierarchy parent-children; the package of linked objects feeds the tabs "Події", "Файли", "Задачі", "Доступ".
- **API:** `POST External/Documents/{DocumentId}/Links`, `GET .../Links`, `DELETE External/Documents/Links/{DocumentLinkId}` (user link types only).
- **Grows into:** links by hand -> linked-copy forms -> case package for reports.
- **Goals:** [Everything about one case in one place](../goals/documents.md#everything-about-one-case-in-one-place)

### Chats and messages inside objects
- **Manually:** "Комунікації" -> new chat with colleagues or a counterparty; own message can be edited; a message goes to chosen recipients or is a note.
- **API:** `POST External/Documents/Chats`; `POST External/Documents/{DocumentId}/SendMessage` / `AddNote`.
- **Grows into:** chat by hand -> messages from rules or integrations.
- **Goals:** [Start a chat with colleagues or a counterparty](../goals/notifications.md#start-a-chat-with-colleagues-or-a-counterparty)

### Favourites and watching
- **Manually:** star a document, task, event or file; switch on watching to get notifications about all actions; both marks are personal per position.
- **API:** filter `IsFavorite` in the lists; marking: not listed here - search the OpenAPI file.
- **Grows into:** personal marks -> saved filter "favourites".
- **Goals:** [Too many or too few notifications](../goals/notifications.md#too-many-or-too-few-notifications)

### Access to a document: work group, open access, guest link
- **Manually:** the work-group chip in the card; "Відкрити доступ" adds people with a message; a guest link lets an outside person work without an account; each participant can leave or be closed out.
- **Automation rule:** access by journal or hierarchy is opened automatically.
- **API:** `POST External/Documents/{DocumentId}/OpenAccess`, `.../OpenGuestAccess`, `GET .../Accesses`.
- **Grows into:** share by hand -> journal read right -> access rules by position.
- **Goals:** [Give a colleague or an outside contact access to a document](../goals/people.md#give-a-colleague-or-an-outside-contact-access-to-a-document)

## Lists, card and correspondence

### Find documents with filters and saved selections
- **Manually:** "Документи" -> "ФІЛЬТРИ" (direction, type, journal, parties, status, access, attributes, amount, dates, tags, signing); categories such as "Очікують мій підпис"; personal "Мої фільтри" (blue plus); the state is kept in the address, so back returns to the same row.
- **API:** `GET External/Documents` with the same filters; paging by `LastId`, 25 rows per page.
- **Grows into:** one-off filter -> saved filter -> integration that polls changes (`GET External/Documents/Changes`).
- **Goals:** [My usual selection in one click](../goals/documents.md#my-usual-selection-in-one-click) | [Find a document quickly](../goals/documents.md#find-a-document-quickly)

### Export the document list to Excel
- **Manually:** document list -> Excel export: the first 300 documents of the current filter go to Documents.xlsx; sortable by date, status, executor, files.
- **API:** `GET External/Documents` gives the same rows in pages without the 300 limit.
- **Grows into:** monthly register by hand -> API sync to accounting.
- **Goals:** [A list of documents in Excel - a register for the accountant](../goals/documents.md#a-list-of-documents-in-excel---a-register-for-the-accountant)

### Download documents with their signature files (archive)
- **Manually:** one document: "Повний архів документа" from the card; many: "Завантажити архів документів" for the current filter, or choose documents (up to 100 at once, built in the browser).
- **API:** `GET External/Documents/Archive` (in the API documentation, not in endpoints.md): by filter, one folder per document, paged.
- **Grows into:** one-off download -> periodic API archive for the auditor.
- **Goals:** [Download a document with all signatures](../goals/documents.md#download-a-document-with-all-signatures)

### Sign several documents from the list
- **Manually:** in the list switch to selection, "Вибрати всі" or tick rows, then sign; with one position it is filled in automatically.
- **Grows into:** one at a time -> bulk signing.
- **Goals:** [Sign many documents at once](../goals/signing.md#sign-many-documents-at-once)

### Open the card of a document or task
- **Manually:** the card has tabs for details, events, files, tasks, links and access; the card PDF refreshes when the main details change; a copy of the link opens the object; a transition from search shows the found file.
- **API:** `GET External/Documents/{DocumentId}` (document), `.../Files`, `.../Parties`, `.../Plans`, `.../Links`, `.../Accesses`.
- **Grows into:** reading by hand -> change feed for an external system.
- **Goals:** [Everything about one case in one place](../goals/documents.md#everything-about-one-case-in-one-place)

### Sort out incoming actions ("Розібрати") and read correspondence
- **Manually:** section "Комунікації" with undone and all actions; mark done, keep important items, filter by employee, contact, tag, date, kind; "/chats" jumps to a conversation by correspondent; a draft chat is separate from existing chats.
- **API:** `GET External/Documents/Events` (events by filter); `PUT External/Documents/Events/MarkAsRead` and `.../ChangeIsWorkOut` (in the API documentation, not in endpoints.md).
- **Grows into:** manual sorting -> saved filters -> notifications by rule.
- **Goals:** [How do I get through a pile of unread quickly?](../goals/notifications.md#how-do-i-get-through-a-pile-of-unread-quickly) | [Where do I see everything that came to me?](../goals/notifications.md#where-do-i-see-everything-that-came-to-me)

### Events history of a document
- **Manually:** tab "Події": chronological history; "Показувати деталі змін" shows which parameters changed; filter by event kind.
- **API:** `GET External/Documents/Events`; history of company changes is also searchable by the administrator.
- **Grows into:** audit by hand -> reports on who did what.
- **Goals:** [A document vanished: find it, restore it, see who did what](../goals/documents.md#a-document-vanished-find-it-restore-it-see-who-did-what) | [Who did what and when](../goals/control.md#who-did-what-and-when)

## Fields, lists and directories

### Own fields (attributes) of documents and other records
- **Manually:** "Довідники" -> "Атрибути": types text, number, fraction, date, checkbox, custom list, system directory (including a link to another document); who may edit, editing conditions, value filter by formula; type changes only while no value exists.
- **Template:** attributes are added to a template with their own editing rules.
- **Automation rule:** "Змінити документ" sets attribute values; conditions read them.
- **API:** `GET External/Dictionaries/Properties`; attribute values are in the document; `POST External/Properties`, `PUT`/`DELETE External/Properties/{PropertyId}`, `.../Active`; attribute groups `External/PropertyGroups` (in the API documentation, not in endpoints.md).
- **Import:** dictionary import also carries attributes.
- **Grows into:** a field in the card -> template -> rule on the value -> custom table and function.
- **Goals:** [Add our own fields to documents](../goals/documents.md#add-our-own-fields-to-documents) | [Only certain people may change a field](../goals/documents.md#only-certain-people-may-change-a-field)

### Pick values from a list (custom lists)
- **Manually:** "Довідники" -> "Користувацькі довідники": values added and deactivated, a default value, "Атрибути значень" (facts on each value), cascading choice by parent value.
- **Template:** a list attribute with a default value.
- **API:** `GET External/Dictionaries/CustomDictionaries` and `.../{CustomDictionaryId}/Values`; `POST/PATCH/DELETE External/Dictionaries/CustomDictionaries` and `.../CustomDictionaryValues`; `PUT External/CustomDictionaries/{CustomDictionaryId}/Active`, `External/CustomDictionaries/Values/{CustomDictionaryValueId}/Active` and `.../Default` (in the API documentation, not in endpoints.md).
- **Import:** `POST External/Dictionaries/Import` loads lists and values.
- **Grows into:** short list -> cascading lists -> table with several columns.
- **Goals:** [Pick values from a list instead of typing](../goals/documents.md#pick-values-from-a-list-instead-of-typing)

### Custom tables and functions for conditions
- **Manually:** "Довідники" -> custom tables (columns, rows, which rows take part in calculation) and custom functions (yes/no or the value of a column from matching rows).
- **Automation rule:** a function is used as a field or formula in rule conditions and in the "who signs" choice.
- **API:** `GET External/CustomTables`, `GET External/CustomTables/{CustomTableId}/Rows`, `GET External/CustomFunctions`; creating, changing, copying, switching off and deleting tables, rows and functions (in the API documentation, not in endpoints.md).
- **Import:** rows can be loaded through dictionary import.
- **Grows into:** one rule -> "one table instead of dozens of rules".
- **Goals:** [One table instead of dozens of rules](../goals/control.md#one-table-instead-of-dozens-of-rules)

### Nomenclature (goods, works, services)
- **Manually:** "Довідники" -> "Номенклатура": tree of groups, items with code, unit, tax rate, base price; archive instead of delete; "Скачати шаблон" and "Імпорт" of an Excel file by code (a second load updates, not duplicates).
- **API:** `GET External/Dictionaries/NomenclatureGroups` and `.../NomenclatureItems`; `POST`, `PATCH` and `DELETE` of groups and items (`External/Dictionaries/NomenclatureGroups/{NomenclatureGroupId}`, `.../NomenclatureItems/{NomenclatureItemId}`), `POST External/Dictionaries/NomenclatureItems/Import` (in the API documentation, not in endpoints.md).
- **Import:** Excel import in the directory; or dictionary import by batch.
- **Grows into:** catalogue by hand -> typed table in the document -> feed from accounting.
- **Goals:** not in the help

### Types of documents, valuables, mail, contacts, storage places, custom statuses
- **Manually:** "Довідники": types of documents, valuables and e-mails, contact types, storage places, and "Кастомні статуси" (own stage names such as "На оплаті" shown as a badge and usable in filters).
- **Template:** the template fixes the document type (and a list of extra types).
- **Automation rule:** "Змінити документ" sets a custom status.
- **API:** `External/DocumentTypes` and `External/EMailTypes` - list, create, change, switch off and delete; `GET External/MaterialValuableTypes`, `GET External/Locations`, `GET External/Dictionaries/CustomStateTypes`, `.../ContactTypes`; writes of valuable types, storage places, contact types and custom statuses (in the API documentation, not in endpoints.md).
- **Grows into:** statuses by hand -> status set by rule -> status in reports.
- **Goals:** [Show the real stage of a document](../goals/documents.md#show-the-real-stage-of-a-document) | [Track contract amounts and validity dates](../goals/documents.md#track-contract-amounts-and-validity-dates)

### Tidy tags: rename, merge, archive, export
- **Manually:** "Довідники" -> "Теги": rename, deactivate to "Архів", delete, mark AI categories with a hint for the AI, export to XLSX; "Замінити" moves one tag to other tags in all documents, tasks and files and deletes the source.
- **API:** `GET External/Dictionaries/Tags`, `GET External/Tags`; `POST/PATCH/DELETE External/Dictionaries/Tags`; `PUT External/Tags/{TagId}/Active` (in the API documentation, not in endpoints.md); merging tags: not listed here - search the API documentation.
- **Import:** tags can come with dictionary import.
- **Grows into:** free tags -> tidy directory -> AI categories.
- **Goals:** [Group documents by project without folders](../goals/documents.md#group-documents-by-project-without-folders)

### Load directories from Excel or from another system
- **Manually:** the organization structure and the counterparties screens have "download template" and "upload"; the file is read in the browser; the nomenclature has its own template.
- **API:** `POST External/Dictionaries/Import` (batch of up to twelve kinds of records, linked by your own keys); one record at a time through `External/Dictionaries/{Resource}` (in the API documentation, not in endpoints.md).
- **Import:** Excel for structure, counterparties, nomenclature.
- **Grows into:** one-time upload -> periodic sync from accounting or HR.
- **Goals:** [Load existing lists instead of typing](../goals/intake.md#load-existing-lists-instead-of-typing) | [Keep counterparties, employees and structure in sync with our system](../goals/intake.md#keep-counterparties-employees-and-structure-in-sync-with-our-system)

### Directory changes reach all users by themselves
- **Manually:** a changed directory appears in every open browser and on mobile without reload; the history of directory changes is a screen of its own.
- **API:** not listed here - search the OpenAPI file.
- **Goals:** not in the help

## Files

### Attach or create a file in a document
- **Manually:** tab "Файли" -> "+Файл": from the device, from files already in Schrift, or "Створити" (image from the clipboard, Word, Markdown, HTML); signable files and supporting files ("Додаткові файли") are separate.
- **Template:** template files (filled by content fields) go into every new document.
- **API:** `POST external/file-storage` (upload), then `POST External/Documents/{DocumentId}/AddFiles`; `GET .../Files`; `GET external/file-storage/{FileGuid}/file` downloads.
- **Import:** files from a counterparty arrive through the guest link; mail attachments through the mailbox.
- **Grows into:** manual attach -> template files -> integration that attaches originals.
- **Goals:** [Attach or create a file right in the document](../goals/documents.md#attach-or-create-a-file-right-in-the-document) | [Which files are signed and which are just for reference?](../goals/documents.md#which-files-are-signed-and-which-are-just-for-reference)

### Versions of a file and accepting changes
- **Manually:** button "Версія" adds a new version; versions are "поточна" (current), "на розгляді" (under review), "відхилена" (rejected); the owner of the current version accepts or rejects; the sidebar "Версії" and a compare mode show the differences.
- **API:** `PUT External/Documents/Files/{FileId}` with `MainFileId` for a new version; `DELETE .../Files/{FileId}/Version` deletes one old version; `PUT .../Files/{FileId}/AcceptFile`, `.../AcceptMainVersion`, `.../RejectVersion` (in the API documentation, not in endpoints.md).
- **Grows into:** versions by hand -> agreed text before signing -> compare before signing.
- **Goals:** [Edit a contract file together, without breaking the wording](../goals/documents.md#edit-a-contract-file-together-without-breaking-the-wording)

### View, edit and download a file
- **Manually:** preview by double click; Word opens in the built-in editor, Markdown and HTML in their editors; menu "Скачати": print form, PDF with or without stamps, original file; group actions "Відкрити доступ", "Скачати", "Видалити".
- **API:** `GET external/file-storage/{FileGuid}/file` (raw bytes).
- **Grows into:** view -> edit with content fields -> stamps and signed PDF.
- **Goals:** [Look at files without downloading them](../goals/documents.md#look-at-files-without-downloading-them) | [Send a colleague a link to a file](../goals/documents.md#send-a-colleague-a-link-to-a-file)

### Place signature, seal and QR stamps on the PDF
- **Manually:** in the viewer "Змінити розташування штампів": drag stamps and choose pages; the placement is saved; PDFs for download get the stamps.
- **API:** `PUT External/Documents/Files/{FileId}/StampLayout` (in the API documentation, not in endpoints.md).
- **Grows into:** default stamps -> per-file layout.
- **Goals:** [Where does the signature stamp appear on the PDF?](../goals/signing.md#where-does-the-signature-stamp-appear-on-the-pdf)

### Section "Файли": one list of files of all objects
- **Manually:** main menu "Файли": filters "Мої файли", "На розгляді", "Видалені"; mode "Папки"; the page address keeps the filter.
- **API:** `GET External/Documents/{DocumentId}/Files` per document; the files of all objects at once: not listed here - search the OpenAPI file.
- **Grows into:** file search -> folders.
- **Goals:** not in the help

### Trash for files and protection of files
- **Manually:** a deleted file goes to the trash ("Показати видалені"), "Відновити" brings it back; "Видалити файл з кошика" deletes it for good; file contents in the trash are purged after 14 days by default (a company setting), only for files marked deletable; uploads are checked by antivirus, an infected file is blocked.
- **API:** `DELETE External/Documents/Files/{FileId}`; `PUT External/Documents/Files/{FileId}/Restore` (in the API documentation, not in endpoints.md).
- **Grows into:** manual cleanup -> company term of trash protection.
- **Goals:** [Is it safe? Will my text be lost?](../goals/documents.md#is-it-safe-will-my-text-be-lost) | [A document vanished: find it, restore it, see who did what](../goals/documents.md#a-document-vanished-find-it-restore-it-see-who-did-what)

### Encrypt the company's documents
- **Manually:** the company starts encryption or decryption in company settings; keys live with the company's own agent; some features (AI tags, the full document archive) are limited in an encrypted company.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one company key -> agent on the company's own server.
- **Goals:** [Nobody, not even the vendor, can read our documents](../goals/people.md#nobody-not-even-the-vendor-can-read-our-documents) | [Install the encryption agent](../goals/intake.md#install-the-encryption-agent)

## Search and analytics

### Search everything you may see (global search)
- **Manually:** the search window over the whole app: documents, tasks, chats, valuables, folders, letters, calendars, actions and files; hints, history of queries, filters, a card of the chosen result; a word of 3 or more letters matches inside words; for several words the option "Шукати за будь-якою частиною слова"; voice input.
- **API:** `FulltextSearchString` in `GET External/Documents`, `.../Tasks`, `.../Events`; each row says which words matched.
- **Grows into:** search -> saved filter -> the answering AI over the same search.
- **Goals:** [Find a document quickly](../goals/documents.md#find-a-document-quickly) | [Find what I discussed with a certain person / an old message](../goals/notifications.md#find-what-i-discussed-with-a-certain-person--an-old-message)

### Search inside file text
- **Manually:** switched on by tariff (file content search); extracted text of uploaded files joins the company index; results show where the word was found.
- **API:** `GET External/Documents` with `FulltextSearchString` (rows mark `FileText` matches).
- **Grows into:** search by name -> search by content.
- **Goals:** [Find a document quickly](../goals/documents.md#find-a-document-quickly)

### Dashboards and own charts
- **Manually:** an analyst creates, saves and copies dashboards from widgets and filters within read and edit rights; indicators come from analytical cubes and lead from a group to the documents and tasks behind it.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** one chart -> a management dashboard.
- **Goals:** [My own report or chart for the management](../goals/control.md#my-own-report-or-chart-for-the-management)

### Reports: reading speed, task execution, created objects, Score
- **Manually:** section "Звіти": "Прочтение действия", "Исполнение задач", "Созданные объекты" by department and period; "Score" rates positions monthly with awards, "Мій SCORE" for the employee; export of the results.
- **API:** the reports: not listed here - search the API documentation; the Score weights: `GET External/QualityScore/weights`, `PUT` of the same address (all five weights are replaced) (in the API documentation, not in endpoints.md).
- **Grows into:** report by hand -> rule that watches deadlines.
- **Goals:** [How on time does each person work](../goals/control.md#how-on-time-does-each-person-work)

## Valuables

### Register a valuable and keep its history
- **Manually:** "Цінності" -> "Створити": type, storage place, responsible employee, scans or photos; it gets a number from a journal that allows valuables; the card shows the history of transfers.
- **API:** `GET External/Documents/MaterialValuables`, `External/MaterialValuableTypes` and `External/Locations` (in the API documentation, not in endpoints.md); `EntityType` 30 in the lists.
- **Grows into:** a register by hand -> transfers with confirmation -> inventory.
- **Goals:** [Where are the seals and original contracts?](../goals/documents.md#where-are-the-seals-and-original-contracts) | [Keep track of company valuables](../goals/control.md#keep-track-of-company-valuables)

### Hand over, accept, write off a valuable
- **Manually:** transfer creates a task for the receiver who accepts or refuses; a transfer can be planned and confirmed by a named person first; a write-off needs a plan and, where set, a confirmer; the company owner may write off without extra confirmation.
- **API:** `POST External/Documents/{DocumentId}/MaterialValuables/Transfer/Send` (in the API documentation, not in endpoints.md).
- **Grows into:** transfer by hand -> confirmation chain -> write-off plan.
- **Goals:** [Keep track of company valuables](../goals/control.md#keep-track-of-company-valuables) (write-off plan: not in the help)

### Inventory of valuables
- **Manually:** a manual inventory creates a task for the checked position, which confirms each valuable; it can be finished only when all current valuables are confirmed.
- **Automation rule:** a schedule in company settings starts it by itself: frequency (quarter, year; year by default) and day of month; zero switches it off.
- **API:** not listed here - search the OpenAPI file.
- **Grows into:** yearly inventory -> quarterly inventory by department.
- **Goals:** [Keep track of company valuables](../goals/control.md#keep-track-of-company-valuables)
