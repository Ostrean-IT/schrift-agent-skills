# Schrift External API - routes, request shapes, enums

Every path is relative to `<company address>/api/v1/`. Pass it to the script without `api/v1/`, for example `get External/Documents/Tasks`. Write bodies always include `"CurrentPositionId": 0`; the script fills in the configured position or the key's own.

## Read - documents, tasks, events

| Method | Path | Returns |
|--------|------|---------|
| GET | `External/Documents` | Documents and tasks by filter |
| GET | `External/Documents/{DocumentId}` | One document in detail |
| GET | `External/Documents/{DocumentId}/Parties` | Parties of the document |
| GET | `External/Documents/{DocumentId}/Files` | Files; `IsDeletedFiles` adds deleted ones |
| GET | `External/Documents/{DocumentId}/Plans` | Plan items (signing, approval, resolution ...) |
| GET | `External/Documents/{DocumentId}/Links` | Links to other documents: `DocumentLinkId`, `LinkType`, `LinkedDocumentId`, `LinkedEntityType`, `IsParent`. System links (type 1000 and above, such as hierarchy) and links to objects the key cannot see are left out |
| GET | `External/Documents/ByEvents` | Document ids matching an event filter |
| GET | `External/Documents/Tasks` | Tasks by filter |
| GET | `External/Documents/Events` | Events (notes, messages, actions) by filter, for example `DocumentId` |
| GET | `External/Documents/Changes` | Change feed: ids of changed documents and tasks after `OldMaxChangeId` (or since `LastChangeDateFrom`), and `NewMaxChangeId` for the next call |
| GET | `External/Documents/{DocumentId}/Accesses` | Work group of a document: positions, counterparties and contact persons with access |
| GET | `External/Documents/Tasks/{TaskId}/Accesses` | Work group of a task |

Shared query parameters of the lists: `FulltextSearchString` (see "Search" below); `PageSize` (25 by default), `LastId`, `IsIncludeLastId`, `IsScrollUp` / `IsScrollDown` (keyset paging by id, newest first; there is no page number). The answer is `{ "Data": [...], "Counters": { "IsLastPage": true|false } }`.

Document filters: `DocumentId`, `TaskId`, `EntityType`, `DateFrom`, `DateTo`, `PositionId`, `PersonId`, `AgentId`, their `NotContains...` variants (`PersonId` and `AgentId` select documents the contact or counterparty has **access** to), `PartyAgentId` (documents where the counterparty or own organization is a **party**, regardless of access; document rows only), `TagId`, `NotContainsTagId`, `IsFavorite`. Id filters are lists: repeat `-q`.

Task filters: `TaskId`, `IsActiveTask`, `IsDraftTask`, `IsConfirmTask`, `IsInWorkTask`, `IsClosedTask`, `IsMyTask`, `IsExecutorTask`, `IsControllerTask`, `IsObserverTask`, `IsExecutionTask`, `IsSigningTask`, `IsRegistrationTask`, `IsResolutionTask`, `IsMaterialValuableTask`, `IsFavorite`, `IsHighPriority`, `DateFrom` / `DateTo`, `TaskDueDateFrom` / `TaskDueDateTo`, `StateType`, `TaskCustomStateTypeId`, `KeyRolePositionId` / `KeyRolePersonId` / `KeyRoleAgentId`, `PositionId` / `PersonId` / `AgentId` and their `NotContains...` variants, `TagId`, `NotContainsTagId`.

### Search

- `FulltextSearchString` matches every word from its start, and all words must be found: "invoice 45" finds "invoice 45/2" but not "000045". A star at the start searches inside words: `*45` finds "000045".
- `SearchOrder=Relevance` switches to the relevance mode, with the options `AllowTypos`, `ExpandAbbreviations`, `MatchWordEndings`, `MatchAllWords` and `IncludeFileContent` (refused without it); it returns 25 rows by default and at most 50 (`PageSize=50`), without `LastId` paging, and each row says what matched in `SearchMatch`. It finds "000045" by "45".
- An empty answer is not "there is no such document": the position may have no access, the text may not be indexed yet, file texts are searched only on a tariff that includes it (and in the relevance mode only with `IncludeFileContent`). Say "I did not find it with these words", try the other mode or a star, and ask for another detail (date, counterparty, number).

## Read - dictionaries

All GET, under `External/Dictionaries/`:
`Agents`, `Agents/{AgentId}`, `Agents/{AgentId}/Persons`, `Persons`, `Contacts`, `Organizations`, `Organizations/{OrganizationId}`, `Departments`, `Departments/{DepartmentId}`, `Positions`, `Positions/{PositionId}`, `Positions/{PositionId}/Assignments`, `Employees`, `Employees/{EmployeeId}`, `Employees/{EmployeeId}/Assignments`, `Assignments`, `Assignments/Current`, `Roles`, `ContactTypes`, `Journals`, `Properties`, `CustomDictionaries`, `CustomDictionaries/{CustomDictionaryId}/Values`.

An assignment links an employee to a position: `EmployeeId`, `EmployeeName`, `PositionId`, `PositionName`, `IsActual`. A position has `PositionName` and `IsActive`.

`Assignments/Current` returns the key's own assignment in that shape (`Data` is one object): the employee and position every call acts for. It needs only the documents read permission; a key that is not issued for an assignment gets `422` with `Exceptions.RecordWasNotFound`. `Employees`, `Employees/{EmployeeId}`, `Employees/{EmployeeId}/Assignments`, `Positions/{PositionId}/Assignments` and `Assignments` need the Organizations read permission.

`POST External/Dictionaries/Import` bulk-imports dictionary data - a heavy write, only on an explicit request.

## Write - documents

| Method | Path | Body |
|--------|------|------|
| POST | `External/Documents` | Create a document |
| PATCH | `External/Documents/{DocumentId}` | Modify a document |
| PUT | `External/Documents/{DocumentId}/ExternalKey` | Set an integrator's key |
| DELETE | `External/Documents/{DocumentId}` | Delete |
| POST | `External/Documents/{DocumentId}/Restore` | Undelete |
| POST | `External/Documents/{DocumentId}/ChangeExecutor` | Change the owner (`Targets`, `AccessType` 20); of a registered document only by a super-administrator key |
| POST | `External/Documents/{DocumentId}/AddNote` | Note (event with files) |
| POST | `External/Documents/{DocumentId}/SendMessage` | Message; recipients are `Targets` with `AccessType` 25. Without one it becomes a note |
| POST | `External/Documents/{DocumentId}/OpenAccess` | Grant access to `Targets` |
| POST | `External/Documents/{DocumentId}/OpenGuestAccess` | Guest link |
| POST | `External/Documents/{DocumentId}/AddFiles` | `Files[]` of `FileRequest` |
| PUT / DELETE | `External/Documents/Files/{FileId}` | Modify / delete a file. DELETE takes the current version's id and removes all versions |
| DELETE | `External/Documents/Files/{FileId}/Version` | Delete one non-current version |
| POST | `External/Documents/{DocumentId}/Links` | Link to a parent: `CurrentPositionId`, `ParentDocumentId`, `LinkType` (user link types, below 1000) |
| DELETE | `External/Documents/Links/{DocumentLinkId}` | Remove a link |
| POST | `External/Documents/{DocumentId}/Plans` | Add a plan item |
| PATCH / DELETE | `External/Documents/Plans/{PlanItemId}` | Modify / delete a plan item |
| POST | `External/Documents/Chats` | Create a chat |

Create document: required `CurrentPositionId`, `Subject`, `AccessLevel`; useful optional fields `Description`, `JournalId`, `DocumentTypeId`, `DocumentDirection`, `Tags[]`, `Targets[]`, `PartyAgents[]`, `Files[]`, `PlanItems[]`, `StartDate` / `EndDate`, `Amount` (in hundredths), `ModifiedPropertyValues[]`. `DocumentDirection` (1 incoming, 2 outgoing, 3 internal) is required unless the template sets it; an incoming document also needs `SenderAgentId`, `SenderNumber` and `SenderDate`.

**Repeating a create safely:** eighteen POST operations accept an `Idempotency-Key` header (1-255 ASCII characters): `CreateDocument`, `CreateTask`, `CreateChat`, `CreateDocumentPlanItem`, `CreateFolder`, `CreateCalendar`, `CreateCalendarEvent`, `CreateEMail`, `SendEMail`, `TurnOnTaskControl`, `AddEventNote`, `SendEventMessage`, and adding notes, messages and files to a document or a task. The same request with the same key within 24 hours is not done twice: it returns the saved answer with `Idempotent-Replayed: true`. The key belongs to the API key that sent it. Other requests ignore the header.

## Write - tasks

| Method | Path | Note |
|--------|------|------|
| POST | `External/Documents/Tasks` | Create; answers `TaskId`, `DocumentId`, `TaskFullNumber` |
| PATCH | `External/Documents/Tasks/{TaskId}` | `UpdateTask`: name (`TaskName`), description, dates, executor, controller, priority, files, attributes |
| DELETE | `External/Documents/Tasks/{TaskId}` | Delete |
| POST | `External/Documents/Tasks/{TaskId}/AddNote` | Note |
| POST | `External/Documents/Tasks/{TaskId}/SendMessage` | Message to `Targets` with `AccessType` 25; 50 gives a named position silent access. Other `AccessType` values are dropped |
| POST | `External/Documents/Tasks/{TaskId}/AddFiles` | Attach files |
| POST | `External/Documents/Tasks/{TaskId}/OpenAccess` | Share |
| POST | `External/Documents/Tasks/{TaskId}/CloseExecution` | Complete with a result |
| POST | `External/Documents/Tasks/{TaskId}/AffixSigning`, `RejectSigning` | Signing |
| POST | `External/Documents/Tasks/{TaskId}/AffixVisaing`, `RejectVisaing` | Visa |
| POST | `External/Documents/Tasks/{TaskId}/AffixAgreement`, `RejectAgreement` | Agreement |
| POST | `External/Documents/Tasks/{TaskId}/AffixApproval`, `RejectApproval` | Approval |
| POST | `External/Documents/Tasks/{TaskId}/Controls/On` | Put under control |
| PATCH | `External/Documents/Tasks/Controls/{EventId}/Change` | Move the control date |
| POST | `External/Documents/Tasks/Controls/{EventId}/Off` | Remove control |

`UpdateTask` changes only the fields you send, except the dates: they need `"DueDateChanged": true` (without it `DueDate` and `StartDate` are ignored; with it both are written: a missing `DueDate` removes the deadline, a missing `StartDate` removes the start date, so send the current value of the one that does not change); a due date before today is refused with `Exceptions.PlanDueDayLessToday`. State, dates, executor, controller and priority need a position that manages the task.

Create task: required `CurrentPositionId`, `DocumentId` (0 = standalone), `Name`, `AccessLevel`, `StateType`. Optional: `Description`, `DueDate`, `StartDate`, `EventDate`, `Priority`, `Targets[]`, `Files[]`, `Tags[]`, `Controls[]`, `Links` (one object: `DocumentId` 0, `ParentDocumentId`, `LinkType`), `CustomStateTypeId`, `NeedResponseDocument`, `IsReadingShared`, `IsEditingShared`, `DenyNewAccess`, `ModifiedPropertyValues[]`.

Notes, messages and most actions take: `CurrentPositionId` (required), `Description`, `DueDate`, `IsNotify`, `Files[]`, `Targets[]`. On notes, messages and added files `IsNotify` and `DueDate` send no reminder; `AccessType` decides who is notified.

A target is `{ "AccessType": <role>, "TargetType": <kind>, "RecordId": <id> }`.

## Files

Bytes go to the file storage first, then the document links them.

| Method | Path | Note |
|--------|------|------|
| POST | `external/file-storage` | Multipart field `file`, at most 300 MB, header `X-FileType: 4`; a main file never attached afterwards is deleted after a few days; answers the new `Guid` in `data` (lower case, unlike the other answers). The script's `upload` does this |
| GET | `external/file-storage/{FileGuid}/file` | Raw bytes. The script's `download` does this |

`FileRequest` (an entry of `Files[]`): `Guid` (from the upload), `Type` (0 main, 1 additional, 2 main invisible, 10 document content), `Name` without extension (the extension comes from the stored file), `Size`, `Hash` (lowercase SHA-256 hex). Special cases:

- New version of an existing file: `MainFileId` = the `FileId` of the **current** main version (`IsMainVersion: true` in `.../Files`), `"IsMainVersion": true`, same `Type` and `Name`, new `Guid`. An older version's id is refused with `CannotAccessToFile`.
- Share existing files with more people without a new version: `{ "LinkingFileId": <FileId>, "Type": 1 }` plus `Targets` with `AccessType` 50 (silent): `TargetType` 20 with the `PositionId` for one person, `TargetType` 32 with `RecordId` null for the document's whole work group (followers still get the event). Pick the audience the user asked for; if unclear, ask. `AccessType` 30 would notify each recipient.
- `CopyingFileId`: add a copy of a file of this or another document, as a new file or, with `MainFileId`, as a new version. `MovingFileId`: move a file with all its versions into the file given in `MainFileId`, as its version.
- `DeleteFileId` with `IsMainVersion: false`: delete one version through a file event.

Tasks accept attachments only as `Type` 1. Who sees one file: with `IsFileShared` `false` or absent its `Files[].FileAccesses` lists every position, contact person and counterparty with access; with `IsFileShared: true` the file is open to a whole work group and `FileAccesses` lists no positions - name that group and check it. For a file just added by one event it is the task's (`TaskId` filled), `Tasks/{TaskId}/Accesses`, or the document's (`TaskId` empty), `{DocumentId}/Accesses`. The current main file (`FileType` 0) is always open to the document's work group.

`TaskId` alone does not prove the audience of a file that was there before. It names the event the file was first added in; the file can be linked to later events (`LinkingFileId`), each adds its own participants, and `IsFileShared` is `true` when any of them is shared. To find the audience, read `External/Documents/Events` with `DocumentId`, once with `IsShared=true` and once with `IsShared=false`, and take the events whose `Files` hold this `FileId`. Participants in their `Accesses` with `IsActive` true have the file through that event; false means that access was closed. A shared event opens the file to the work group of its task (of the document when `TaskId` is empty). The answer holds only events the acting position may see, so the real audience may be wider: name whom you found, say it may be wider, and never say on this list alone that one particular person does not see the file. When the exact audience matters - a confidential file, or the history is too long to read - say that it is not established and offer to share a new copy only with the intended people: a file with its own access list shows them in `FileAccesses`.

## Webhooks

Subscriptions of the key to changes, for an integration with a public HTTPS address (port 443) that receives Schrift's posts. Events are those of the key's position. Bodies here are camelCase and take no `CurrentPositionId`.

| Method | Path | Note |
|--------|------|------|
| GET | `External/Webhooks/event-types` | Event types a subscription can receive |
| POST | `External/Webhooks/endpoints` | Subscribe: `{ "url": "https://...", "eventTypes": ["..."], "description": "..." }`; `["*"]` is every type. The answer carries the signing secret once: save it straight into the integration (`-o file`), never show it in the chat |
| GET | `External/Webhooks/endpoints` | The key's subscriptions |
| GET, PATCH, DELETE | `External/Webhooks/endpoints/{endpointId}` | Read, change (address, types, note, status `Active` / `Paused`), delete |
| GET | `External/Webhooks/endpoints/{endpointId}/deliveries` | Delivery journal |
| POST | `External/Webhooks/endpoints/{endpointId}/deliveries/{eventId}/redeliver` | Send a finished delivery once more |
| POST | `External/Webhooks/endpoints/{endpointId}/resume` | Resume a subscription disabled as `RetriesExhausted` or `RecipientRejected`; after another reason create a new one |
| POST | `External/Webhooks/endpoints/{endpointId}/rotate-secret` | New signing secret, returned once like the first one: save it straight into the integration (`-o file`), never show it in the chat. The previous secret keeps signing next to it for 24 hours |
| POST | `External/Webhooks/endpoints/{endpointId}/test` | Send a ping event now |

A new subscription is `Activating` for a few seconds, then `Active`; its first event is `sync.resync_required` - read what you need in full once, then follow the events. While it is paused, new events are not queued and do not come later. A finished delivery can be sent again for 7 days.

## Operation names

`references/best-practices.md` and the Schrift API documentation name operations by their `operationId`. Their routes:

| Operation | Method | Path | Note |
|-----------|--------|------|------|
| `CreateDocument` | POST | `External/Documents` | Create a document |
| `ListDocuments` | GET | `External/Documents` | Documents and their tasks by filter |
| `ListDocumentChanges` | GET | `External/Documents/Changes` | Change feed; see "Read - documents, tasks, events" |
| `SetDocumentExternalKey` | PUT | `External/Documents/{DocumentId}/ExternalKey` | Set an integrator's key |
| `DeleteDocument` | DELETE | `External/Documents/{DocumentId}` | Move to the trash; `RestoreDocument` undoes it |
| `RestoreDocument` | POST | `External/Documents/{DocumentId}/Restore` | Bring back from the trash |
| `DeleteDocumentFinal` | DELETE | `External/Documents/{DocumentId}/Final` | Delete from the trash **for good**: document, events, tasks and files; cannot be undone |
| `AddDocumentLink` | POST | `External/Documents/{DocumentId}/Links` | User link to `ParentDocumentId`; types below 1000 only, no hierarchy, no access through it |
| `ListDocumentLinks` | GET | `External/Documents/{DocumentId}/Links` | Links of a document |
| `OpenDocumentGuestAccess` | POST | `External/Documents/{DocumentId}/OpenGuestAccess` | Guest link code |
| `SendDocumentMessage` | POST | `External/Documents/{DocumentId}/SendMessage` | Message on a document |
| `CreateChat` | POST | `External/Documents/Chats` | Create a chat |
| `CreateTask` | POST | `External/Documents/Tasks` | Create a task; a group executor makes a task for each staffed active position |
| `ListTasks` | GET | `External/Documents/Tasks` | Tasks by filter |
| `TurnOnTaskControl` | POST | `External/Documents/Tasks/{TaskId}/Controls/On` | Put a task under control |
| `ListDocumentTemplates` | GET | `External/Dictionaries/Templates` | Templates the key may create from |
| `ListCustomStateTypes` | GET | `External/Dictionaries/CustomStateTypes` | Custom statuses |
| `ListAssignments` | GET | `External/Dictionaries/Assignments` | Assignments of employees to positions |
| `CreateAssignment` | POST | `External/Dictionaries/Assignments` | Create an assignment |
| `UpdateJournalPositions` | PATCH | `External/Dictionaries/Journals` | Who may register in a journal and who views its documents; changes access to many documents at once |

## Enums

| Enum | Values |
|------|--------|
| `AccessLevel` | 10 secret, 20 confidential, 30 normal |
| `StateType` on create | 0 backlog, 10 ask for confirmation, 100 active |
| `Priority` | 0 normal, 1 high |
| `EntityType` | 0 document, 10 task, 20 chat, 25 calendar, 27 calendar event, 30 valuable, 40 folder, 50 e-mail |
| `AccessType` (targets) | 5 confirmer, 10 source, 15 controller, 20 executor, 25 receiver, 29 hidden recipient of an e-mail (Bcc), 30 observer (receiver copy, notified; Cc of an e-mail), 40 / 45 / 60 additional access, 50 silent additional access (no notification) |
| `TargetType` | 10 counterparty, 15 contact person, 20 position, 21 positions of a department, 22 positions of an organization, 31 send list, 32 work group |
| `StateType` on read | 0 backlog, 100 active, 110 document, 112 chat, 113 archive, 130 result mark, 200-240 closed with evaluation, 340 completed, 400 deleted, 410 canceled |

Names in answers (`StateTypeName`, `PriorityName`, ...) are localized display text; compare numbers.

## Errors from the API

Error answers carry `errorLabel` in the form `Exceptions.<Name>`. Frequent ones:

| errorLabel / text | Meaning |
|-------------------|---------|
| `Couldn't Set Current Position` | The position in the body is not the key's position (script exit 9) |
| `Exceptions.ApiKeyReadOnly` (HTTP 422) | The key is read-only: no write passes through it; a key without that mark, or a person in the web app, makes the change |
| `Exceptions.ApiKeyForAiEncryptedCustomer` (HTTP 422) | An AI key in a company with client-side encryption: nothing passes, reads included; an ordinary key or a person in the web app is needed |
| `Exceptions.ApiKeyIrreversibleOperationNotAllowed` (HTTP 422) | An AI key and an irreversible operation, see "What an AI key is refused" below; a company owner turns on "Дозволити ШІ незворотні дії" for that key, or a person does it in the web app |
| `Exceptions.MessageTooLong` | A note or message over 1500 visible characters or 20 lines; put the full text into a file of the same request |
| `Exceptions.TariffPermissionUnauthorizedException` | The company's tariff does not include the route, or the company is blocked for non-payment |
| `Exceptions.CustomerTariffLimitExceededException` | A tariff limit is reached, for example 500 new document events a month on Free; tell the user, do not retry |
| `Exceptions.RestoredNumberTaken` (HTTP 422) | `RestoreDocument`: the document's number is taken meanwhile; it stays in the trash. Ask, then repeat with `?WithNumberSuffix=true` (number "238/1") |
| `Exceptions.IdempotencyKeyReused` (HTTP 422) / `Exceptions.IdempotencyKeyInProgress` (HTTP 409) | The `Idempotency-Key` was used with another request / the first request with it is still running: wait `Retry-After` and repeat the same request |
| `Exceptions.NotActivePosition` | A target position is deactivated; leave it out |
| `Exceptions.OnlyDocumentExecutorManageMainFile` | A main file (`Type` 0) on a task; use `Type` 1 |
| `Exceptions.CannotAccessToFile` | `MainFileId` is not the current main version |
| `Exceptions.CouldNotPerformOperation` | The action is not allowed in the current state or for this role, for example closing a task controlled by another position |
| `Exceptions.DocumentHasAlreadyHasLink` | The link already exists; read `.../Links` first |

### What an AI key is refused

Until a company owner turns on "Дозволити ШІ незворотні дії" for the key, these are refused whatever the body says:

- **Deleting:** documents (to the trash and for good), tasks, plan rows, events, files for good, webhook subscriptions, and every record of dictionaries and settings. Not in this list: a file or its version, a link between documents, a picture of a card, a reaction.
- **People and rights:** `CreateAssignment`, `UpdateAssignment`, `UpdatePosition`, `SendEmployeeInvitation`, `ChangeEmployeeLogin`, `CreateDepartmentAdmin`, `UpdateRolePermissions`, `UpdateRolePositions`, `UpdateJournalPositions`, `UpdatePositionJournals`; `OpenAccessToPositionObjects`, `CloseAccessToPositionObjects`, `HandOverPositionObjects`, `ClosePositionTasks`, `ReplacePositionPropertyReferences`.
- **Dictionaries:** `ImportDictionaries`, `MergeAgent`, `MergePerson`, `MergeTag`, `UpdateOrganizationAllowInterCompanyCommunications`, `UpdatePropertyActive`.
- **Rules, templates, company:** `UpdateAutoRule`, `UpdateAutomatedProcessesWorking`, `PlanAutoRuleProcessing`, `LaunchDocumentAutoRules`, `ProcessDocumentAutoRules`; `UpdateTemplateFile`, `UpdateEMailTemplate`, `UpdateEMailTemplateText`, `CreateEMailTemplateLanguage`, `UpdateTemplateEMailItem`; `UpdateCustomerLocale`, `UpdateCustomerBillingSealedDocuments`, `RotateWebhookEndpointSecret`.
- **Sending outside:** `SendEMail`, `ReplaceEmailParticipant`, `OpenDocumentGuestAccess`, every sending, resending, withdrawal and recall through Vchasno and PTAKH.
- **Documents and the rest:** `AllowDocumentSignViolation`, `ViolateDocumentPlanItemSignature`, `UpdateDocumentPlanItemSignVerification`, `UploadFilePreview`, `UpdateCalendarEvent`, `CancelCalendarEvent`, `UpdateChatImage`, `WriteOffMaterialValuable`, `WriteOffPlannedMaterialValuable`.

Other operations are refused with the same error when their result cannot be undone:

- a person outside the company (or everyone with the link) would get access or an e-mail, also one who already takes part;
- a started plan row or a registration would send the document outside the company, or a refusal to sign would go to the counterparty through an exchange service;
- the change would violate a valid signature, delete the document in Vchasno or cancel its sending through PTAKH;
- the content of a file version or the template of a document is replaced, or removing a party deletes its plan rows;
- values go to the partner company that owns the document; an own organization joins or leaves the exchange between companies;
- the e-mail of a contact person with guest access changes, or a deactivation closes guest accesses.
