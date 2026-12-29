# Change, prolong or end a substitution

**Asks like:** повернувся з відпустки раніше, як прибрати заступника, продовжити делегування, забрати повноваження, снять ИО, у заступника зникли права, заступник досі бачить мої документи
**In short:** The staff holder edits, prolongs or stops an acting or referent assignment in the profile. The costliest surprise: saving or stopping keeps only the roles the holder has, even roles an administrator had given the substitute.
**Not this:** ending a staff assignment -> `end-assignment.md`.

## Where
Position name at the top -> "Профіль співробітника" -> "Мої посади" -> right side, "Виконуючий обов'язки" or "Референти" -> icons "Редагувати призначення", "Припинити призначення", "Видалити призначення". Past ones: "Історія призначень".
API (as administrator): `UpdateAssignment`, `DeleteAssignment`; in `UpdateAssignment` send the end date, or the assignment becomes open-ended. No bulk way in the profile.

## Who can
The staff holder of the position with it ticked in the positions menu and with the right to change "Об'єкти - Дії". The substitute cannot stop the assignment in the profile. Others need the right "Організаційна структура та Співробітники" with change level and do it in the position's or employee's card.
**Does not work when:** the substitute's access level is more secret than the holder's: the icons are replaced by "Недостатньо прав для зміни цього призначення": only an administrator can change it.

## Before you start
- "Припинити призначення" exists only for an assignment that has already started and has not ended. One with a future start is deleted or edited; it cannot be moved to start now (the past start is silently not applied) - delete it and create a new one.
- "Видалити призначення" is offered only while the assignment was never used; after that it can only be stopped. A refusal reads "Призначення використовується в системі і не може бути видалене. Спробуйте припинити його."
- For a position with the role "Власник" or "Адміністратор" the controls are hidden, without explanation, if the holder has no right to manage it; deleting such an assignment needs that role even when the owners are away.

## Already filled in
The edit window "Змінити призначення" shows the current values. It lists only roles the holder has; a role given by an administrator that the holder lacks is not shown.

## Steps
1. End now: "Припинити призначення" -> confirm "Припинити призначення?".
2. Prolong or shorten: "Редагувати призначення" -> "Кінцева дата" -> "Зберегти".
3. Reduce rights: same window -> roles or "Рівень доступу". A lower level warns "Буде втрачено доступ до об'єктів" with the number.

## What it does not do
- Prolonging in the profile does not move the end of the substitute's API keys at once: the system catches it up within about 6 hours, and a key whose old end comes earlier is refused until then. Prolonging by an administrator moves the keys at once.
- Stopping does not cancel what the substitute signed, sent or decided.
- **Another way:** what was opened to the substitute's own position meanwhile, and files they downloaded, stay with them.
- The start date of an assignment already in use cannot be changed.

## What happens by itself and to others
- Saving or stopping removes from the assignment the roles that the holder does not have.
- **Sends a message:** when it ends, the person gets a notice; the substitute loses the position at once and the API keys of this assignment stop working. If it was their only current assignment, they lose the company as well.
- On the end date the same happens without anybody's action.

## Limits
The new period is checked for overlap like a new one; prolonging into another acting person's period is refused.

## Undo
A stopped assignment is not resumed by a button; a new substitution is created. Revoked API keys do not come back.

## Related
- instead, when a new one is needed: `substitute-during-absence.md`
- instead, by an administrator: `end-assignment.md`
