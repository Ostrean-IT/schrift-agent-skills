# An employee leaves the company

**Asks like:** співробітник звільняється, що робити при звільненні, увольнение сотрудника порядок, закрити доступ звільненому, куди подінуться його документи, прийшла нова людина на його місце
**In short:** Decide first who continues the work: a new person on the same position needs no handover, another position does. Ending the assignment removes access; unfinished tasks wait on the position.
**Not this:** the job itself disappears -> `abolish-or-merge-positions.md`; temporary absence -> `employee-goes-on-vacation.md`.

## Where
Records in order:
1. `personal-chats-on-staff-change.md` - only if the successor must not read personal chats.
2. `hand-over-position-work.md` - only if another position takes the work.
3. `block-employee.md` - only if access must stop before the formalities.
4. `end-assignment.md` - every position of the person, acting and referent ones too.
5. `assign-person-to-position.md` - the new holder.
6. `delete-employee.md` - archive the card.

## Who can
Handing over and closing access - the right "Управління доступом до об'єктів" (by default "Власник" and "Адміністратор", not a department administrator); assignments, positions and the archive - the right "Організаційна структура та Співробітники", both with change level. An owner leaves differently: another staff owner must exist first, and only an owner on a staff assignment can make one - if there is no other owner, only the leaving one. Even that other owner cannot end the leaver's assignment or take the role at once: 14 days must pass after a new assignment to that position, so best the leaver does it before going -> `owner-role.md`.

## Before you start
- Know what the person holds: positions, substitutions on others' positions, substitutes they appointed.
- Valuables (a laptop, a car) are recorded on the position: a new person on it gets them. If they should go to another position, the leaver transfers them while still on theirs -> `../valuables/hand-over-or-write-off.md`.
- API keys made in the person's assignments may run the company's integrations.
- **Sends a message:** messages the person scheduled for later still go out in their name at their time. Ask them to send or delete them before leaving -> `../communications/write-message.md`.
- The person's own account is theirs to delete, not needed for leaving -> `../account/delete-own-account.md`.
- **Cannot be undone:** "Видалити акаунт" in "Акаунт компанії" is not about the person: pressed by an owner, it closes the whole company for everybody at once and deletes it for good after 14 days (until then an owner can restore it) -> `../company/close-or-restore-company.md`.

## Already filled in
Each window has its own defaults: see the records of the steps.

## Steps
1. Turn on the closing of personal chats if needed - best before ending the assignment; turned on after it, it still works until the successor's staff assignment starts. It is a company setting and stays on for later changes too. While it is off, a handover ticks "Включно з особистими чатами" by itself: untick it if the chats must not go to the other position.
2. Same position, new person: skip the handover; the new holder sees its documents within their access level. Another position: hand over while the old one is still active.
3. Move integrations to a new API key.
4. End all current assignments and delete those not yet started (archiving does not cancel them); the successor's staff assignment starts later than the old one ends. The last current owner on a staff assignment is refused here: the successor, even for the same position, first needs a staff assignment with "Власник" on another position, made by the leaving owner -> `owner-role.md`.
5. Archive the card: it is refused while any current assignment remains.

## What it does not do
- **Another way:** documents opened to the person by a public or guest link stay reachable until the link is closed -> `../documents/public-access.md`, `../documents/guest-link.md`. Files saved on their devices and meetings copied into their own Microsoft calendar stay with them.
- The mailboxes of the position stay connected and keep working -> `../mail/mailbox-of-leaver.md`.
- Blocking does not replace ending: tasks still come to the position, and the block lifts by itself when no current assignment remains.

## What happens by itself and to others
- Between the two staff assignments the position is vacant and tasks and signatures wait there; an acting person fills the gap -> `appoint-substitute-as-administrator.md`.
- A handover or a closing withdraws for good the signing and approval requests the position sent.
- Substitutes the person appointed keep the position until ended or expired.
- The person's API keys stop with the assignment.
- **Sends a message:** if the last day is set in advance, the person gets a letter with this date about a minute after saving -> `assignment-dates.md`. Tell them before it.

## Limits
Those of each step, in its record.

## Undo
A new assignment returns the position with its documents. The handover, closed personal chats and lost keys do not come back by it.

## Related
- when moved inside the company: `employee-moves-to-another-position.md`
