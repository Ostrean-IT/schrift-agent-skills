# Send an invitation again or cancel it

**Asks like:** надіслати запрошення повторно, запрошення закінчилося, отозвать приглашение, скасувати запрошення, запросили не ту людину, змінили пошту а листа немає
**In short:** Sending again to the same address extends the same link for another 7 days; changing the address kills the old link and sends nothing by itself. An expired invitation has no cancel button.
**Not this:** the person already works and must lose access -> `block-employee.md` or `end-assignment.md`; the letter does not come at all, or a wrong person has already accepted -> `invited-person-cannot-get-in.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Співробітники" -> the person -> "Відомості" -> block "Запрошення" -> "Надіслати повторно" or "Скасувати запрошення".
- API: `SendEmployeeInvitation` (again), `RevokeEmployeeInvitation` (cancel), one person per call. No bulk way in the web app.

## Who can
Right "Запрошення співробітника" with change level; without it neither button is shown. A department administrator - only for people whose current and future assignments are all in their departments.

## Before you start
- To send again the person must still have a current assignment to an active position.
- "Скасувати запрошення" is shown only until the invitation is accepted and only until it expires.

## Already filled in
The same address and language as last time.

## Steps
- **Sends a message:** again - press "Надіслати повторно"; the letter goes to the address in the card.
- Cancel: press "Скасувати запрошення".
- Wrong address: replace the e-mail in the card; the button is "Запросити" again - press it.

## What it does not do
- Cancelling does not end the assignment and does not delete the card: the person stays on the position.
- The other way round too: ending the assignment or archiving the card does not cancel a sent invitation - an invitation sent to the wrong person is cancelled here.
- **Another way:** in a company with single sign-on, the person can still join with the e-mail of the card, without the invitation: change the e-mail or end the assignment.
- Cancelling sends no letter to the person.
- Sending again to the same address does not disable the earlier letter: its link works too.
- Sending again does not repair a wrong or non-working address.

## What happens by itself and to others
- After cancelling: "Запрошення співробітнику скасовано"; the link from the letter opens an ordinary sign-in without any explanation.
- A person without an account and without a live invitation is no longer offered as a recipient.
- When the term ends the card shows "Дія запрошення закінчилася …"; nothing is sent again by itself.
- Both actions are written to the change history.

## Limits
7 days from the last sending. A limit on the number of repeated sendings: not verified.

## Undo
A cancelled invitation is not restored: send a new one, the link will be new. An expired one: "Надіслати повторно" makes the same link valid again. To cancel an expired one, use `RevokeEmployeeInvitation` or replace the e-mail.

## Related
- needs first: `invite-employee.md` - conditions for sending
- instead, when the person says there is no letter: `invited-person-cannot-get-in.md`
- instead, when the person has already accepted: `change-employee-email.md`
