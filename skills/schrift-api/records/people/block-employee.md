# Block an employee's access and unblock it

**Asks like:** заблокувати співробітника, терміново закрити доступ, заблокировать доступ сотруднику, немає кнопки «Заблокувати», розблокувати людину, загубив телефон
**In short:** Closes this company for the person at once and is lifted in one click. It does not free the position: documents and tasks keep coming to it, and the block disappears when the person's last current assignment ends.
**Not this:** the person leaves for good -> `end-assignment.md`; the card goes to the archive -> `delete-employee.md`; the invitation is not accepted yet -> `resend-or-cancel-invitation.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the card -> "Заблокувати" / "Розблокувати"; the list has the filter "Заблоковані".
- API: `UpdateEmployeeLock`; a call without the lock value **unblocks**. No bulk way in the web app.

## Who can
- Right "Організаційна структура та Співробітники" with change level, not only owner or administrator.
- A department administrator: only if all current and future assignments of the person are in their departments.
- Nobody can block themselves.

## Before you start
**Does not work when:** the person has no account or no current assignment, or it is yourself: there is no button "Заблокувати" (an inactive one explains: "Заблокувати можна тільки співробітника, який має активні призначення і приступив до роботи (email підтверджений)"), and by API "Співробітник "…" не може бути заблокований".

An owner with a current staff assignment cannot be blocked within 60 minutes of the previous block or unblock; unblocking has no such wait.

In a company blocked for non-payment you can block, but not unblock: the button is grey, "Недоступно, доки послуги не оплачено" (`../company/renewal-and-debt.md`).
**Not on production yet:** this ban. Today unblocking works in such a company too.

Ask first which integrations use the person's API keys: they stop while the block lasts.

## Already filled in
none

## Steps
1. Open the card.
2. Press "Заблокувати": there is no confirmation window, it acts at once.
3. The card shows "Співробітник заблокований".

## What it does not do
- Does not end assignments; the position is not vacant and keeps its documents and tasks.
- Does not appoint anyone to do the work: `substitute-during-absence.md`.
- **Another way:** the person still has their other companies, files already downloaded, and documents opened to them by a public or guest link -> `../documents/public-access.md`, `../documents/guest-link.md`.
- Does not delete the person's API keys: they are refused while the block lasts and work again after it.
- Sends no letter to the person.
- **Sends a message:** does not stop messages the person scheduled for later: they still go out in their name -> `../communications/write-message.md`.

## What happens by itself and to others
- Access to this company closes immediately and the person's open sessions in it are ended.
- A blocked person is not offered for a new assignment.
- **Opens access:** when no current assignment remains, the block is removed by itself: a later assignment lets the person in without "Розблокувати".
- An owner blocked by a non-owner is not counted as absent, so others cannot take over the owner's position because of the block. A block set by an owner on a staff assignment does not have this effect: the 14 days of `owner-role.md` keep running.

## Limits
Unblocking is refused if the person's account is tied to another company.

## Undo
"Розблокувати" in the same card; the person returns to the same positions and rights.

## Related
- usually next: `end-assignment.md` - when the person will not return
- usually next: `substitute-during-absence.md` - so the work does not wait
- whole dismissal: `employee-leaves.md`
