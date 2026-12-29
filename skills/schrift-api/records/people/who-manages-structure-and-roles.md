# Which roles exist and who may manage the structure and roles

**Asks like:** які є ролі, чим адміністратор відрізняється від власника, хто може міняти оргструктуру, хто може давати ролі, які права у ролі, что может администратор подразделения
**In short:** Rights come from roles, roles belong to a position and are switched on for each person working there. The most common mistake: the role is on the position but not switched on for the person.
**Not this:** giving a role -> `give-role-to-position.md`; somebody has no button -> `missing-section-or-button.md`; owner-only matters -> `owner-role.md`.

## Where
"Адміністрування" -> "Довідники" -> "Ролі" -> a role -> "Відомості" -> "Налаштування прав": per section "Читання" and "Зміна".
API: `ListRoles`, `GetRole`, `ListBaseRoles`, `ListRolePermissions`, `ListRolePositions`, `ListRoleEmployees`.

## Who can
To see the list of roles - the right "Ролі", "Читання": "Власник", "Адміністратор", "Адміністратор підрозділу".

What each action needs:

| Action | By default |
|---|---|
| Departments, positions, people | "Власник", "Адміністратор"; "Адміністратор підрозділу" - only in own departments |
| Create and set up roles | "Власник", "Адміністратор"; but "Super Admin", "Super Admin API", "API лише ActAs (читання очима посад)" and the change of "Загальні налаштування" are put into a role or taken out only by a staff owner (by others when all owners have been away for 7 days) |
| Give the roles "Власник", "Адміністратор" to a position or take them off it | only an employee with a staff assignment with the role "Власник" |
| Give other roles to a position | "Власник", "Адміністратор"; an administrator of a department - only "Зовнішні комунікації", while the company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам" is on (for one person he also switches the basic roles) |
| Appoint administrators of departments | "Власник", "Адміністратор" |
| Hand over documents of positions | "Власник", "Адміністратор" |
| Change "Загальні налаштування" | "Власник" |
| Tariff and payment | "Власник", "Адміністратор" |

## Before you start
none

## Already filled in
System roles every company has:
- "Власник" - full control of company settings; only this role has "Валідація контрагентів". "Адміністратор" - the same, except owner positions and "Загальні налаштування" (reading only).
- "Адміністратор підрозділу" - works only together with an entry on the tab "Адміністратори" of a department.
- "Управління довідниками" - templates, automation rules, attributes, counterparties, tags, journals, calendar settings; not the structure.
- "Зовнішні комунікації" - sending to counterparties, the tab "Зовнішні комунікації" of one's own profile, and also adding and changing counterparties. "Власник" or "Адміністратор" alone lets a person add and change counterparties, but not send to them -> `../partners/who-may-contact-outsiders.md`.
- Basic, on every position: "Користувач, усі права" (work and signing), "Користувач, усі права крім підпису", "Користувач, лише перегляд", "Користувач, Score".

## Steps
1. Open "Ролі" and the role.
2. "Відомості" - rights; "Посади" - who carries it; "Співробітники" - for whom it is switched on.

## What it does not do
- A right to a section shows only documents already open to the position; by default "Адміністратор" only reads "Загальні налаштування", "Власник" changes them.
- **Another way:** "Власник" and "Адміністратор" do not give access to other people's documents: access comes from taking part in a document or from a journal. But whoever has the right to change "Організаційна структура та Співробітники" can put themselves on another position and then see its documents (one with "Власник" is filled only by a staff owner, or by others when all owners have been away for 7 days; one with "Адміністратор" - by an owner or an administrator). And whoever has the right "Управління доступом до об'єктів" (both roles by default) can open the objects of any position of the company to their own, with no assignment; of one with "Власник" - only a staff owner. Say it whenever either right is given to somebody.
- "Власник" or "Адміністратор" without a basic role does not let the person work with documents or sign.
- Rights of system roles cannot be changed: there is no edit button, only the hint "Для системних ролей зміна налаштування не дозволена" -> `create-role.md`.

## What happens by itself and to others
Rights of several roles of one person add up; no role takes a right away. To take a right away, untick the wider role, for example "Користувач, усі права", and leave a narrower basic one. A basic role cannot be taken off a position, only off a person, and at least one basic role stays on an assignment.

## Limits
A role can be deleted only if no position ever had it -> `delete-role.md`. The names of system roles can be edited by the company, so on a particular company they may differ from the ones here.

## Undo
none

## Related
- usually next: `give-role-to-position.md`, `appoint-department-administrator.md`, `create-role.md`
