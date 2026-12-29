# Superadmin mode: look into the company's documents and tasks

**Asks like:** як адміну побачити всі документи, режим суперадміна, чому в режимі суперадміна порожні вхідні, як перевірити, хто що зробив, нет галочки суперадмина
**In short:** A switch that shows the company's objects instead of your own. It is not a normal working mode: you have no personal feed in it, and it is available only to a role that somebody gave on purpose.
**Not this:** getting the right to use the mode -> `create-role.md`; the owner left and nobody can manage the company -> `owner-role.md`; giving one colleague access to one document - open access on the document instead.

## Where
- Click your position name at the top -> checkbox "Режим суперадміна".

## Who can
The checkbox is shown only to a person whose role has the right "Super Admin", set as reading only or with change. No standard role has it: it is added to a role made by the company, and only an owner on a staff assignment does that and switches such a role on for a person (others with the right "Ролі" or "Організаційна структура та Співробітники" at change level - only when all owners have been away for 7 days). "Адміністратор" cannot.

**Opens access:** a later assignment to the position, a substitute too, is offered the role ticked.

## Before you start
Save unsaved changes: switching reloads all open tabs. If there are unsaved changes, the window "Незбережені зміни у відкритих вкладках" asks before switching.

## Already filled in
The mode is off after a new sign-in: you switch it on yourself.

## Steps
1. Click the position name at the top.
2. Tick "Режим суперадміна". It applies at once.
3. Find the document or task in "Документи" or "Задачі".
4. To leave, open the same menu and untick it.

## What it does not do
- **Opens access:** it is not limited by participants or access level: secret documents are shown too.
- Has no personal feed: "У режимі суперадміна особистої стрічки немає", "Події компанії видно в документах, задачах і файлах"; personal filters are empty.
- Does not open every registration journal: in the registration window only the journals of the position that registers are offered.
- Does not remove content protections: for example a block of editing tied to an automation rule cannot be lifted, and deleting a registered document can stay forbidden.
- A private object that is closed to new participants cannot be opened to new people, not even by an administrator; a new position can only take the place of one that left.

## What happens by itself and to others
An action on a document or task is done on behalf of the position that the document or task itself gives. When you create a document in the web app you can choose as its author any active occupied position of the company.

## Limits
- The event looks as sent by the position, but its details name the employee who really acted, and the change history keeps them too.
- In the public API the key right "Super Admin API" is a different thing from this mode.

## Undo
Untick "Режим суперадміна". Changes made while the mode was on stay.

## Related
- needed first: `create-role.md` and `give-role-to-position.md` - to get the right
- instead, when the owner is gone: `owner-role.md`
