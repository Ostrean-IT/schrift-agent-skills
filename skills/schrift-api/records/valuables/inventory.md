# Inventory of valuables

**Asks like:** провести інвентаризацію, как проверить наличие имущества у сотрудников, чому створилась задача інвентаризації, вимкнути автоматичну інвентаризацію, не можу завершити інвентаризацію
**In short:** An inventory is a task in which a holder confirms each valuable they are responsible for. It is created by hand or by the company schedule.
**Not this:** moving a valuable -> `hand-over-or-write-off.md`.

## Where
- By hand: create a task and in the window title switch "виконання" to "інвентаризації цінностей".
- Schedule: "Загальні налаштування" -> "Задача інвентаризації цінностей".
- API: `CreateMaterialValuableInventory`, `ConfirmInventoryMaterialValuable`, `CompleteMaterialValuableInventory`.

## Who can
Schedule: the right "Загальні налаштування", change level; by default only the owner has it, an administrator only sees it. By hand only holders of valuables whom you may assign tasks are offered.

## Before you start
There are valuables on record.

## Already filled in
A new company has the schedule switched on: once a year on 1 December, with 10 days to do it. The task is named "Провести інвентаризацію цінностей".

## Steps
1. Create the task or set "Проводити раз у" ("Рік" - December, "Квартал" - March, June, September and December), "День місяця" (the day in that month) and "Автоматичне створення задач підтвердження цінностей".
2. The holder presses "Підтвердити наявність" for each valuable ("Скасувати підтвердження" takes it back).
3. "Підтвердити інвентаризацію" finishes it.

## What it does not do
- It finds only what is already on record.
- It cannot be finished until every current valuable of the holder, not written off and not deleted, is confirmed.
- The schedule does not create a second task while the position has an active one; creating by hand does not prevent a second one.
- The schedule skips positions that have no active employee.

## What happens by itself and to others
- The list shows the current holdings, not a snapshot of the start day: it changes with transfers.
- The head of the holder's department gets a copy of the task, both by hand and by schedule; if the holder is that head, the head of the parent department does. No copy if there is no active head.
- A valuable without access is shown without its name.
- To switch the schedule off, untick "Автоматичне створення задач підтвердження цінностей".

## Limits
The automatic launch runs on the chosen day and up to seven days after it.

## Undo
A confirmation of a line can be taken back until the inventory is finished; a finished inventory is not changed.

## Related
- `hand-over-or-write-off.md`
- `register-valuable.md`
