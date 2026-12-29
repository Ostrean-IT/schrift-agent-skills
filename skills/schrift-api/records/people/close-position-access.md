# Take a position's access to documents away

**Asks like:** забрати доступ до документів у посади, закрити доступ колишньому відділу, посада бачить зайве, закрыть доступ к старым документам, прибрати доступ до всіх документів
**In short:** Removes a position's access to chosen or all objects. It cannot be undone, and without a recipient signatures it owes are refused in its name.
**Not this:** passing the work on -> `hand-over-position-work.md`; stopping a person, not a position -> `block-employee.md`, `end-assignment.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> "Змінити доступ до об'єктів" -> "Закриття доступу".
API: `CloseAccessToPositionObjects`; `ClosePositionTasks` separately withdraws signatures, approvals, registrations and resolutions nobody can do any more.

## Who can
The right "Управління доступом до об'єктів" with change level: by default "Власник" and "Адміністратор", not a department administrator. For a position with "Власник" - only a staff owner.

## Before you start
The position is active and no other access process runs in the company. Documents seen through a journal stay visible until the right to read the journal is taken away.

## Already filled in
No objects are ticked.

## Steps
1. "Закриття доступу".
2. Tick "Усі об'єкти, до яких доступ може бути закритий", or "Контрольні задачі, крім задач виконання" / "Незареєстрованих документів в управлінні та задач виконання", or choose objects.
3. With unregistered documents and execution tasks included, choose "Одержувач": it becomes their owner and executor.
4. **Cannot be undone:** press "Виконати", then read the list of what was not processed.

## What it does not do
- Without a recipient execution tasks are not closed: the position keeps access to them.
- The recipient gets only what it takes over and copies of ended requests, not the rest.
- **Another way:** documents whose journal the position may read stay open ("Доступ вихідної посади не закрито: посада має право читання журналу реєстрації цього документа"): take that right away first. They also stay open while the position still has an unfinished request in them. A person who sees the same object through another position or a substitution still sees it.
- A one-time action: it does not stop documents sent to the position later.

## What happens by itself and to others
- With a document the position also loses its tasks; the tasks themselves are not finished.
- Without a recipient documents waiting for its signature or approval are refused in its name; requests it sent are withdrawn. With a recipient the signature passes to the recipient.
- With `ClosePositionTasks` nothing is refused: the requests are withdrawn and their authors notified.
- Everyone who works on the position, the substitute too, stops seeing the closed objects.

## Limits
One process at a time per company.

## Undo
None. Another position that still has the objects can open them again -> `open-position-objects-to-another-position.md`, but refused and withdrawn requests do not return.

## Related
- when someone continues the work: `hand-over-position-work.md`
- whole situation: `abolish-or-merge-positions.md`
