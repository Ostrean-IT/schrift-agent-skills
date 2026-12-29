# Hand over a position's work to a successor

**Asks like:** передача справ, передати документи іншому співробітнику, передать дела при увольнении, перенести всі задачі на іншу посаду, хто забере документи після звільнення, немає кнопки «Змінити доступ до об'єктів», адмін підрозділу не може забрати доступ до документа, особистий чат не передано
**In short:** Moves ownership, open tasks and access from one position to another. It cannot be undone, and it is not needed when a new person takes the same position: the work belongs to the position.
**Not this:** new holder of the same position -> `assign-person-to-position.md`; both keep access -> `open-position-objects-to-another-position.md`; take away without giving -> `close-position-access.md`; one document -> `../documents/change-owner.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> "Змінити доступ до об'єктів" -> "Передача об'єктів".
API: `HandOverPositionObjects`; before it `GetPositionObjectCounters`, `ListPositionObjects`; card field values `ReplacePositionPropertyReferences`; progress `GetPositionHandoverProcess`.

## Who can
The right "Управління доступом до об'єктів" (change): by default "Власник" and "Адміністратор", not a department administrator.
**Another way:** the company's own role with this right, given to the position, lets a department administrator or anybody else do it -> `create-role.md`. It is not limited to their departments: they can take or open to themselves the objects of any position except one with "Власник".
A position with "Власник": only a staff owner with that position chosen; otherwise "Цю дію може виконати тільки співробітник, який має штатне призначення з роллю Власник".

## Before you start
- **Does not work when:** the source position is archived: there is no button, so hand over before archiving. An active position has it even with no objects.
- The target is another active position, not a person.
- Only one such process runs in the company at a time.
- To close documents seen through a registration journal, first take away the right to read that journal.

## Already filled in
- "Передача об'єктів" is chosen; no objects are ticked.
- "Замінити посаду в атрибутах контрагентів і таблиць" is ticked (shown if the position is named there) and runs even with no objects chosen.
- "Включно з особистими чатами" appears after the target is chosen and ticks itself while the protection in `personal-chats-on-staff-change.md` is off, or when the same person holds both positions; unticked chats are skipped.
- Changing the mode clears the target and the choices.

## Steps
1. Choose "Цільова посада".
2. Tick "Усі об'єкти, доступні для передачі", or only "Контрольні задачі (Нагадування не будуть закриті)" / "Незареєстровані документи в управлінні", or "Вибрати об'єкти".
3. **Cannot be undone:** check the ticks for field values and personal chats, then press "Виконати" and keep the window open.
4. Read the result and then the skipped objects - they stay on the source and need a decision before its assignments end: "Операцію успішно завершено", or "Операцію завершено, але деякі об'єкти було пропущено" with reasons.

## What it does not do
Does not move valuables (section "Цінності"), rights to journals, roles, communication rules, the mailbox, or places in templates, routes and rules that name the position. It does not archive the position or end assignments.

## What happens by itself and to others
- Child tasks of the chosen objects go with them by themselves.
- The target gets the documents with all events the source saw, owns unregistered documents, chats and folders, and becomes executor or controller of execution tasks.
- A signature or approval the source owes passes to the target without a refusal; in a group where others still answer, the source just leaves.
- Signature and approval requests the source sent are withdrawn and must be sent again; registration, due-date and result requests are cancelled or refused, controls are removed.
- **Another way:** the source keeps access where it reads a journal or something still waits for it; such objects are listed as failed though the target has them. A personal chat is different: with "Особистий чат не передано: доступ вихідної посади неможливо закрити" it was not moved at all. Finish what still waits for the source in that chat, or take away its right to read the journal, then hand over that chat again.
- Events and signatures already made keep the former participant.
- The target is not notified about the opened access.
- Messages the source scheduled for later are not passed to the target: where the source loses access they are removed unsent, with no notice; where it keeps access they still go out -> `../communications/write-message.md`.

## Limits
An error in one object skips only that object.

## Undo
None. "Перервати" stops the rest, but "Вже передані об'єкти не будуть повернуті поточній посаді". A reverse handover also takes the target's own objects unless you pick them one by one.

## Related
- usually next: `end-assignment.md`, `delete-position.md`
- whole situations: `employee-leaves.md`, `abolish-or-merge-positions.md`
