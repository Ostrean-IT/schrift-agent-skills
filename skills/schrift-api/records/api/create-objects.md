# Create documents and tasks from another system

**Asks like:** відправити документ з 1С у Шрифт, чтобы CRM создавала документы, запустити маршрут з нашої системи, інтеграція створила дублікати, маршрут не стартував після створення через API, запит обірвався - чи можна повторити
**In short:** A program creates documents and tasks by the API, but a template does not fill them in: the program must send the fields, files and signing route itself. A repeated request without a repeat key creates a second document.
**Not this:** reading status -> `read-changes.md`; dictionaries and tags -> `directories-sync.md`.

## Where
- API: `GetDocumentTemplate`, `UploadFile`, `CreateDocument`, `AddDocumentFiles`, `CreateTask`, `SetDocumentExternalKey`, `ChangeDocumentExecutor`, `LaunchDocumentPlan` and the other plan operations.
- An integration module installed in the accounting program may add its own buttons.

## Who can
The key's position needs the usual rights and access to the template.

## Before you start
Have a key (`get-key.md`) on a regular position with access to the template; choose an `Idempotency-Key` for each new object.

## Already filled in
Formula fields not sent are calculated; company rules run after creation as for a manual document. Without recipients only the creator sees the document, unless a rule or the journal opens it.

## Steps
1. Read the template and upload the files.
2. Call `CreateDocument` with fields, recipients and route rows, sending `Idempotency-Key`.
3. Save the returned `DocumentId`.
4. To give the document to a real employee, call `ChangeDocumentExecutor`; the owner cannot be set at creation.
5. Start the signing route after the hand-over: `IsLaunchPlan` true in `ChangeDocumentExecutor` launches it once the rules have added their rows. Start it in `CreateDocument` only when the document stays with the key's position; launched earlier, it notifies the signers twice.

## What it does not do
- The template does not add its route, recipients or files by itself.
- The document's external key is not unique and does not protect from duplicates; the `Idempotency-Key` header does, for 24 hours. Without the header, look for the document before repeating a request whose answer was lost.
- Unknown external keys are refused (422); recipient types other than receiver, copy and static are ignored. An attribute that refers to a position, employee or counterparty takes only the Schrift id, and a wrong id is not noticed.

## What happens by itself and to others
- **Does not work when:** the route stops or never starts, often without an error in the answer, if a signing row that is next in turn is added after the launch, if a rule has blocked the document, or if a row could not be sent (its error is in the plan). Read the plan and the document's feed.
- Uploaded files that no document takes are deleted after 3 days.
- **Sends a message:** launching the route sends tasks to its participants; the first stage can go out after the answer has come.
- After `ChangeDocumentExecutor` the new executor must be a position; the previous one keeps only a copy (reads and notes, cannot delete). A registered document needs "Super Admin API" change level.

## Limits
Company limits apply (`limits.md`). Restrictions on editing card fields apply to the key as to a person.

## Undo
Delete the document, subject to the usual rules (`../documents/delete-document.md`); an AI key needs permission for that.

## Related
- `read-changes.md`
- `../documents/change-owner.md`
