# Company owner: give, pass on or take away the role "Власник"

**Asks like:** змінити власника компанії, передати права власника, забрати роль власника у колишнього директора, власник звільнився, не можу забрати роль Власник, сменить владельца аккаунта
**In short:** Only an owner makes another owner. Nobody else, another owner included, can at once take the role from an owner who has an account and a current staff assignment, or end that assignment: 14 days must pass after a new assignment to their position (no account yet - at once). Before the old owner leaves, the new one must already have the role.
**Not this:** an administrator is enough -> `give-role-to-position.md`; the director leaves -> `employee-leaves.md`.

## Where
On the position: "Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> tab "Ролі" -> "Редагувати" -> "Власник". On a person: "Співробітники" -> the employee -> tab "Ролі".
API: `UpdatePosition`, `UpdateAssignment`; a key issued for an AI is refused here unless the company allowed irreversible actions.

## Who can
Only an employee with a staff assignment with the role "Власник": "Цю дію може виконати тільки співробітник, який має штатне призначення з роллю Власник". An owner acting as a substitute cannot. "Адміністратор" cannot give this role to anybody or take it off a position, but can switch it off for a person under the conditions in Limits.
If all owners have not entered the system for 7 days or more, others with the right "Організаційна структура та Співробітники" (change) may switch the role on for people of a position that already has it, or put a person on such a position. This does not let them add the role to another position or skip the 14 days in Limits.

## Before you start
- The new owner has a staff assignment, and the role is on their position.
- A position with "Власник" is filled and changed only by an owner on a staff assignment (others only after all owners have been away for 7 days), so the leaving owner does it before the last day.
- "Власник" stays on the position and a later assignment to it has all roles ticked beforehand: if a deputy got the role for a time, take it off that position afterwards, or the next person becomes an owner too.
- The new owner does not already own 5 other free companies: "Перевищено ліміт володіння безкоштовними компаніями (5)".

- The new owner already signs in: the system also counts an owner who has never been invited, so the old one can step down and leave nobody to manage the company.

## Already filled in
In the window after saving, everyone on the position is ticked: untick those who must not become owners.

## Steps
Pass on:
1. The current owner adds "Власник" to the new position -> "Зберегти" (and confirms "Зберегти зміни?" if asked).
2. In the window leaves ticked the new owner -> "Готово".
3. The old owner switches the role off for themselves in their card, tab "Ролі", or it is taken off their position.

Successor of the old owner on the **same** position (one "Директор"): a position has one staff person, and the last current owner cannot end or give an end date to that assignment. First give the successor a staff assignment on another position (a temporary one will do) with "Власник"; a future assignment and an acting one do not count. Then the old owner ends their own assignment, and the successor is assigned to the position from a later time.

The old owner has already left, and you are the other staff owner:
1. At once: "Заблокувати" in their card, from your staff position. Access closes, the 14 days keep running, and the block lifts by itself when their last current assignment ends -> `block-employee.md`. If a non-owner did it first, blocking again changes nothing (Limits).
2. At once: make an assignment on their position (acting, or referent if the acting place is taken). The 14 days run from the first assignment made there after their last use of Schrift, one already made counts; with none, waiting changes nothing.
**Opens access:** that person reads the position's documents and personal chats and gets every role left ticked, "Власник" too: choose yourself or somebody trusted, level "Базовий", untick the roles not needed (one stays), set a near end date - the count goes on after it.
3. When the 14 days are over: end their assignment -> `end-assignment.md`.

## What it does not do
- **Another way:** it does not by itself give access to all documents of the company, but an owner can put themselves on any position, or open its objects to their own one (`open-position-objects-to-another-position.md`), and then see its documents.
- Does not take the role from the previous owner.

## What happens by itself and to others
**Opens access:** the new owner can change the owner list too, and others cannot simply take the role back: see Limits.

## Limits
- The role of an owner blocked by somebody who is not an owner is protected: others cannot take over, the block does not count as absence. If all owners are blocked this way and cannot be reached, unblocking starts the count of 7 and 14 days from zero; while they stay blocked, only support can restore the role. So a non-owner should not block a vanished owner first.
- One owner always remains: "У компанії має бути завжди хоча б одне штатне призначення активного співробітника з роллю Власник".
- An owner who keeps signing in is not deprived of the role by others at all, however long you wait.
- Another person's role on a staff assignment is switched off by others ("Власник" or "Адміністратор" on a staff assignment, another owner too) only when 14 days have passed since a new assignment was made on that position after the owner's last use of Schrift, and another owner remains; ending the assignment waits the same. An owner with no account yet (invitation never accepted) can lose it at once. The owner can switch off their own role at any time if another owner on a staff assignment remains.
- Taking the role off a position switches it off for its people, so the same 14 days protect another owner working there: "Дію з відключення для посади ролі Власник може виконати тільки співробітник зі штатним призначенням на цій посаді".

## Undo
Another owner gives the role again. A mistakenly made owner who has an account is not removed at once: see Limits.

## Related
- needs first: `assign-person-to-position.md` - the new owner needs a staff assignment
- instead, when the owner leaves the company: `employee-leaves.md`
