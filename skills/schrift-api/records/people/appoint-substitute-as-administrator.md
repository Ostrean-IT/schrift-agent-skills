# Appoint a substitute for someone else's position (administrator)

**Asks like:** співробітник захворів і нікого не призначив, назначить ВРИО за другого, керівник недоступний хто підпише, поставити виконуючого обов'язки, призначити референта директору
**In short:** An administrator puts a second person on the position as acting or referent; the staff holder stays. The costly mistake is ending the staff assignment of the absent person first: it is not needed, and it can take the company away from them.
**Not this:** a new permanent holder -> `assign-person-to-position.md`; the holder does it alone -> `substitute-during-absence.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> tab "Призначення" -> button "Призначення". The employee's card has the same: tab "Призначення" -> "Створити призначення".
API: `CreateAssignment` with the assignment type acting (2) or referent (3). Bulk: import of the company structure with the type of assignment 2 or 3.

## Who can
The right "Організаційна структура та Співробітники" with change level; an administrator of a department - only for positions of their departments. For a position with the role "Власник" - only a staff owner, or others with this right when all owners have not entered for 7 days; for one with "Адміністратор" - an owner or an administrator. An API key "for AI" is refused until the company allows it irreversible actions.

## Before you start
The position and the employee are active; there is no other acting person in an overlapping period: "На посаду … призначений виконуючий обов'язки …". Unlike delegation, the substitute need not hold a position already.

## Already filled in
All roles of the position are ticked, signing included. In the window opened from a position that already has a holder the type is preset to "Реферування", so for an acting person it has to be changed. The access level preset and the other fields of this window -> `assign-person-to-position.md`.

## Steps
1. Open the position -> "Призначення" -> button "Призначення".
2. Type "Виконання обов'язків" (acting) or "Реферування" (referent). These are the same types that the holder's own window calls "Виконує обов'язки" and "Референт".
3. Choose the employee, the period, the level and the roles; save.

## What it does not do
Does not end or limit the staff assignment. A referent does not fill the position: with only a referent it stays "Посада вакантна" - see `work-as-substitute.md`.

## What happens by itself and to others
- **Opens access:** the new person gets the documents and chats of the position, personal ones too, within the level of the assignment.
- **Sends a message:** the new person gets a letter about a minute later; the working holder of the position gets a letter about the new acting person or referent too.
- Automation rules with "Нове штатне призначення на посаду" do not start.

## Limits
Same as in `substitute-during-absence.md`: one acting person, any number of referents. The end date may be empty - then access and signing stay with the substitute until somebody ends the assignment by hand. When the return day is not known, set an approximate end and prolong it.

## Undo
By an administrator in the same tab -> `end-assignment.md`; by the staff holder -> `change-or-end-substitution.md`, unless the administrator gave a level more secret than the holder's own.

## Related
- needs first: `create-employee.md`, `invite-employee.md` - when the substitute is not in the company yet
- usually next: `work-as-substitute.md` - what the person sees
- instead, when the position gets a new permanent holder: `assign-person-to-position.md`
