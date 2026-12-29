# Archive, restore or delete an employee's card

**Asks like:** видалити співробітника, архівувати працівника, кнопка «Архівувати» неактивна, не можу видалити співробітника, восстановить сотрудника из архива, прибрати звільненого зі списку
**In short:** A person who has worked is archived; deletion is only for a card that was never used. Archiving needs no **current** assignment; deleting needs no assignments **at all**, so an ended one also keeps "Видалити" inactive.
**Not this:** close the access now -> `block-employee.md`; take the person off the position -> `end-assignment.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> "Архівувати", "Активувати" or "Видалити"; archived people are under the filter "Архів".
- API: `UpdateEmployee` (archive and restore), `DeleteEmployee`. No bulk way in the web app; `ImportDictionaries` takes many employees in one request.

## Who can
- Right "Організаційна структура та Співробітники" with change level.
- A department administrator: only a person whose current and future assignments are all in their departments, or a person without any.

## Before you start
- **Archive:** no current assignment of any type - staff, acting or referent (already started and not ended); an assignment that starts later does not prevent it, is not cancelled by archiving, so delete it first. Otherwise the button is inactive: "Щоб деактивувати співробітника, у нього не повинно бути активних призначень"; by API "Активні призначення вже існують".
- **Delete:** no assignments at all, ended ones included ("Щоб видалити співробітника, у нього не повинно бути призначень (активних та неактивних)"), no participation in documents and no mention in settings.
- **Restore:** the identification code is not used by an active employee, otherwise "Активувати" is unavailable.

## Already filled in
none

## Steps
- Archive: "Архівувати" -> confirm "Архівувати співробітника?".
- Restore: filter "Архів" -> the card -> "Активувати".
- **Cannot be undone:** delete - "Видалити" -> confirm "Видалити співробітника?" -> "Співробітник видалений".

## What it does not do
- Restoring does not return ended assignments: assign the person again.
- **Opens access:** an assignment that was planned before archiving and not deleted acts again after restoring, if its date has come: look at the tab "Призначення" first.
- **Opens access:** if they had accepted an invitation, the card keeps their account, so a new assignment lets them in at once, without a new invitation.
- Archiving does not touch the position and its documents.
- Archiving does not close the person's Schrift account or their other companies.

## What happens by itself and to others
- An archived person is not offered for assignments.
- If the archived person has an account or a live invitation, their e-mail stays taken for another card.
- "Видалити" may look available and still be refused when settings name the card: "Запис не можна видалити або замінити: він використовується в налаштуваннях - …. Спочатку приберіть його звідти."
- A record of a deletion stays in the change history.

## Limits
none

## Undo
Archiving - "Активувати". Deletion cannot be undone: "Дію не можна скасувати."

## Related
- needs first: `end-assignment.md` - for every current assignment
- usually next: `assign-person-to-position.md` - after restoring
- whole dismissal: `employee-leaves.md`
