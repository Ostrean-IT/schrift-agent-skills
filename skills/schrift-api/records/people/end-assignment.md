# End or delete an assignment

**Asks like:** зняти з посади, припинити призначення, звільнити посаду, снять сотрудника с должности, видалити призначення, немає кнопки припинити, "Ви не можете видалити дані з цього довідника"
**In short:** Ends the assignment now; documents and tasks stay with the position. With no other current assignment the person loses the company at once, and their API keys of this assignment are lost for good.
**Not this:** temporary closing of access -> `block-employee.md`; a planned last day -> `assignment-dates.md`; dismissal as a whole -> `employee-leaves.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> tab "Призначення"; or "Організаційна структура" -> the position -> tab "Призначення".
- While the assignment was never used in work, the icon is "Видалити призначення"; otherwise "Припинити призначення".
- API: `UpdateAssignment` with the end = now; `DeleteAssignment`. No bulk way in the web app.

## Who can
- Right "Організаційна структура та Співробітники" with change level.
- A department administrator: only in their departments.
- A position with the owner role - a staff owner; others with this right only when all owners have been away for 7 days, and then only to end, not to delete. A position with the administrator role - an owner or an administrator (to delete - on a staff assignment).
- The staff assignment of another owner who has an account can be ended by others only when 14 days have passed since a new assignment was made on that position after the owner last used the system (waiting alone is not enough -> `owner-role.md`), and never deleted by others. An assignment whose role carries a superadmin right or the change of "Загальні налаштування" is deleted only by a staff owner (when all owners have been away for 7 days - also by others with this right; on a position with "Власник" there is no such exception).

## Before you start
- One staff owner must remain: "У компанії має бути завжди хоча б одне штатне призначення активного співробітника з роллю Власник".
- A used assignment cannot be deleted: "Призначення використовується в системі і не може бути видалене. Спробуйте припинити його."
- Your own only current assignment cannot be deleted ("Ви не можете видалити дані з цього довідника"): a colleague with the right deletes it. It can be ended, with the warning "Якщо це єдине Ваше призначення в цій компанії, то доступ до компанії буде припинено".
- Ask which programs use the person's API keys.

## Already filled in
End = this moment.

## Steps
1. Open the tab "Призначення".
2. **Cannot be undone:** press "Припинити призначення" and confirm "Припинити призначення?".
3. Repeat for each position if the person leaves.

## What it does not do
- Does not pass documents and tasks to anyone: `hand-over-position-work.md`.
- **Another way:** the person still gets in through their other positions and substitutions, and by a public or guest link to a document: end or close each. Acting persons and referents of the position stay too.
- Does not archive the employee.

## What happens by itself and to others
- **Sends a message:** messages scheduled for later from the position still go out, also while it is vacant -> `../communications/write-message.md`.
- The person loses the documents and rights of this position only.
- With the company setting on, ending a staff assignment also closes the position's personal chats; a new assignment does not reopen them: `personal-chats-on-staff-change.md`.
- Without other current assignments the company closes for them, and a block is lifted by itself.
- API keys made in this assignment are deleted; integrations using them stop.
- With no staff and no acting holder the position is vacant: `vacant-position.md`.
- The person gets a letter if they have an account, also when a current assignment is deleted.
- Deleting leaves a trace too: the action stays in the change history. What the person has already read or downloaded is not taken back.
- If the person's account becomes tied to another company, their assignments here end by themselves.

## Limits
none

## Undo
- In the web app an ended assignment has no "undo" and cannot be edited: make a new one on the same position -> `assign-person-to-position.md`.
- **Opens access:** the new one starts with all roles of the position ticked and its own access level - set them as they were.
- Through the API `UpdateAssignment` without the end date reopens the same assignment with its former roles and level (give the end date again if there was one). If somebody else already took the position as staff, it is refused.
- Either way the documents of the position are back; deleted API keys are not.

## Related
- before, if another position continues the work: `hand-over-position-work.md`
- usually next: `assign-person-to-position.md` - the new holder, starting later than this end
- usually next: `delete-employee.md`
