# Situation: a position is abolished or two positions are merged

**Asks like:** скорочення посади, ліквідація відділу, об'єднати дві посади, сокращение штата, не можна архівувати посаду, задачі залишились на старій посаді
**In short:** Hand over first, end assignments second, archive last. Archiving does not warn about open tasks: they stay on the archived position, and the handover button disappears with it. There is no "merge" action: merging is a handover to the position that remains.
**Not this:** only the person changes -> `employee-leaves.md`.

## Where
Records in order:
1. `hand-over-position-work.md` - to the remaining position.
2. `close-position-access.md` - only for what nobody takes.
3. `assign-person-to-position.md` - the person's new place, if they stay.
4. `end-assignment.md` - everyone on the position, substitutes too.
5. `delete-position.md` - archive.

## Who can
Handing over and closing access - the right "Управління доступом до об'єктів" (by default "Власник" and "Адміністратор", not a department administrator); assignments, positions and the archive - the right "Організаційна структура та Співробітники", both with change level. A position with the role "Власник" is handed over only by a staff owner.

## Before you start
Valuables are passed separately in "Цінності", on behalf of the position, while someone is still on it.

Merging does not fit two people who both keep working: a position has one staff person, the second could only be acting or referent.

## Already filled in
Each window has its own defaults: see the records of the steps.

## Steps
1. Pass the valuables.
2. Hand over all objects; read the list of skipped ones and repeat for them.
3. Replace the position by hand in templates, routes and automation rules that name it.
4. Assign the person elsewhere, then end all assignments here.
5. Archive the position.

## What it does not do
- The remaining position does not get the roles, journal rights, communication rules and administration of departments of the abolished one: they are given separately.
- **Does not work when:** there is a current assignment, there are valuables, or the position heads a department: archiving is refused, not postponed.

## What happens by itself and to others
- New work keeps coming to the position through templates and rules until they are changed, also after the handover; a second handover collects it while the position is active.
- Requests the position had sent for signature are withdrawn by the handover: the new holder of the work sends them again.

## Limits
Two positions merged into one are handed over one after the other: one process per company at a time.

## Undo
An archived position can be made active again if its department is active, but handed-over objects do not return to it. If it was archived too early: activate it and hand over, or use the API, which works for an archived position too.
**Cannot be undone:** there is no way back for a handover; a reverse one also takes the other position's own objects unless you pick them one by one.

## Related
- needs first: `create-position.md` - if the merged position is new
