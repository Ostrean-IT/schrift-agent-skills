# Who may deal with outside parties

**Asks like:** хто у нас може писати контрагентам, чому не можу відправити клієнту, "Зверніться до адміністратора, щоб додати роль зовнішніх комунікацій", как запретить сотрудникам писать наружу, нові посади отримують доступ назовні, "Контак не має дозволу на комунікацію"
**In short:** A position deals outside only when both its organization is switched on for it and it has the role "Зовнішні комунікації". Owner and administrator roles alone do not give it.
**Not this:** colleagues writing to each other -> `../people/who-may-write-and-assign-tasks.md`; cut one partner off -> `stop-contact.md`.

## Where
- Organization: "Адміністрування" -> "Довідники" -> "Організаційна структура" -> organization -> tab "Зовнішні комунікації" -> "Організація може взаємодіяти із зовнішніми контрагентами".
- Role: `../people/give-role-to-position.md`.
- New positions: company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам".
- API: `UpdateOrganizationAllowInterCompanyCommunications`; roles with the structure operations.

## Who can
The organization switch: your own position needs the role "Зовнішні комунікації" and the right "Організаційна структура та Співробітники" with change level; a department administrator is refused. A company's own role may carry the same rights. The setting for new positions: by default only the owner.

## Before you start
The message "Зверніться до адміністратора, щоб додати роль зовнішніх комунікацій" names only the role: check the organization switch too. "Ця посада не може вести зовнішні комунікації…" names both.

## Already filled in
While the setting for new positions is on (it is on unless someone turned it off), every new position gets the role.

## Steps
1. Switch the organization on.
2. Give the role to the chosen positions, remove it from the others.
3. Decide about the setting for new positions.

## What it does not do
- Turning the setting off takes the role from nobody.
- Neither taking the role away nor switching the organization off closes guest links already given: deactivate them and close the access in the documents (`stop-contact.md`), or deactivate the contacts.

## What happens by itself and to others
- Partners in Schrift are told who became available or unavailable.
- Switching an organization off deletes in partner companies those contacts of your employees that nobody used there.
- **Cannot be undone:** switching on sends them again as new contacts and merges earlier ones of the same position into them.
- The role also allows sending to Вчасно and ПТАХ.

## Limits
"Контак не має дозволу на комунікацію" (spelled so) comes to a guest who writes to a contact without an e-mail. There is no such permission to look for: the company that owns the document adds an e-mail to that contact (`counterparty-contacts.md`), or the guest removes this recipient.

## Undo
Switch back; a merge made in partner companies is not undone.

## Related
- `what-partner-sees.md`
- `stop-contact.md`
