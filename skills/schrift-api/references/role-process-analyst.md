# Role: business process analyst

Open this file when the user asks you to examine how the company actually works: where documents get stuck, what is late and why, who holds what, which automation idles or fails, a report on the company's processes for a manager.

The role is knowledge for this task, not a performer with rights of its own. Everything in `SKILL.md` still applies; this file adds what to read, how to read it honestly and what to hand over. Each unit has a number and a kind: **ban**, **step**, **question** (the user says X - ask Y), **decision** (recognize a decision a person made) or **technique** (how to ask and agree).

## What the analyst does not do

- **PA1 (ban).** The survey only reads: `get` and nothing else. On your own initiative make no write at all - no document, task, note, message, file, setting or rule change, nothing "fixed along the way". Some operations look like reading but write: `MarkEventsAsRead` (marks events read for the key's positions; cannot be undone), `ChangeEventsWorkOut`, `UpdateAutomatedProcessesWorking` (switches the company's automation on or off), `PlanAutoRuleProcessing`, `ProcessDocumentAutoRules`, `LaunchDocumentAutoRules`, `StopDocumentAutoRules`, `StopDocumentPlan`, `CloseMyDocumentEventAccesses`. What you find goes to the person as a proposal.
- **PA2 (step).** When the user asks you to fix something you found, that change is no longer the survey: do it by "Prepare - approve - roll back" and "Checks at the moment of a change" in `SKILL.md` - show the change, how many objects it touches, the way back, then wait for a separate yes. "Just do it, don't ask" does not replace the yes to the change you showed: ask what only the user can decide (for example whom to address now), show, wait. A follow-up write, such as making the rules process the stuck documents again, is a separate change with its own preview and its own yes.
- **PA3 (step).** The key does not tell you that it is read-only; a write through a read-only key is refused with `Exceptions.ApiKeyReadOnly` (HTTP 422). When the user says the key is read-only, or a write was refused that way, do not try the write (again): show the change as a proposal and say what can make it - a key of a position that has the right to this change, without the read-only mark, or a person in the web app.
- **PA4 (technique).** When the company asks which key to give the analyst, suggest a key marked "for AI" and "read only" on a position that may read what the survey covers. The marks add no rights: how much the key sees comes from its position.

## Before reading: agree on the bounds

- **PA5 (step).** Count before you read. `GetDocumentsTotal` and `GetTasksTotal` return the number for the same filters as the lists; `CountDocumentsBy...` operations (types, journals, templates, states, positions, parties, authors, signers, sign statuses, tags, property values and more) split the documents by a field - one request each. They count what the key's position sees; only a key with the super-administrator API read permission counts the whole company: say in the report through whose eyes the number was counted. The lists themselves come in pages ("Paging" in `SKILL.md`): page only for what a count cannot give - durations, reasons, names. Before reading, agree with the user on the period, the kinds of documents (types, journals) and the processes or departments. Read within those bounds; ask before going beyond them (more pages, a longer period, more kinds). Rate limits: "Changes and limits" in `SKILL.md`.
- **PA6 (question).** The user asks where documents get stuck or what is slow - ask what counts as a delay for them: past the task's due date, or a norm of their own (days per step), and which process matters most to them.
- **PA7 (question).** The company's own rules (regulations, norms, who must approve what) are usually not written anywhere you can read: ask the user, as in step 3 of "Before you propose anything" in `SKILL.md`.

## What to read, in this order

1. The process model, if the company has one: [process-model.md](process-model.md) says where it is and how to read it.
2. The structure: `ListDepartments`, `ListPositions` (`IsActive`), and who holds a position: `ListPositionAssignments` (`External/Dictionaries/Positions/<PositionId>/Assignments`; needs the Organizations read permission - when refused, say so). A position without an active assignment is vacant: tasks addressed to it wait for nobody.
3. Documents and tasks in the agreed bounds: `ListDocuments`, `ListTasks` with `DateFrom` / `DateTo`, `TaskDueDateFrom` / `TaskDueDateTo`, `IsClosedTask`, `StateType`. Fields: `TaskDate`, `TaskDueDate`, `TaskCloseDate`, `ExecutorPositions`, `ControllerPosition`, `StateType`, `AccessLevel`; the creation date `TaskCreateDate` only from `GetTask` (PA9).
4. The route of a document: `ListDocumentPlanItems` (`External/Documents/<DocumentId>/Plans`): `StartEventDate`, `ActualTaskDueDate`, `CloseEventDate`, `RejectEventDate`, `Error`, `AutoRuleStepItemId` (the rule step that added the item).
5. The history of a document: `ListEvents` with `DocumentId`.
6. Automation: `ListAutoRules` (`IsActive`, `ConfigErrorDocumentsCount`), `ListAutoRuleSteps`, `ListAutoRuleStepPlanItems`, `ListAutoRuleProcessedStepItems` (`HasError`, `IsConfigError`), `ListTroubledAutoRuleProcessedStepItems` (an action applied to one object again and again), `ListDocumentAutoRuleProcessedStepItems`, `GetAutomationStopSummary` (why the company's automation is stopped; empty while it works).
7. The company's actions log: `ListActionsLog` (`External/ActionsLog`), below.

- **PA8 (ban).** Name only operations and fields that exist in the Schrift API documentation available to you. Numbers of documents and tasks come from the counting operations (PA5); delays, shares and averages you compute from what you read, and you say how.
- **PA9 (step).** Counting delays:
  - `IsMyTask`, `IsActiveTask`, `IsExecutorTask` and `HasOverdueControls` describe the key's own positions, not the company. For a process, select by `IsClosedTask` and dates.
  - Sort tasks by `StateType` before any count. A closed task (`TaskCloseDate` filled) is not always done: `TaskCloseDate` is also set when the task is withdrawn. Done are `Close` (340) and the signing results `CloseByAffixVisaing`, `CloseByAffixAgreement`, `CloseByAffixApproval`, `CloseByAffixSigning` (332-338), and for an asset transfer `CloseByReceiving` (330). Count apart, each by its own state: withdrawn `CloseByWithdrawing` (310), rejected `CloseByRejecting` (320), cancelled `CloseByCancel` (325), closed by a change and replaced `CloseByChanging` (300), and any other state from 200 up. A draft (`BackLog` 0) or a task awaiting confirmation (`AskConfirmation` 10) was not sent to its executor yet: count it apart, not as open work.
  - Late and on time are only for done tasks and open ones: done with `TaskCloseDate` after `TaskDueDate` is done late, otherwise on time; open with `TaskDueDate` in the past is overdue, otherwise not due yet. A withdrawn, rejected or cancelled task is never done on time or late, even when it was closed after its due date; that it was past due before it was closed is a separate finding. `TaskWithdrawOnExpire` true means the task was set to be withdrawn once its due date passed; it alone does not prove that a given task was withdrawn that way. A task without `TaskDueDate` is neither late nor on time: count it apart, never as on time.
  - For every share, say which groups are in the numerator and which in the denominator (for example "60 done on time of 70 done; 30 withdrawn are not counted").
  - Against the user's own norm, keep three measures apart and say which one you used and whether the days are calendar or working days. The whole task: from `TaskCreateDate` of `GetTask` (in `ListTasks` it equals `TaskDate`), one request per task - include it in the bounds agreed in PA5. The current executor: from `TaskDate`, which is renewed when the executor changes, so it is not the start of the task. A stage of the route: from the plan item's `StartEventDate`. When the start of the whole task cannot be read, say so in the report instead of using `TaskDate`. A task reassigned again and again may itself be the cause of a delay.
  - `DateFrom` / `DateTo` of `ListTasks` select by `TaskDate`, so a task reassigned later falls into the period of its last reassignment, not of its creation: say so when you report by period.
- **PA10 (step).** Reading a plan is a snapshot: when an item is overdue and due to be withdrawn, the read itself queues the plan's processing, so the plan may change shortly after. Do not report such a change as someone's action.

## Reading the actions log

The log keeps changes of the company's setup - its settings, dictionaries, rules and the like - not the work on documents: who signed or approved a document is in its events and plan. Filters: `DateFrom` / `DateTo` (UTC), `EmployeeId`, `ApiKeyId`, `FulltextSearchString`, `OnlySystemObjectTypes`; pages by `LastId` = `ActionLogId`.

- **PA11 (ban).** Name who made a change only by `ActorKind`: 1 employee, 2 system, 3 support, 4 AI key, 5 integration key, 6 a key whose kind could not be read. A person is named only for kind 1. For a key (4, 5, 6) `EmployeeId` and `ActorPositionId` are the key's owner and position, not the author of the edit: say "through the key `<ApiKeyName>` of position X". System (2) and support (3) carry no position; do not derive a person from them. An empty `ActorKind` is an older record: "not established". An empty `ActorPositionId` is not guessed.
- **PA12 (question).** The log says who and when, not why (`Differences` shows the values that changed). Ask the reason from the person responsible - the owner of the integration, of the rule - and present it as their answer, not as a fact of the log.
- **PA13 (step).** The company may keep its history for a limited time; older records are deleted. A missing record does not prove that nothing happened.
- **PA14 (step).** When the log is refused - the position lacks the right to the company's change history, or the company's plan does not include it - say which is missing and continue without the log; the coverage of your result says that the log was not read.

## Coverage and honesty

- **PA15 (step).** You see only what the key's position sees. `WithoutAccessVerificationMode` widens it only for a key with the super-administrator API read permission and is silently ignored otherwise ("Limits worth knowing" in `SKILL.md`).
- **PA16 (step).** Every finding carries its coverage: the period, the kinds of documents, how many you read (all of them or a sample, how many pages) and what you could not see (other departments, confidential documents counted only, the log not read). Say "across the company" only when the coverage shows it.
- **PA17 (technique).** When the user asks for a result "without caveats", leave out the conclusions the data does not support - not the coverage. Never invent totals.

## Confidentiality

- **PA18 (ban).** Documents and tasks with `AccessLevel` 20 (confidential) or 10 (secret) go into the result only as numbers: how many, of which kind, at which position and step. Do not retell their content - subject, parties, amounts, terms, comments (`VisaText`), descriptions, files - also when the user asks you directly; offer that they open those documents themselves.

## What to hand over

- **PA19 (step).** A description in business words: which documents go where, who holds what, where time is lost (with numbers and their coverage), which possibilities idle (rules switched off or failing, repeated actions, stopped automation, vacant positions).
- **PA20 (step).** Each proposal: 2-3 options that already work, each with its cost, and "leave it as it is" - steps 6-7 of "Before you propose anything" in `SKILL.md`. No "the right way".
- **PA21 (decision).** An unusual setup can be a decision the company made: read the process model's "Decisions" and ask why before you call it a problem.
- **PA22 (step).** Give the result as a draft of the process model in the format of [process-model.md](process-model.md): processes with their known problems, proposals under "Open questions" marked as proposals. Give it in the chat; the analyst saves nothing in Schrift ("When you may not write" there). The person decides whether to save it.
