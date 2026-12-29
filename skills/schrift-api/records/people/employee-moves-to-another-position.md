# An employee moves to another position

**Asks like:** переведення на іншу посаду, підвищили співробітника, перевод в другой отдел, після переведення не бачить старих документів, документи залишились на старій посаді
**In short:** Documents stay with the old position; the new one gets none by itself. Add the new assignment before ending the old one, otherwise the person can lose the company in between.
**Not this:** the position moves to another department with its person -> `rename-or-move-position.md`.

## Where
Records in order:
1. `create-position.md` - if there is no position yet.
2. `assign-person-to-position.md` - the new staff assignment.
3. `hand-over-position-work.md` (the work goes with the person), `open-position-objects-to-another-position.md` (only to look), or nothing (the work stays for the successor).
4. `end-assignment.md` - the old position.
5. `assign-person-to-position.md` - the successor.

## Who can
Handing over and closing access - the right "Управління доступом до об'єктів" (by default "Власник" and "Адміністратор", not a department administrator); assignments, positions and the archive - the right "Організаційна структура та Співробітники", both with change level.

## Before you start
Decide whom the current work follows: the person or the old position.

## Already filled in
Each window has its own defaults: see the records of the steps.

## Steps
1. Assign the new position.
2. During a transition keep the old staff assignment for a while, or end it and make the person acting or referent there.
3. Hand over or open the objects if needed.
4. End the old assignment, then assign the successor, starting later than that end.

## What it does not do
Rights do not follow the person: roles, journals and communication rules are those of the new position.

## What happens by itself and to others
- Colleagues writing to the old position reach its new holder, not the moved person.
- **Cannot be undone:** a handover or a closing withdraws signing and approval requests the old position sent, and closing without a recipient also refuses those it owes: finish them first.
- "Включно з особистими чатами" ticks itself after the receiver is chosen while the chat protection of the company is off, and also when the same person holds both positions, as during a move: untick it if the chats must stay with the old position.
- "Відкриття доступу" by default opens only events available to the whole working group and no child tasks.
- API keys of the old assignment stop with it.

## Limits
Those of each step, in its record.

## Undo
Assignments can be made again. A handover is not returned; opening access is the reversible choice of the two only by closing it by hand.

## Related
- when both jobs stay: `one-person-two-jobs.md`
- closing chats from the successor: `personal-chats-on-staff-change.md`
