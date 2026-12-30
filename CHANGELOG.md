# Changelog

## 2.1.7 - 2026-12-30

- "Створити і підписати" with the company's stage control: the button is hidden while an earlier stage before your row is unsigned. It is not on production yet; the record says what a person sees today.
- No "Підписати" button in a document: the record now names the company setting behind it.

## 2.1.6 - 2026-12-30

- The places still marked "not verified" are filled in from the code: calendar, signing, letters, valuables, counterparties, people, files, search, automation and the API.
- Connecting Claude and ChatGPT: the steps follow the current pages of both; who adds the connector in a Team, Enterprise or ChatGPT workspace, and which ChatGPT plans OpenAI names.
- Removing the connector in Claude or ChatGPT leaves the key in Schrift: delete it there.
- Unsigned rows sent to a blocked or deactivated partner stay and wait: recall them.
- The number of a deleted valuable goes to the next one if it was the last.
- Dropped: a signature and an approval for one position as a typical cause of rules stopping by themselves.

## 2.1.5 - 2026-12-30

- Fields in a template's file: a field without a value shows its own name in the document, unless "Не показувати назву, якщо значення немає" is ticked; a new ready field "Власник документа: email авторизації".
- An ERP or another program can take a file with signature stamps as one ready PDF: now said in plain words.
- The order of chats: pinned ones are dragged into the order you need, on the phone too; the rest go by the latest events.
- The phone app does not create documents, only tasks, chats and meetings.
- What the refusal `Exceptions.CurrentEmployerOwnerCanDoItOnly` means.

## 2.1.4 - 2026-12-30

- The coming block for an overdue payment in two stages: 30 days of reading, then only payment, users and the archive until the payment. What changes for employees, guests, public signing, calls, meetings and the archive. It is not on production yet; the records say what a blocked company sees today.

## 2.1.3 - 2026-12-30

- What a new company finds in its directories: document, e-mail, valuables and contact types and storage places.
- The number of values in an own list, of rows in a table and of records in these directories is not limited.
- The phone and desktop apps pick up directory changes by the same signal as the browser, and on return to the app.
- "Історія змін" gets its record together with the change.
- The encryption agent: the image is built for amd64 only; the advice on a Mac, server size and place is marked as the help center's.
- Own server: the product offers no such installation; terms are asked with the Enterprise request.

## 2.1.2 - 2026-12-30

- The phone and desktop apps are described from the app itself: the tabs at the bottom, the menu behind the company logo, what needs a computer, when an update is offered and what happens below the lowest supported version.
- Corrected: "Ще компанії" and "Ще посади" on the phone are the buttons that show the rest of a list longer than three, not sections of the menu.
- An organization created by hand is refused, too, when its code repeats an active organization or counterparty of the same country.
- Several positions ticked together: lists open by the rights of all of them, an action inside a document needs the right of the position it goes from. At the first entry all current positions are ticked.
- Switching off free communication or free tasks takes back nothing already sent; the rules are checked when something new is sent.
- Also filled in: what a department rename leaves unchanged, limits on renaming positions and employees, choosing an employee without an account in a card field, repeated invitations, reopening a closed personal chat.

## 2.1.1 - 2026-12-30

- Signing on the phone is described from the app itself: a simple signature, a key file and four cloud keys work; a token, a "Тільки КЕП" row and signing several documents in one pass need a computer; the refusal is in the app too.
- A token asks for the PIN for every document signed separately; several documents ticked in the list are signed with one entry.
- Switching off the one-font setting does not bring former facsimiles back.

## 2.1.0 - 2026-12-30

- The assistant changes the company setup itself again: rules, templates and their routes, journals, roles, people and positions, company settings and data loading. It shows a preview with the numbers and the way back, writes only after your "yes" and reads the object back. In 2.0.0 it only gave the steps.
- A question about the setup now starts with the order of a change: what is under way, a trial on one document, the way back. This also covers a rule that does something nobody wanted, and questions of an integrator about the API.
- New record: several signatures in one signature file ("Поєднувати підписи"). The next signature joins the latest suitable file, whatever the setting of the earlier rows.
- New: a PDF with signature stamps through the API, `DownloadStampedDocumentFile`.
- Corrected: "Скасовувати підписи, щоб зберегти етап" does not move back a row that already stands at or after the last signed stage, even with "Захищений"; a "До виконання" row with a stage in "Процес підписання" holds registration until its task is closed, with any outcome; after a change of the template the files of the old one may stay, so check the list; recalculating a rule performs all its actions on old documents too; which rows of a registered document stay when a rule no longer fits; who gets a reply or a quote; storage counts every copy of a file; which copies of the encryption keys restore the data.

## 2.0.0 - 2026-12-29

- The knowledge about Schrift is rebuilt: 316 records, one file per thing a person wants to do. Each record is complete in itself: steps, conditions, what happens to others, how to take it back. The assistant opens the record instead of a search hit. The former maps of goals, functions and controls are replaced by the records and their index in `SKILL.md`.
- Company setup is advice only in this version: for rules, templates and their routes, journals, roles and the access they give, people and positions, company settings and data loading the assistant explains the change and gives the steps, but does not write it. Work on one document or task goes on as before.
- `help-search` names the records that fit and shows the best sections of the help center whole.
- The command `check-answer` is removed.
- The address of the repository, the name of the skill and the settings file have not changed: update as usual, no new login is needed.

## 1.7.20 - 2026-12-27

- New: a map of controls, `controls.md`. For the fields, checkboxes, buttons, settings and statuses of the frequent situations it says why each is there, who sees it and when it is inactive, every way it changes, what it affects and what it does not, and what to press next. It is entered from the situation ("nobody signs") or from the place on the screen; it does not cover every control of Schrift.
- The goals and functions link to the controls they are made with, and the controls to each other.
- Corrected after comparing with the product: a signer is added to a registered document by "Надіслати документ"; an accepted result closes the task; a reminder notifies only its executor and only when a time is set; there is no undo in "Комунікації"; browser notifications come only for reminders, calls and an e-mail that was not sent; the search line of "Комунікації" and the search inside files; the manual rules of who may write to whom work while the free exchange is off.
- After 24 questions the notes had not seen, corrected (these corrections themselves were not run again): do not check a personal guest link yourself, the first visit is the client's; the support chat is only the owner's; how the unsaved text comes back; where "Відкликати" of a report is; how an overdue task looks; tasks you gave are in "Контрольні"; an active personal chat is not opened to a third person; the globe icon is not a mark of a message; what to do when login fails.
- Conditions moved into the steps they limit (who sees the button, which right it needs, when it is inactive, what it does not do), so that they stay in a retold reply. Corrected on the way: who may allow a change of a signed document and how a signature is removed; who sees a file sent to a document; tags; what stays after an assignment ends; the name of the daily e-mail about today's tasks; where the mail check icon and the external communications of an organization are.
- After another 21 questions the notes had not seen, corrected (these corrections themselves were not run again): to whom the step after linking opens access; hidden participants when a meeting time is chosen; which roles are ticked when powers are delegated; what the full archive of a document holds and how to take all files; "Сторони" when a counterparty is deleted; where the number and date of registration are typed; how to withdraw an invitation to a meeting; an event created through the API has no video meeting.
- Every step "by hand" in the functions was read against the product for what the screen does not say: what is already ticked, who else sees or gets it, what does not happen by itself, what cannot be undone. The conditions that make a person miss the goal or harm somebody are now in the step itself. Corrected on the way: rows of a route go in turn only with "Автонаправлення"; the task list has no export to Excel; mailings to clients are not available to companies; people in "Доступ до документа" see a draft at once; a write-off of a valuable needs no plan; meetings that were already in the Microsoft calendar do come into Schrift; the identification by КЕП is asked at every new sign-in; a key with another code does not sign; another person can take the role of an owner off 14 days after a new assignment to that position, not after the absence alone.

## 1.7.19 - 2026-12-26

Every statement of the skill was compared with the product.

- Corrected: names of menu items and buttons, who may do what, time limits, and many places that said "cannot" or "only" where a way exists: a signature can often be taken back, an invitation can be cancelled, the trash is emptied after about 30 days, "Аналітика" is open to everybody by default.
- New notes: "I signed by mistake"; what is on the screen; what an AI key is refused; loading dictionaries from Excel moved to its own file.
- After 24 questions the notes had not seen, corrected (these corrections themselves were not run again): where the checkbox for the text of files is, how to start editing Word, the Excel export of documents, who assigns a new owner, what happens after the signer is replaced, where a guest link is switched off.
- New command `check-answer`: puts next to each sentence of a draft reply what the notes and the help say about it. The assistant runs it before a reply that says "cannot", "only" or names a step.
- `SKILL.md` is shorter: repeats and contradictions removed.

## 1.7.18 - 2026-12-26

- Corrected: who receives invoices is changed by a person with the right to change the company settings, not payments.
- A message to colleagues: where to see who has read it, and who will not get it.

## 1.7.17 - 2026-12-26

- What the person does themselves is told as "left for you to do", not as done; a list is not promised before it is there.
- A place to check something is named only when a source shows it: Schrift has no screen of who already has two-factor login.
- Our own copy of the documents: the button downloads a zip at once, the list of finished copies is a separate thing.
- A push comes only to a phone with the app installed and logged in.

## 1.7.16 - 2026-12-26

- "Set everything up like everybody has it": the assistant says there is no ready setup and asks what must work first.
- New notes: starting a new company; what Schrift support can see.
- Saving over a file, marked changes, text on photos: the limits are said together with the way.

## 1.7.15 - 2026-12-26

The conditions of a way - a right, a setting, a tariff, a time limit - reach the person together with the way.

- Notes on the most frequent goals begin with one short line marked "(say all of it)"; the assistant says every item that applies, and `help-search` always shows the line complete.
- When the person asks what to hand over to their programmer, the first reply gives the whole list and still asks about the goal.
- An API key and a webhook are explained in plain words.
- An empty answer of the company's data is told as "I do not see it with my key", with who can check it.
- Corrected: a template fills nothing in a document created through the API; the external API is part of the ordinary tariffs, an individual one may differ.

## 1.7.14 - 2026-12-26

The person gets everything their programmer must know, in one list.

- Connecting a CRM or another system, and webhooks: one ready list for the programmer - address, key, request limit, no duplicates, what a template does not do, webhook signatures and repeats. The assistant gives it whole.
- `help-search` shows such a list complete.
- Tariffs: the external API is part of the ordinary tariffs, Free included; an individual tariff may differ, and a blocked company is refused.

## 1.7.13 - 2026-12-26

- `help-search`: words that only begin alike ("контрагент" and "контроль") no longer bring each other's translations.

## 1.7.12 - 2026-12-26

The search finds the needed note more often.

- `help-search` translates the search words: a Ukrainian or Russian word also finds its English names and synonyms in the notes (`references/search-translations.md`). A note that has more of the words goes higher.
- After the first five notes it names five more, one short part of each.
- Webhooks: the receiver verifies the signature of every message; the calls back to Schrift have the company request limits.
- Search first, then open a help article: the article alone lacks the limits and corrections of the notes.

## 1.7.11 - 2026-12-26

The search shows the part of the note that the answer depends on.

- `help-search` shows more of the notes: the best one almost whole, up to 2500 characters, the others up to 1500 instead of 900.
- A long paragraph is shown in part, by sentences, instead of being skipped; sentences with a ban or a condition go first, lines that only link to other files go last.
- Integrations: the external key of a document does not protect from duplicates, the `Idempotency-Key` header does; the same webhook event may come twice, the receiver drops repeats by `webhook-id`.
- Incoming documents: the sender, the sender's number and the sender's date are required.

## 1.7.10 - 2026-12-25

The search finds the right note of the skill and shows it first.

- `help-search` prints the notes of this skill before the help center and shorter parts of both, so that a cut output still shows the notes.
- Every note has search words in Ukrainian and Russian (`references/search-words.md`): the notes are in English, people ask in their own language.
- Each practice of `best-practices.md` is found as a note of its own; the lists of links (`goals.md`, `functions.md`) no longer take places in the result.

## 1.7.9 - 2026-12-25

What the assistant got wrong in practice, checked against the product and written where a "how do I" question looks for it.

- Three new lessons from practice: one refused record rolls back the whole `ImportDictionaries` package, and additions run before changes and deletions; changing an employee's login e-mail when they belong to a second company; why the old approver stays after an attribute changed. The lesson about the stage of a plan row is updated for the release of 22.12.2026.
- Signing: a signing deadline notifies nobody, only "До виконання" tasks send one message; auto-routing switches off when given signatures are broken; "Вибрати все" takes only the documents shown; when no key is needed and what to offer instead of the mobile app.
- Documents: by default the QR code is shown only with one signature; the read right in a journal opens drafts too, and the access level still counts; the data backup is not a copy of the company; a reply is linked with "У відповідь".
- People: a lost phone in two steps; who has not been active and who cannot be deleted; who needs an invitation; where the photo and where the phone number is changed; what to check before SSO.
- Control: the rights for "Аналітика" and for creating dashboards corrected; no promise of a scheduled report; the register of valuables.
- Exchange with M.E.Doc: the read-only mode is the one case when two systems receive for the same ЄДРПОУ, with its limits.
- Import: records entered by hand have no key and are duplicated; how to estimate a load of thousands of files; the example rows of the Excel template must be deleted, one wrong row cancels the whole file; the pace of loading the history from Вчасно.
- Lists: which documents wait for whose signature and who refused - by the signature conditions of the filter, not by the document status.
- Integrations: a template does not fill a document created through the API, the program sends the route rows itself; the position that receives letters from СЕВ ОВВ; the documents ПТАХ received earlier can be loaded for a period.
- Corrected: a mailbox in Gmail is connected by an app password only, sign-in with Google is not offered; a deleted document leaves the trash by itself after about 30 days (one practice still said it stays until someone deletes it).
- An empty answer is not a fact about the company; an API key is not tied to the chat; a department row of the Excel template needs its organization; what happens to a letter the mail server refused; signing tasks are in "Задачі" too.

## 1.7.8 - 2026-12-25

One search for the help center and the notes of this skill, and a check of the reply against its sources.

- New command `schrift.py help-search <words>`: up to 5 sections of the Ukrainian help center with their addresses and up to 5 notes of this skill; a note based on one of the articles found moves up. No key needed. The help center is cached for a day; when it cannot be refreshed, an older copy is searched and the reply says so; with no copy only the notes are searched, with a warning.
- "Questions about how to do something", step 4: the assistant starts with this search and chooses the words itself instead of pasting the person's phrase.
- "How to answer", new step 9: before sending, every statement about how Schrift works is matched to the line it rests on, and that line is reread for a condition, an exception or a limit; a statement without a source is left out or called not confirmed.
- Corrected: the archive of documents in the company account holds every document of the chosen period with its signature files, not only the signed ones; correspondence, tasks and settings are not in it.
- Corrected: the note about overdue marking no longer says that nothing is sent about a deadline; the executors of a "До виконання" task get one message about 15 minutes before it.

## 1.7.7 - 2026-12-25

Facts about people and positions moved to where a "how do I" question looks for them.

- Goals, "Same position, new person": the new staff assignment starts later than the old one ends; the same date and time in both is refused. The order of the steps, an example, and a link to `people-writes.md`.
- Goals, "Set up departments and positions": a new position at once has the basic roles, registration in every active journal of its department and two-way messages with the department's positions; a position of a legal structure gets none of this.
- Goals, "Many people at once" and the exchange with an HR system: neither the upload nor the import sends invitations; each person is invited separately and needs an e-mail and an assignment in effect.
- Blocking an employee stops the employee's API keys at once; they are not deleted and work again after the block is lifted.

## 1.7.6 - 2026-12-25

- Goal "Can support see our company?" reworded: when support can enter a company, when it cannot, and where to ask for details.

## 1.7.5 - 2026-12-25

Two everyday requests described to the end.

- New goal "Whoever takes it first does it": one group task, "Взяти собі" to take it, "Повернути в групу" to give it back; the deadline does not return it by itself, and changing the executor by hand replaces the whole group.
- One signer chosen among the counterparty's contacts: "Лише один результат" picks one for the whole document, the main contact first, then the first by name; a counterparty without a suitable contact gets no signature row, with an error in the rule journal by default and without one when the action is set to be skipped.

## 1.7.4 - 2026-12-25

Checks before changing people, positions and departments through the API.

- New file `references/people-writes.md`: which change a person needs (a new holder of the same position, a temporary cover, a closed position, access closed at once), then checks for each write to assignments, positions, employees, departments and organizations. Among them: `UpdateAssignment` without `AssignmentEndDate` makes a fixed-term assignment open-ended; `UpdateEmployeeLock` without `IsLockedOut` restores the access; a deactivated position keeps its open tasks; a department moves only when its organization is sent too.
- The same file describes opening a position's documents and tasks to another position (`OpenAccessToPositionObjects`): it is not a transfer, personal chats need their own yes, one process runs in a company at a time, and the result is read from the process.
- `SKILL.md`, "Checks at the moment of a change", sends every change of people or structure to this file.
- Corrections: blocking an employee and opening a position's objects now name their API routes; "Змінити доступ до об'єктів" is open by default to "Власник" and "Адміністратор", not to "Адміністратор підрозділу"; a new person on the same position needs no handover.
- `tests/api_operations.txt` is refreshed from the published documentation.

## 1.7.3 - 2026-12-24

Facts checked against the server, a way to search the API documentation, and lessons from practice.

- New command `schrift.py api-search <words>`: searches the published OpenAPI documentation (docum, file storage, webhooks) by path, operationId, summary and tag, every word required, and lists separately the operations that match only by their description. The documentation is cached for a day; when it cannot be refreshed, an older copy is searched and the reply says so; with no copy at all the command ends with code 14 (`API_DOCS_UNAVAILABLE`) and the assistant says it could not check, never that the API cannot do it. "How to answer", steps 7 and 8, use it before "the API cannot do it" and before offering "Set it up?".
- New option `request post --idempotency-key KEY`: a repeated create with the same key returns the first answer instead of creating again; the reply notes a replay. `endpoints.md` describes the rule (12 creating operations, 24 hours, 422 `IdempotencyKeyReused`, 409 `IdempotencyKeyInProgress`).
- All "(after the release)" marks are removed: every operation of `settings-writes.md` and the function files is open in the API. A 404 or 405 answer now just means the route is not open on that server.
- `settings-writes.md`: checks for the remaining writes (e-mail template languages, table types, the spam threshold, attribute groups, custom lists, metadata items, contact, calendar, valuable and location types, custom tables, journal and role deletion, role activity), and a new section "Signing and withdrawing for others" (signing, visa, agreement and approval on behalf of the executor, joint and public signing, withdrawing and closing signing tasks, withdrawing requests and results, another employee's facsimile).
- Errors: refusals of an AI key (encrypted company, irreversible operation without the owner's permission for that key) and of the tariff (no right, the monthly limit of document events on the free tariff) are in the error table and in "Limits".
- Search: words match from their start, `*45` finds a part of a word, `SearchOrder=Relevance` with its options, "45" does not find "000045", and an empty answer does not mean the document does not exist.
- Corrections: a deleted document is deleted for good 30 days after deletion; restoring with a number that is taken is refused (`RestoredNumberTaken`) unless `WithNumberSuffix=true`; value attributes are read and written through the API; a duplicate counterparty code refuses the whole import; table types in templates use `SpecificationTypes[].IsRequired`; a rule step's signer may come from a formula; deactivated send-group participants; a switched-off valuable type; what a deadline notifies; "Прибрати прочитані" removes pinned rows too; no discount column in table parts; up to 5 mailboxes per position and Gmail by sign-in or app password; which operations an AI key needs permission for.
- New limits: position deactivation, external calendar sync, document deletion and the file trash, registration preconditions, editing a template in use, Intercompany changes, and the audit journal (`GET External/AuditJournal`, Extended administration tariff, up to 24 months).
- "Lessons from practice" holds its first fifteen lessons, each checked by people who know the product: changing the registration mode, the condition "party field is empty", a request to raise the API limit, "put it into the creator's task", editing a signed document card, "the rules do not work on this document", empty strings from an integration, the stage of a plan row, editing a rule, what waits for a position, a counterparty with contacts in one import (a resend with an existing key does not update the record - change values with `ModifyContacts` or `UpdateContact`), a link to a document, a contractor's key, two "До виконання" items, and a manager who should learn of an overdue task.
- The reference files no longer state that an operation has no API route or is only read or only in the web app: they say "not listed here - search the OpenAPI file", because the API grows every week. A new test, `tests/test_skill_text.py`, fails the release when such a statement comes back.
- Tax invoices: the M.E.Doc exchange carries primary documents; tax documents stay in the tax program, do not come into Schrift by themselves and are not registered from Schrift; copies can be kept as documents of their own type, linked to the act.
- Restoring a deleted document: a free number is kept; a number taken meanwhile needs the agreement to a suffix (238/1); the assistant does not promise the number before checking.
- "How to answer", step 8: "Set it up?" is offered only with a working key and a write operation found in the API documentation for every proposed change; otherwise the reply gives the steps in the web app.
- The description is rewritten so that the assistant opens the skill before its first reply to any question about work in the system, also when the person does not name Schrift, writes two words or writes in slang (admin rights, a lost phone, a stamp, a letter number, a profile photo).
- A created task can be changed: `UpdateTask` (name, description, dates, executor, controller, priority); a new due date needs `DueDateChanged`. The earlier statement that a task cannot be renamed is removed. The release test now also fails when the text names an operation that is not in the published API documentation (`tests/api_operations.txt`, refreshed by `tests/update_api_operations.py`).
- Counting: `GetDocumentsTotal`, `GetTasksTotal` and the `CountDocumentsBy...` operations replace paging where a number is enough, also in the process analyst role.
- Rules: what happens to the signing rows of a rule that is turned off; the answer to turning a rule on (`ImmediateActionMatches`) is shown to the person; rules with empty conditions are refused, and `AllowEmptyConditions` is the person's decision; an empty value satisfies `NotEqual`, `NotContain`, `NotStartsWith` and `NotEndsWith`.
- New section "Bringing a new setup into a working company": trying a rule on one tagged document, changing a working rule through a copy, giving a new template to a test position first, setting up an empty company directly.
- Safety: no legal conclusions about signatures and seals; never "you need not read it before signing"; no report of success before the answer to the write.
- Goals corrected and added: the next registration number, turning a yearly reset on, correcting a wrong number after registration, track changes in the editor, "Зберегти" and "Зберегти як...", what the company archive contains, mass signing and errors, strangers on a public link, blocking a lost phone's account, two-factor and API keys, who sees a draft, a guest's first visit, what deleting a message does not undo, support access, the upload from Excel, the Score section, 20 interface languages.

## 1.7.2 - 2026-12-23

Checks before writing the company's setup through the API.

- New reference `references/settings-writes.md`: for each write to templates and their routes, template files, e-mail templates and mailing rules, send groups, table types, company settings and profile (language, invoice recipients, sealed invoices and acts), quality score weights, spam rules, attributes, document and e-mail types, other dictionaries, custom tables and functions, journals, roles and department administrators - what to count, show or ask before the write and what to read back after it, by `operationId`. Operations not open on every server yet are marked "after the release"; when one answers 404 or 405, the assistant offers the same change in the web app with the same checks.
- "Checks at the moment of a change" sends the assistant to this reference before any such write.
- Journal rights (`UpdatePositionJournals`, `UpdateJournalPositions`): both flags are always sent, because a left-out flag takes the right away. Mailing rules (`CreateTemplateEMailItem`, `UpdateTemplateEMailItem`, `DeleteTemplateEMailItem`): who gets the letters, from whom and by which template is shown before the write, since letters of a rule go to people.

## 1.7.1 - 2026-12-23

The assistant finds every way to do what the person wants and looks into its own files before it says "I did not find it".

- New reference `references/functions.md` with `references/functions/*.md`: a second table of contents by function - what a client can get done (216 functions) - with every path that really exists for each: by hand, template, automation rule, API, import; what each path grows into; the goal block with switch-on details, or "not in the help" when the help center does not describe it. Goal blocks link to it ("Every path ..."), and step 2 of "Questions about how to do something" checks it before offering a function, so the reply names all paths that fit, not only the first one found.
- "How to answer", step 7: before "I did not find it", "I am not sure" or "it comes back as it was", and before answering a side question later in the conversation (the emails? Excel? will it come back?), the assistant searches `references/goals/*.md` and `references/functions/*.md` by key words and reads the block it finds; "I did not find it" is never followed by a promise in the same reply.
- "How to answer", step 8: when the goal and the way are clear, the reply ends with a ready setup - what exactly to set, where, what it changes for documents already in work - and "Set it up?"; nothing is written before the yes.
- First reply: the goal options include "just understand how it works" and "do it once now, without setting anything up" where they fit.
- A help line marked outdated by a dated correction is not followed for that one statement.
- Goal blocks corrected or added: a due date alone notifies nobody (only reminders do); export of the document list to Excel (first 300 rows, current filter, its columns); a deleted document stays in "Видалено" until "Видалити остаточно", only files leave the trash after 14 days; restoring recalculates the state; who may close, cancel or delete a task; number reserved in advance; registration rights per journal, and a new position gets them in the active journals of its department; ready counterparty fields and a table part in templates; default "Усі" view; Teams calendar sync; cloud key limits; terms of company deletion; the default role "Зовнішні комунікації"; a guest can write but not add people; a duplicate counterparty code rejects the whole import file; the request limit in the integrator recipe.

## 1.7.0 - 2026-12-23

The company's memory: what it decided and why, kept in its own Schrift; a business process analyst; a working topic that continues in the next session.

- New reference `references/process-model.md`: the process model is one ordinary document in the company's Schrift with one Markdown file; every update is a new main version, so earlier versions are its history and its way back. The company decides which document it is and who sees it; the agent finds it by the user's link or its subject and never creates a second one. Inside: processes in business words (goal, documents, flow in one line, the rules and templates that do it by name, responsible position, known problems with numbers - stages, conditions and deadlines of the rules are read from Schrift, not copied), decisions (date, what, why in the words of the person who decided, who, which Schrift objects do it) and open questions; only facts and approved decisions.
- Who writes the model: the agent prepares the text and saves a new version only after the yes of the person who decides (otherwise the point stays an open question), on top of the current version. Saving cannot be guaranteed silent: Schrift may add recipients itself, beyond the request's `Targets`, so the agent warns before asking for the yes; when notifications are not acceptable, or it may not write, it gives the text as a draft and saves nothing.
- "Working with the company": after the person's answer about the goal, the agent reads the process model first, if there is one (step 2), asks why when a setting is introduced and records the answer, prepares the model's update at the end of a task that changed the setup or settled a decision, and reports a mismatch between the model and Schrift instead of silently changing either.
- New reference `references/role-process-analyst.md`, opened when the user asks how the company actually works - where documents get stuck, what is late and why, what idles. The analyst only reads; a request to fix what it found goes through "Prepare - approve - roll back" with its own yes. It reads in bounds agreed with the user beforehand (lists have no totals, only pages), counts delays honestly (tasks sorted by `StateType` first, so withdrawn, rejected and cancelled tasks never count as done; the whole task, the current executor and a route stage are separate measures; a task without a due date is neither late nor on time), names who made a change only by its kind from the company's actions log, gives every finding its coverage, keeps confidential documents to numbers and hands over a draft of the process model for people to approve.
- A key can be issued read-only: writes through it are refused with `Exceptions.ApiKeyReadOnly` (HTTP 422), and the key does not show the mark beforehand ("Limits worth knowing", `README.md`, "Errors from the API" in `references/endpoints.md`).
- New "Workspace" in `SKILL.md` and new reference `references/workspace.md`: three modes - nothing saved (the default), files in `schrift-ai/` of the working folder, one document per topic in the company's Schrift. The agent asks once, only when there is something to keep, never someone who only asks for information. A session continues from "Where we stopped" without asking again what was settled; the state of tasks and documents is read from Schrift, never from the note. Notes carry the goal, decisions with date, who decided and source, open questions and links; limit 6000 characters, older decisions go to an archive.
- Files mode keeps every company in its own folder inside `schrift-ai/` (named from the company address, `no-company/` without one), so one working folder can serve several companies, and the agent never reads another company's folder - not even its topic names.
- Schrift mode uses the process model's mechanism and never promises who sees the note: before the yes the agent warns that the company's automation rules may open the document to other people, offers files or a draft for a confidential topic, and reads the document's current work group before each later save.
- A summary for a colleague only on request, without the working notes; an approved decision about how the company works is offered to the process model.
- Script: new command `workspace` / `workspace set <none|files|schrift> [--folder] [--document-type] [--journal]` keeps the choice per company address of each settings profile in `config.workspace.json` next to `config.json` (never the key; works without a login; `logout` keeps it, a new login to the same company finds it, another company or profile starts empty); `status` prints `Workspace: … - for <address>`, also without a key.

## 1.6.5 - 2026-12-22

Before an automation rule is turned off, the assistant says what happens to its open results on documents.

- "Checks at the moment of a change": before turning a rule off or deleting it, its step or its action, tell the user that the rule's open results on documents will be removed - signing rows without a valid signature, sending and SEV OVV rows, events - and that after the rule is turned on again the next automation pass over each document creates them anew. Both happen at the next pass over each document, not at the switch; signed rows, rows with a master or an external key and results of rules triggered by a new assignment stay, and nothing is removed while a required attribute of the document card is empty.
- "Irreversible operations": turning a rule off keeps the rule, not its open results; it is no longer offered as a way back without that warning.
- `references/goals/control.md` ("Automation rules") and `references/goals/intake.md` ("Change automation rules from an integration"): the same, short.
- README: the install commands name the repository `Ostrean-IT/schrift-agent-skills`; the old `ostrean/...` address does not exist on GitHub. The External API is on every Schrift plan, Free included: the README, the skill and the `FORBIDDEN` hint no longer blame the plan, but the External API switched off in the company's account settings.
- CI: macOS runs with Python 3.12 only; GitHub never assigned a macOS arm64 runner to Python 3.9. Python 3.9 is still tested on Ubuntu and Windows.

## 1.6.4 - 2026-12-21

The API key is saved on Windows under the built-in Administrator account too.

- `login` on Windows: the check that the settings file is readable only by you compared the account names as text, and `icacls` writes the built-in Administrator (the account of GitHub's Windows runners and of some company computers) as `LA` instead of its full SID, so the key was not saved (`SECURE_STORE_FAILED`, "the file ACL grants access to someone else"). Accounts are now compared as Windows SIDs; the file still has to carry one protected entry for you alone.
- CI: Python 3.9 runs on `ubuntu-24.04`, since `ubuntu-latest` no longer offers it.

## 1.6.3 - 2026-12-21

The first reply follows the goal and then the number of solutions; the skill turns on for Schrift questions that do not name Schrift; the daily email about today's tasks is the built-in repeat for overdue tasks.

- "First reply: the goal, then the number of solutions" (renamed from "First reply: ask the goal before you answer"): when the goal is not clear or can be read two ways, the first reply still asks it with lettered options. Once the goal is clear, the number of solutions that serve it shapes the reply: one, or two small ones - at once; two big ones - the first now, the second as the next step; three or more - lettered options and "which one shall we look at, or one by one?". Details of the third level - where else a setting acts, what happens to what was already sent - only on request.
- "How to answer", step 7: naming a setting, say whether it is a default for new items only or also changes what was already sent.
- `references/goals.md`: the question "can it remind people by itself if they do not sign for a long time?" with three goals - every signer by the deadline, one person about one document on a chosen day (a reminder on the task, the person to remind can be someone else), or withdrawing the document from signing when the deadline passes.
- `references/goals/control.md`, "Staying on top": a deadline in days in a plan or template row gets its date by itself when the row is sent, by the button or by auto-sending.
- Description: use it also when the person asks about what Schrift does - signing, keys, the mobile app, documents, tasks, reminders, settings - without naming Schrift ("can I sign from my phone?"). In a test dialogue the skill was not loaded for that question and the agent promised a signing method the skill rules out.
- `references/goals/control.md`, `references/goals/signing.md` and `references/goals/notifications.md`: the daily email about today's tasks counts tasks due by the end of today, overdue ones included, so it reminds again every day while a task is overdue; it goes only to someone active in the company within the last day. In a test dialogue the agent dropped this email as useless for late signers.
- "First reply" and "How to answer", steps 2 and 7: the scope of a change - only new items, or also those already created or sent - is said in one short sentence whenever the reply tells the person to change a setting, a template or a rule, and stays when the reply is shortened; an unchecked scope is said to be unchecked. Before, the first section left it for a follow-up question.
- `references/goals/signing.md`: a block "Sign from the phone in the mobile app" in "Signing itself" - how to sign in the app, which keys work there, and that a cloud key confirmed on the phone is web signing; the goal "sign from the phone" in `references/goals.md`, "Work from my phone" in `references/goals/notifications.md` and the web key block lead to it.

## 1.6.2 - 2026-12-19

Goal catalog corrected by the product owner's answers on the help center (17.12.2026).

- Signing: no ban on several files, enveloped formats or ASiC with a cloud key; four Ukrainian cloud providers (with "АЦСК Україна"), European ones coming; a facsimile is an electronic signature too, higher levels need a qualified certificate; the mobile app signs with keys of Ukrainian and European issuers; "Стадія передпогодження" is "Рев'ю".
- Tariffs: Schrift Encryption from Pro, priced per user; a second organization from Pro; Enterprise on the client's server by separate agreement, requested by "Відправити запит".
- Names as in the interface: role "Зовнішні комунікації", "Email сповіщення", "Пропонувати доступ робочій групі до нової події", "Створити документ по email".
- Who can: "Направити документ" - anyone with the right to act on the document; ending an acting or referent assignment early - a staff employee or an administrator; mandatory 2FA - anyone allowed to change company settings; spam - the role "Зовнішні комунікації".
- Other: tags are the folders (no "document in a folder"); a chat without a topic is one per set of participants; push is switched off in the phone or browser settings; the call position is picked from assignments; Teams may need Microsoft 365 administrator consent; subordination settings explained; a task is created on the basis of an e-mail.
- Source rule: the help center and the API stay first, except one help statement a goal block marks outdated by a dated product-owner correction; a contradiction from the API documentation or an API answer is checked, an unresolved one is said as uncertain. The help's "no chats without a topic" line is marked outdated.

## 1.6.1 - 2026-12-17

The first-reply rule is stronger: on a test with cold clients, 1.6.0 still answered most short questions with steps.

- The section is now the first one in the skill, renamed "First reply: ask the goal before you answer", and the description says it too.
- Any short message counts, whatever word it starts with: "where do I put ...", "is there ...", "why do I have ...", "make me a list of ...". The first reply also must not ask about details ("which document", "to whom").
- One example of a whole first reply.
- Narrower exceptions: the stated purpose must leave exactly one goal - a reason about a person or a preference is not a result; "all", "a list of", "every" is not one object.
- A check before sending the first reply. `status` - to see whether the key works - stays allowed in the first reply.

## 1.6.0 - 2026-12-17

Find out the goal before answering a short question.

- New section "First reply to a short question": to "can I ...", "how do I ...", "do X" without a stated result, the first reply is one line on the substance (yes, no, it exists; without a key - that the company's data is not visible) and one question "what do you want to get in the end?" with two or three goals, lettered, with a recommendation. Until the person answers - no steps, no instructions for every option, no reading of the company's data. Without the question, with "I understand it as: ..." and straight to work, only when the person wrote what the result is for, named one object and one action on it, or asked to just do it or keep it short.
- "How to answer": the first sentence is still the answer; the question about the goal comes second and last, instead of "never open with a question back". Offering capabilities and ways ("Questions about how to do something", "Before you propose anything") now comes after the goal is known; reading the company's data comes after the person's answer.
- `references/goals.md` opens with "One question - several goals": 22 frequent short questions, each with two or three different goals and links to their blocks.

## 1.5.0 - 2026-12-17

Goals behind client questions across the whole help center.

- `references/goals.md` is now a table of contents: 244 goals from all 83 help center articles, each as the client's short question and the goal behind it, in blocks by topic. The details - capabilities, how each is switched on, who can, the tariff where the help names it, the article - are in seven section files under `references/goals/`: signing and approval; documents and templates; counterparties and exchange; people, roles and absence; tasks, control and analytics; notifications and messages; loading data and integrations. The agent reads only the block it needs.
- A goal that is a business process links to its practice in `best-practices.md` instead of repeating it.
- What the help center does not describe is marked "not described in the help": the agent checks before it says yes or no.
- Automation rules through the API can be deleted (rule, step, action): for good, a key "Для ШІ" needs "Дозволити ШІ незворотні дії"; deactivation keeps the rule, and neither keeps its open rows on documents - the agent counts them first. A nudge to the signer no longer promises a push or an e-mail within an hour: both follow the signer's own notification settings.

## 1.4.3 - 2026-12-17

Search the API before saying no, an explicit yes, no promise of what was not checked.

- "How do I..." questions: before saying that something cannot be done through the API, the agent searches the OpenAPI file of the API documentation (its public address is now in the skill; if it does not open, the agent says it could not check the API) by the object of the question and by the action, reading the summary and description of every path that names the object (the API names a part of an object in its own words, not the web app's; one path carries several methods, each with its own summary), and answering for each setting separately; it names the route it found, or says it did not find it in the API - never that it cannot be done.
- Safety rules: a yes is an explicit agreement; a question back, even with an obvious answer, is not a yes - the agent answers it and asks again.
- "Check before you state": "it will work", "it comes back as it was", "it fills in by itself" only about what was checked in the help center or the API documentation for this very case; otherwise "I did not find it - let's check", with how to check.

## 1.4.2 - 2026-12-17

The goal behind the question, the point in bold, only what was checked.

- "How to answer": about 600 characters, no more than 900 unless the person asked for detail; each thought or option is its point in bold on one line with its detail on its own line under it (a nested list item), never on the same line, and bold is the whole point or nothing - never the first words of a plain sentence; before sending, a draft over 900 characters is cut to the answer, the options and the question; in plain text the point is the first sentence of a paragraph. Without a working key the first sentence says the agent cannot see the company's data.
- "Check before you state": a fact about the company's own data or setup only after reading it; "Schrift cannot ..." only after searching the help center and the API documentation.
- "How do I..." questions: the agent names the goal behind a short question and offers the Schrift capabilities that serve it, with how each is switched on. New `references/goals.md` maps eleven common goals (late signing, overview for a manager, a mandatory approver, an outside signer, another system, autofill, incoming documents, a long absence, a vanished document, loading lists, notifications) to capabilities, each with its help center article; checked by the product owner (who opens company settings and creates automation rules, how to nudge a signer, no specific accounting product named).
- What the skill already states - a template address, sheet names, field names - the agent gives itself and never asks the person to send.

## 1.4.1 - 2026-12-17

Shorter answers, no choosing for the person, no writes without agreement.

- New "How to answer" in `SKILL.md`: the answer in the first sentence, never a question back first; about 450 characters, details on request; the person's words, a new term explained once; at a fork one question with lettered options and a recommendation; an ambiguous request restated in one line; no promise of a mechanism not found in the help center, the API documentation or API answers - "I am not sure - I will check".
- Safety rules: nothing is written unless the person asked for that exact write or said yes to its preview; a question is not a request, and a yes to one write does not cover another.
- "How do I..." questions: instead of the web app first and the API second, the agent looks for the ways it can be done - by hand in the web app, from a file, by Schrift itself (a template, a route, a rule), by the agent through the API, by the company's IT through the API or a webhook, by a ready exchange - and offers the two or three that fit, one line each, with a recommendation; details for the way the person picks.
- The agent leads: after an answer it names the next decision people usually face - who, when, the old data, how to check - with two or three options and a recommendation, instead of an open "anything else?"; one decision at a time, or two or three related ones together as one combined solution the person can take with one word.
- The skill's description says that without a working key the agent sees none of the company's data and only explains.
- The help center is read through its table of contents `llms.txt`; an article's `.md` address returns Markdown.
- Messages: only the addressees get 25; a named person who should see the message without a notification gets their own target with 50. The work group (50 with `TargetType` 32) is added by default, as the web app does under the company setting "Suggest workgroup access when creating an event", and is named in the preview; the person can leave it out for one message (personal, confidential) or as their way of working. The agent warns that followers and members with notifications on still get one, and if nobody else may be notified offers to send without the work group. `SendMessage` drops any `AccessType` other than 25 and 50.
- Loading dictionaries from Excel: sheet names match regardless of letter case; a sheet with another name is skipped with a warning in the web app, and a file with no recognized sheet is refused with an error.
- Messages and notes: a text over 1500 visible characters or 20 lines is refused with `MessageTooLong` - the full text goes into an attached file.

## 1.4.0 - 2026-12-16

Answers "how do I..." as a consultant of the web app, also without an API key.

- New "Questions about how to do something" in `SKILL.md`: the agent runs `status` before offering work with the company's data and, without a key, says at once that it cannot see the data, what it can explain and that a key is needed; it develops a short question itself instead of handing the search back; it searches the help center by its site instead of walking the table of contents; it answers with the web app way first and the API second; "Schrift has no ..." or "only through ..." only after searching the help center and the API documentation.
- Loading dictionaries from Excel: "Upload from file" is `ImportDictionaries` as a table - the template address, the exact English sheet names (a sheet with another name is skipped without a message), field names as in the API; the nomenclature has its own import.
- The skill's description also covers questions on how to do something in Schrift.

## 1.3.1 - 2026-12-15

- Audience of a file linked to several events: an event's `Accesses` also lists participants whose access was closed later and does not mark it, so the people found through those events are who the file was opened to, not who sees it now. The agent says the real audience may be wider or narrower, never confirms or denies on that list alone that one particular person sees the file, and when the audience matters offers to share a new copy only with the intended people (`SKILL.md`, "Files" in `references/endpoints.md`).

## 1.3.0 - 2026-12-07

Asks where it matters, follows changes without polling, knows which limit ran out.

- Writes: every write is still shown first, but an explicit yes is needed only for a write that touches more than one object, cannot be undone, notifies people, or goes beyond the user's words. A single write the user asked for, on one object, that notifies nobody and can be undone, follows the preview.
- New "Irreversible operations": before deleting what has no restore (a task with its events, a file version, a dictionary entry, a document already in the trash), merging, blocking, signing or any message people will see, the agent names the consequences and asks, even when the user asked for it. Advice to delete a rule, step, action or template in the web app mentions turning it off as the way back.
- New "Changes and limits": the change feed `External/Documents/Changes` with `OldMaxChangeId` / `NewMaxChangeId` instead of re-reading lists; webhooks of the key for integrations that must react at once; on `RATE_LIMITED` wait `Retry-After` once for a per-minute limit, stop and tell the user for a daily one.
- `RATE_LIMITED` now names the exhausted limit (`Limit: ExternalApiRequestsPerDay` and so on) next to `Retry-After`.
- After attaching a file with `IsFileShared: true` the agent names the work group the file is open to and checks it there: the task's (`Tasks/<TaskId>/Accesses`) for a file added in a task, the document's (`<DocumentId>/Accesses`) for a file of the document itself. A file that was there before may also be linked to other events (`LinkingFileId`) and open to more people: the agent looks for those events and says so when the exact audience cannot be established.
- `references/endpoints.md`: the work-group routes of documents and tasks, the change feed fields and the webhook routes. The signing secret of a webhook, the first one and a rotated one, is saved to a file and never shown in the chat.
- New empty section "Lessons from practice" for checked lessons from real cases.

## 1.2.0 - 2026-11-28

How the agent works with a company, not only how it calls the API.

- New section "Working with the company" in `SKILL.md`: seven steps before proposing a change (what the person wants, how the company does it now, limits, the existing Schrift way, one deciding question, 2-3 working options with their cost including "leave it as it is", new mechanisms last) and a self-check before answering.
- "Prepare - approve - roll back": before a write the agent shows how many objects it touches and how to undo it, or says that it cannot be undone.
- Checks at the moment of a change: count before mass writes, before turning an automation rule off, before conditions "not equal", empty condition groups, dependent value filters and blocking rules; vacant positions; read back after every write; a request "by best practice" does not permit renaming what works. API writes run the company's automation rules.
- New reference `references/best-practices.md`: common document-management practices (contracts, incoming, HR, procurement, assignments, powers of attorney, memos, archive) in Schrift concepts, each with when not to use it and what to ask. A question about the mechanics of rules, functions or fields goes to the API documentation first.
- Notifications: `"IsNotify": false` does not silence anyone - it only skips the due-date reminder. Roles 25 and 30 notify, 50 gives silent access; files are shared silently (`AccessType` 50) with the audience the user names - one position (`TargetType` 20) or the work group (`TargetType` 32, whose followers still get the event) - instead of role 30; when the user does not say who, the agent asks.
- After attaching a file the agent checks who sees that file itself: its `FileAccesses` when it has its own access list, the document's `Accesses` when `IsFileShared` is true; a wider audience than requested is reported.
- After a trial write the agent waits for the result of background automation (plan items, tasks) before asking about the rest.
- Best-practice pointers state API limits: a group executor of `CreateTask` makes a task for each member and alternative execution is not created through the API; `AddDocumentLink` makes no hierarchy and passes no access; a counterparty as a party is found by `PartyAgentId`, not `AgentId`. `references/endpoints.md` maps every operation name the pointers use to its method and route.

## 1.1.0 - 2026-11-25

The position comes from the key: no more looking it up by hand.

- `login` reads the key's own employee and position from `External/Dictionaries/Assignments/Current`, shows them and saves the position with the login. A key whose assignment is not active is refused (new exit code 13, `ASSIGNMENT_INACTIVE`) and the previous login stays.
- A write with `"CurrentPositionId": 0` and no configured position takes the key's own position: saved at login, or read just before the write and then saved for a saved login (a login from 1.0.0 needs no new `login`); a key only from the environment reads it on each such write. The script still always sends a concrete id, never 0; `--dry-run` sends no request at all.
- Changes of the settings file (`login`, `logout`, `set-position`, the saved key position) wait for each other through an OS lock on `config.json.lock` (it stays next to the settings and holds only a random logout marker, no secret) and never overwrite a login that was changed, saved again or removed meanwhile (`CONFIG_CONFLICT` for `login` and `set-position`). Each `login` stores a random `login_id`.
- A `422` is read as "not an assignment key" only by its exact `errorLabel` `Exceptions.RecordWasNotFound`.
- `SCHRIFT_POSITION_ID` and `set-position` still take precedence. A key's own position applies only to that key; a new key at `login` no longer inherits the old key's positions.
- `status` shows the key's employee, position and whether the assignment is active, and warns when the configured position is not the key's.
- `set-position` works with keys that cannot read the employee directory (no Organizations read permission) and warns when the id is not the key's position.
- `POSITION_NOT_CONFIGURED` now means the server cannot tell the key's position (older Schrift, or not an assignment key).

## 1.0.0 - 2026-11-07

First public version.

- `schrift-api` skill in the Agent Skills format for Claude Code, Codex, Cursor and GitHub Copilot.
- `schrift.py`: `status`, `login`, `logout`, `set-position`, `get` / `post` / `put` / `patch` / `delete`, `upload`, `download`; Python 3.9+, standard library only.
- The key is read from `SCHRIFT_API_KEY` + `SCHRIFT_BASE_URL` or from the file saved by `login`, readable only by the user, and is sent only to the address it was saved with.
- Writes that need a position are refused until one is configured.
- Stable error codes and exit codes with a next step for every error.
- Install with `npx skills add` or the Claude Code plugin marketplace.
