# What an employee without an account can be used for

**Asks like:** співробітник без доступу, працівник без пошти, не могу выбрать сотрудника в задаче, чи можна не запрошувати, людина є в довіднику, але її немає серед отримувачів
**In short:** An employee who was never invited is a record: they can hold a position, but their position is not offered for documents and tasks. A sent invitation makes them selectable even before acceptance, until it expires.
**Not this:** a position with nobody on it -> `vacant-position.md`; a blocked person -> `block-employee.md`.

## Where
"Адміністрування" -> "Довідники" -> "Співробітники": the filter "Призначені, не працюють" shows people who have a position but do not work yet, "Без призначень" - people without a position. API: `ListEmployees` filters by id, external key and code; to get the same lists, compare the employees without `UserId` with `ListAssignments`.

## Who can
Seeing the directory needs the read right "Організаційна структура та Співробітники".

## Before you start
The card without an account shows the block "Запрошення", not "Авторизація".

## Already filled in
none

## Steps
1. Give the person a position: `assign-person-to-position.md`.
2. Send the invitation: `invite-employee.md`.

## What it does not do
Without an account and without a live invitation:
- the person's position is not offered as a recipient, executor or signer; the window for adding an employee says: "Співробітники без запрошення до компанії не можуть брати участь у комунікації, їм не можна поставити задачу чи надіслати документ";
- the person cannot sign in and gets no letters about assignments;
- the person cannot be blocked: there is no button, and a sent invitation does not add one until it is accepted.

## What happens by itself and to others
- The position is **not** vacant: the staff place is taken, and a second staff employee cannot be assigned for the same time.
- **Another way:** the position can have an acting employee with an account; then it works through them.
- When the invitation expires, the person stops being offered again.
- One shared account for several people is not a way out: everybody who knows the password sees all that the account sees, a dismissed person keeps the password, and the history does not show who did what. Each person needs their own e-mail.
- Such a person can still be chosen in a document card field of the type employee, also without a position; only blocked and archived people are not offered. Reports are built from what was done on positions (reading, signing, tasks), so a person who does not work in Schrift has nothing to show there.

## Limits
Free tariff: a person without an account and without a live invitation is not counted as a user.

## Undo
While the invitation is not accepted, cancelling it returns this state (`resend-or-cancel-invitation.md`); after acceptance it cannot be undone this way.

## Related
- usually next: `invite-employee.md`
- instead, when someone works for them: `substitute-during-absence.md`
- instead, when the position is empty: `vacant-position.md`
