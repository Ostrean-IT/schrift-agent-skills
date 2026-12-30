# Personal chats when the holder of a position changes

**Asks like:** новий співробітник бачить переписку попередника, сховати особисті чати, зникли особисті чати після призначення, личная переписка уволенного, як відкрити закриті чати
**In short:** Personal chats belong to the position, so the next holder reads them unless the company turned on their closing. It works at each change of the staff holder, also when somebody comes to a vacant position: still in time until the new staff assignment starts.
**Not this:** ordinary documents, tasks and group chats - they stay with the position.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Загальні налаштування" -> "Закривати доступ до особистих чатів при зміні призначеного співробітника".
Reopening: "Змінити доступ до об'єктів" of the position -> "Відкриття доступу" -> "Включно із закритими особистими чатами". API: `GetPositionPrivateObjects`, `OpenAccessToPositionObjects`.

## Who can
The setting: the right "Загальні налаштування" (change), by default only "Власник". Reopening: the right "Управління доступом до об'єктів" (change), by default "Власник" and "Адміністратор" (owner positions - `hand-over-position-work.md`); while the setting is on, chats going to another person's position also need "Загальні налаштування" with change.

## Before you start
Turn the setting on before the predecessor leaves. If they are already taken off and the new staff assignment has not started yet, turn it on now: the chats close when it starts.

## Already filled in
**Opens access:** the setting is off by default, so the next holder reads the predecessor's personal chats. In a handover "Включно з особистими чатами" ticks itself while the setting is off, or when all these chats belong to the employee who also holds the target position.

## Steps
1. Turn the setting on and save.
2. Change the staff holder -> `end-assignment.md`, `assign-person-to-position.md`.
3. To give closed chats to another position: in the source position's window choose the target, tick "Включно із закритими особистими чатами", press "Виконати".

## What it does not do
- **Another way:** appointing an acting person or a referent closes nothing: while the staff holder stays, they read the position's personal chats. Chats closed by a change of the staff holder are closed for everyone on the position, them too; chats where a task waits for the position stay open to all of them, the next holder too.
- Does not close anything at once when turned on, nor for a new holder whose assignment has already started.
- Does not delete chats: the other participant keeps them.

## What happens by itself and to others
- With the setting on, any change of the staff holder (ending the assignment, or a new holder on a vacant position) closes the position's personal chats and notes in the background, except those where a task still waits for the position.
- **Opens access:** a reopened chat shows all its messages to the new position.
- In a handover to another person's position with the setting on, chats are skipped if the one who runs it may not change "Загальні налаштування": "Особисті чати іншого співробітника буде пропущено: для них потрібне право «Загальні налаштування» з рівнем «Зміна»."

## Limits
A chat of two active positions has no place for a third: "Особистий чат: усі місця зайняті, нову посаду додати не можна"; a handover with "Включно з особистими чатами" moves it instead.

"Особистий чат: не вдалося визначити його початковий склад": Schrift does not know how many participants this chat had, so it is skipped, and repeating gives the same. The chat is not lost: its participants keep it and can pass on what is needed in a new chat with the new holder.

## Undo
Turning the setting off opens nothing. A closed chat can be opened to another position; it cannot be opened back to the same position this way, because the source position cannot be chosen as the target.

## Related
- `hand-over-position-work.md`, `employee-leaves.md`
