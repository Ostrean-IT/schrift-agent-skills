# Changing people, positions and departments through the API

Open this file before any write to assignments, positions, employees, departments or organizations through the External API, and before opening one position's objects to another. Find your operation by its `operationId` below and do its checks; they add to "Prepare - approve - roll back", "Irreversible operations" and "Checks at the moment of a change" in `SKILL.md`, they do not replace them. Send rules, journals, roles and department administrators are in [settings-writes.md](settings-writes.md).

**When a write is not there.** When an operation answers 404 or 405, tell the user it is not available on their server and offer the same change in the web app ("Адміністрування" -> "Довідники" -> "Організаційна структура"), with the same checks as steps.

**Every write here.** Read the record first and keep what you read: it is the way back. Name the person and the position in words, not only by id, and check there is no second one with the same name. After the write, read it back and report every field that differs from the request. After an error answer, read the record again before repeating: the change may already be saved.

**Your own key.** A key lives with its assignment. Read `GetCurrentAssignment` first: when the change ends that assignment, takes its roles away or blocks its employee, the key stops working or loses rights in the middle of the work. Say it and leave that step for last, or to another administrator.

## Which change does the person need?

Documents, tasks and correspondence belong to the position, not to the person. Ask what happens to the position before you choose the operations:

- **A new person on the same position** - end the old assignment, create the new one. The new holder sees the position's documents and tasks at once; nothing has to be handed over. Order:
  1. Read `ListPositionAssignments`; keep the old assignment's roles, access level and dates.
  2. Read the company setting that closes personal chats when the assigned employee changes ("Закривати доступ до особистих чатів при зміні призначеного співробітника", `ListCustomerSettings`) and say what the new holder will not see.
  3. End the old staff assignment (`UpdateAssignment`), then create the new one (`CreateAssignment`) with a start later than that end: overlapping staff assignments are refused.
  4. Read `ListPositionAssignments` again, then invite the person (`SendEmployeeInvitation`) if they have no user account yet.
- **Someone covers for a while** - a second assignment on the same position: acting (type 2) or referent (type 3), with an end date. The staff assignment stays.
- **The position is closed or its work moves to another position** - hand the objects over first, while the position is still active, and only then deactivate it (see "Opening a position's objects to another position" and `UpdatePosition`).
- **The person must lose access now** (a lost phone, a conflict) - `UpdateEmployeeLock`; the assignment and the work stay where they are.

Rules, templates and open plan rows that name the position keep naming it. Show them to the user (`SKILL.md`, "A rule step addressed to a position").

## Assignments

- **`UpdateAssignment` (any change):** always send `AssignmentEndDate`. Left out or null, it makes the assignment open-ended, even when you change only the roles or the access level: a person hired until a date keeps access after it, and so do the API keys of that assignment. Read the current end date and send it back; leave it out only when the user asked for an open-ended assignment.
- **`UpdateAssignment` (`AssignmentEndDate`, ending):** this is how a person leaves a position; the history stays. With no other current assignment the person loses the company, and the API keys of the assignment are deleted: ask which integrations use them. When the assignment is the staff one and the company closes personal chats on a change, those chats close too. Show the person's other assignments (`ListEmployeeAssignments`) and ask whether they end as well.
- **`UpdateAssignment` (`AssignmentStartDate`):** written only when it lies in the future; a past date is ignored without an error. Read it back.
- **`UpdateAssignment` (`Roles`, `AddRoles`, `DeleteRoles`):** `Roles` replaces the whole set. To give or take one role use `AddRoles` or `DeleteRoles`. A role must first belong to the position.
- **`CreateAssignment`:** without `Roles` the person gets every role of the position. Show the roles (`ListPositionRoles`) and the access level in words - 30 basic, 20 also confidential, 10 also secret documents - and ask; the numbers grow as the access shrinks. When you do send `Roles`, include a base role.
- **`CreateAssignment` (type 1, staff):** automation rules with the trigger "Нове штатне призначення на посаду" start for the new holder. Find the active rules with this trigger and say what they will open or send.
- **`CreateAssignment` (refusals):** one staff and one acting person per position at a time, and one link of a person to a position at a time. An inactive position or employee and a position of the legal structure are refused. On the free tariff the user limit is checked. Do these checks before you end the predecessor's assignment, otherwise the position stays empty.
- **`CreateAssignment`, `UpdateAssignment` (letters):** about a minute later the employee gets an e-mail about the assignments that are in effect or still ahead; for an acting person or a referent the staff employee of the position gets one too. It cannot be recalled: say it before the write.
- **An owner's assignment:** another employee may change it only after the owner has been inactive for 14 days, and the company always keeps at least one owner. Give the role "Власник" to another staff assignment first.
- **`DeleteAssignment`:** only for an assignment created by mistake. It is refused once the assignment was used in events, and it takes the assignment's roles and API keys with it. For a person who leaves, end the assignment instead.

## Opening a position's objects to another position

`OpenAccessToPositionObjects` gives the target position access to documents and tasks of the source position. **It is not a transfer:** the source keeps its access, and the target does not become the owner of the documents or the executor of the tasks. When the user says "hand over everything", ask whether seeing is enough. To move ownership and open tasks use `HandOverPositionObjects`: the source loses its access and it cannot be undone. `CloseAccessToPositionObjects` only takes the access away, `ClosePositionTasks` closes signings and approvals nobody can perform any more (not execution tasks); neither can be undone. All of them go through the same queue and are followed the same way. In the web app: position -> "Змінити доступ до об'єктів".

1. **Count.** `GetPositionObjectCounters` (documents, projects, active tasks, valuables), `GetPositionPrivateObjects` (personal chats), `ListPositionPropertyReferences` (records where the position is a field value; it covers only kinds of records the key may change). Show the numbers. Valuables and field values do not move with the objects.
2. **Choose.** The request opens only the listed `DocumentId` and `TaskId`; take them from `ListPositionObjects`, all pages, and compare the count with `GetPositionObjectsTotal`. These reads show titles of objects the key's own employee may not open: do not retell them beyond what the choice needs.
3. **Tasks.** A task listed together with its document is not opened and is not reported as skipped. Set `IsOpenAccessToTasks` to open the tasks of the listed documents.
4. **Personal chats.** Always send `IsIncludeClosedPrivateObjects`, false unless the user asked for the chats: true adds every closed personal chat of the source position, not only the listed ones. Say whose correspondence will be read, and by whom, and get a separate yes.
5. **Check the queue.** The company runs one such process at a time, for any position. When `ListActivePositionHandoverProcesses` is not empty, wait: a new request still returns an identifier but may open nothing.
6. **Ask, then start.** Name both positions, the numbers and whether the target is notified (`IsNotifyTarget`). Say that a cancellation does not take back what is already open. Keep the lists you sent.
7. **Follow it.** Read `GetPositionHandoverProcess` until it ends; states 5 and 7 are failures. Report the `Failures`, then check a few objects from the target's side. An identifier in the answer is not yet a result.

- **`CancelPositionHandoverProcess`:** it stops any process of the company, also one that another person started from the web app. Check whose it is and ask; what was processed stays changed.
- **A position with the role "Власник":** these reads and the opening work only for a key whose employee is an owner, and not for a super-administrator key.

## Positions

- **`CreatePosition`:** the new position gets the base roles, the right "Реєстрація" in every active journal of its department and informing in both directions with the positions of the department. Say it, and ask whether it should register documents; `UpdatePositionJournals` takes the right away.
- **`UpdatePosition` (`DepartmentId`):** moves the position. Its roles, documents and tasks go with it; ask whether its journals and send rules should change, and read them after the move.
- **`UpdatePosition` (`PositionRoles`, `IsChecked` false):** the role leaves every assignment on the position at once, and giving it back to the position does not give it back to the people. Name the holders and ask. A role added to the position does not reach existing assignments: use `UpdateAssignment` `AddRoles`.
- **`UpdatePosition` (`OfficialPositionId`):** a legal position belongs to one working position: linking it here takes it from the other one, whose external contacts then see something else. Find the present holder and ask.
- **`UpdatePosition` (`IsActive` false):** refused while the position has a current assignment, a head role (department or functional), a link to a legal or working position, or valuables. **Open tasks do not stop it:** they stay on a position nobody holds. Count active tasks and projects first (`GetPositionObjectCounters`) and hand them over while the position is active; the web app offers the handover only for an active position.
- **`DeletePosition`:** a position that was ever used is refused; deactivate it. A deleted one takes its roles, send rules, journal rights and department administration with it.

## Employees

- **`CreateEmployee`:** gives no access and sends no letter. The person needs an assignment, then `SendEmployeeInvitation`. Search `ListEmployees` by name and e-mail first, inactive ones too: a second card for the same person splits the history.
- **`SendEmployeeInvitation`:** sends a letter at once, and the address becomes the person's login: spell it back to the user and ask. It needs an assignment that is already in effect, so for a future start date invite on the start day.
- **`UpdateEmployee`:** an empty string clears a text field, so leave out what does not change. For a person who already has a user account the e-mail and the language are ignored without an error: read them back and say that the person changes the login (`ChangeEmployeeLogin` is for companies with SSO). `IsValidated` sent without `ValidationDescription` and `ExpirationValidationDate` clears both.
- **`UpdateEmployee` (`IsActive` false):** archives the card; refused while the person has a current assignment. End the assignments first.
- **`UpdateEmployeeLock`:** closes this company to the person at once on every device; they stay signed in to their own account and other companies, so for a lost phone they also end that session themselves. Assignments, documents and tasks stay, so new work keeps coming to the position - ask who covers it. The employee's API keys are refused at once too, on every assignment, with the general answer `OstreanForbiddenException` that does not name the block; they are not deleted and work again after the block is lifted. Ask which integrations use them. Always send `IsLockedOut`: left out, it means false and **restores** the access. Refused for yourself, for a person without a user account or a current assignment, and for an owner whose access changed less than an hour ago. The block lifts by itself when the person has no current assignment left, so a later assignment lets them in again.
- **`DeleteEmployee`:** refused once other records refer to the card; otherwise nothing restores it. Offer `IsActive` false instead.

## Departments and organizations

- **`UpdateDepartment` (move):** send the organization (`OrganizationId` or its key) together with the parent. A parent alone is ignored without an error; an organization alone puts the department at the top level. Read the place back.
- **`UpdateDepartment` (`DepartmentIndex`):** changes the codes of all departments below it too. When the code is part of registration numbers, new numbers change; ask.
- **`UpdateDepartment` (`DepartmentHeadPositionId`):** the head can be replaced but not cleared with this field. Say who stops being the head; rules and routes that address the head follow the new one.
- **`UpdateDepartment` (`IsActive` false):** refused while it has active child departments, positions or journals: they go first. Show the list and the order.
- **`CreateDepartment`:** registration journals are made only with `CreateJournals` true. Ask whether the department registers its own documents.
- **`DeleteDepartment`, `DeleteOrganization`:** a delete covers the whole branch: child departments, positions and journals. Refused while a position or journal inside was used, or settings name any of them; an unused branch goes without a further question. Read the branch, show it in full and offer deactivation. Nothing restores it.

## Many people at once

`ImportDictionaries` takes the same records in lists and follows the same rules, so every check above holds for each row; a missing `AssignmentEndDate` in `ModifyAssignments` makes all those assignments open-ended at once. Before the call, show the number of rows by kind and a few examples in words, and keep the present values of everything it changes. After it, read the status of every row: skipped and not found rows do not fail the whole call.

**A key "for AI":** until a company owner allows irreversible actions for that key, it is refused the import, every delete, `CreateAssignment` and `UpdateAssignment`, any `UpdatePosition`, `SendEmployeeInvitation`, `ChangeEmployeeLogin`, opening, handing over or closing a position's objects and tasks. Creating or changing an employee, `UpdateEmployeeLock`, `RevokeEmployeeInvitation`, `CreatePosition`, and creating or changing a department or organization work without that permission; that is no reason to skip the question.
