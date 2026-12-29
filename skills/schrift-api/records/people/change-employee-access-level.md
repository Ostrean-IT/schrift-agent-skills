# Change the access level of a person on a position

**Asks like:** змінити рівень доступу співробітника, не бачить секретний документ, понизить уровень доступа, людина бачить зайве, базовий конфіденційний секретний
**In short:** The level of an assignment decides which documents of the position the person can open: only those not above it. It belongs to the assignment, so a new holder does not inherit it.
**Not this:** what the person may do -> `change-roles-of-one-employee.md` or `give-role-to-position.md`; the level of one document -> `../documents/confidential-documents.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> tab "Призначення" -> "Редагувати призначення" -> "Рівень доступу"; the same from the position in "Організаційна структура".
- API: `UpdateAssignment`; send the end date too, because without it the assignment becomes endless. No bulk way in the web app.

## Who can
The same people as for changing dates, see `assignment-dates.md`.

## Before you start
The assignment has not ended and the employee and position are active; otherwise there is no edit icon.

## Already filled in
The current level. For a new assignment: "Конфіденційний" (the middle one), from the employee's card and from the position alike.

## Steps
1. Press "Редагувати призначення".
2. Choose "Базовий", "Конфіденційний" or "Секретний".
3. Check the warning "Буде втрачено доступ до об'єктів" with a count, if shown.
4. Press "Зберегти".

## What it does not do
- Does not change the level of other holders of the position: each assignment has its own, so an acting person or a referent may have a lower one than the staff holder.
- **Another way:** the person may still see the object through another position or a substitution: each of their assignments has its own level.
- Does not open anything by itself: even "Секретний" shows only documents already open to the position.

## What happens by itself and to others
- It works at once: after lowering, the person stops seeing higher-level objects, the ones they worked on too; after raising, sees them again.
- The position keeps these objects.
- **Sends a message:** about a minute later the person gets a letter about the changed assignment, if they have an account.

## Limits
Three levels; you cannot add your own.

## Undo
Set the former level.

## Related
- instead, for rights: `change-roles-of-one-employee.md`
- usually before: `assign-person-to-position.md` - the level is first chosen there
