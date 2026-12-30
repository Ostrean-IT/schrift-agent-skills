# Work on a position as a substitute or referent

**Asks like:** мене призначили заступником але нічого не бачу, де документи керівника, чи можу підписати за директора, що бачить референт, не вижу посади после назначения, чому не можу подзвонити
**In short:** The substitute works on the absent person's position beside their own. The usual failure: the position is not ticked in the positions menu, so its documents are not shown.
**Not this:** getting single documents without the position -> `open-position-objects-to-another-position.md`.

## Where
The positions button at the top ("Виберіть посаду") -> tick the position -> "Застосувати" (closing the list by a click outside applies the ticks too). At least one position stays ticked, and open tabs reload. The list shows the type and the period of each assignment.
API: a request works on behalf of the position of the key's assignment; `ListAssignments`, `GetCurrentAssignment` show them.

## Who can
Anyone whose acting or referent assignment has started. What they may do is set by the roles given in this assignment; the staff holder's own roles do not matter.

## Before you start
The start date has come. The employee has entered the company (invitation accepted).

## Already filled in
The menu keeps the earlier selection of the employee, so a newly added position is not ticked until the employee ticks it. At the very first entry, or when none of the earlier ticked positions is available any more, all current positions are ticked, acting and referent ones too.

## Steps
1. Open the positions menu and tick the position; several can be ticked together.
2. Work with its documents, tasks and chats. When several positions are ticked, check from which one the action goes.

## What it does not do
- **Opens access:** personal chats of the position are not hidden: the substitute sees all documents, tasks and chats of the position, personal ones too, with any role. Only objects with an access level higher than given in the assignment are hidden.
- **Does not work when:** a referent is alone on the position, without a staff holder or an acting person: it is "Посада вакантна", and the referent can only read, whatever roles are ticked.
- A referent only cannot call: "Ви призначені лише референтом, тому не маєте можливості здійснювати дзвінки".
- Does not allow delegating the position further.

## What happens by itself and to others
- While there is an acting person, the position is shown with them as its executor; otherwise with the staff holder. A referent is never the executor.
- The staff holder continues to see everything and to get notifications; what either does is done for the same position, both see it. Hiding or pinning a document acts for both.
- A mailbox connected to the position is available to its acting person and referents too.
- With a role that allows it, a referent signs on behalf of the position. The signature image belongs to the position's employee: a substitute cannot replace an existing one; if there is none, it is created with the employee's surname and name.
- Automation rules send to the position as usual. In a rule with "Виключати вакантні посади" a position with only a referent is skipped; one with an acting person is not.

## Limits
Access level of the assignment: "Базовий", "Конфіденційний" or "Секретний". The period ends by itself.

## Undo
Unticking the position in the menu only hides it. The assignment is ended by the holder or an administrator -> `change-or-end-substitution.md`.

## Related
- needs first: `substitute-during-absence.md` or `appoint-substitute-as-administrator.md`
- instead, when a permanent second job: `one-person-two-jobs.md`
