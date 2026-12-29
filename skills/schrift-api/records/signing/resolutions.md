# Resolutions and assignments on a document

**Asks like:** накласти резолюцію, директор має розписати вхідний лист, доручення по документу, створилося два однакових завдання, документ не реєструється через «До виконання»
**In short:** "Розсилка та резолюції" plans who executes, considers or reads the document; these rows go out at registration. "Надіслати документ" sends **new** rows and leaves the planned ones waiting, so entering the same people twice assigns them twice.
**Not this:** a task not tied to sending the document -> `../tasks/give-task.md`; a reading or execution row in the signing process -> `inform-or-execute-row.md`.

## Where
- Document -> "Розсилка та резолюції": rows "До виконання", "До розгляду" (a resolution is expected), "До відома".
- "Створити резолюцію" by the person considering; then "Надіслати резолюцію" or "Надіслати всі пункти цієї резолюції".
- API: `LaunchDocumentPlanItemResolution`, `LaunchDocumentPlanItemChildResolutions`, `CloseTaskResolution`.

## Who can
- Rows: a position with access to the document whose role works with documents; a row with a stage - as any route row (`send-for-signing.md`); deleting a locked row needs "Особливі права в документах".
- The resolution: the person who got the consideration task; an assistant can prepare it with "Зберегти як чернетку".

## Before you start
- Check the list before registering: everything waiting goes out then.

## Already filled in
- The resolution task has no due date.
- A "До виконання" row makes a task with a subject, a term, an executor and a controller; another controller can be chosen in the row.

## Steps
1. Add rows with performers, stage and terms.
2. Register the document (or "Надіслати документ" to send now).
3. The considering person creates items and sends them.

## What it does not do
- **Does not work when:** the items are only created: draft items reach nobody until sent.
- "Скасувати задачу резолюції" closes consideration without items.
- A linked task from the "Задачі" tab does not by itself open the document to its performer.

## What happens by itself and to others
- **Opens access:** everyone a sent row names gets the document and the task or notice.
- Creating items closes nothing; sending an item closes the consideration task as "Розглянуто".
- A later stage starts when the tasks of the previous one are closed.
- If a planned row cannot be sent at registration, registration is undone and the document stays a project: correct the row.
- **Two look-alike "До виконання":** in "Процес підписання" with a stage it keeps the document from being ready for registration until it is closed (any outcome, cancellation too, no signature needed); in "Розсилка та резолюції" it starts at registration and affects nothing before. A row without a stage does not hold. By itself, without signatures, it does not make a document signed.

## Limits
- Templates and automation rules can plan these rows ahead (rule action "Створити задачу").

## Undo
- Delete unsent rows; a sent item's task is cancelled from its row.

## Related
- usually next: `../tasks/give-task.md`
- see `auto-sending.md`, `order-and-stages.md`
