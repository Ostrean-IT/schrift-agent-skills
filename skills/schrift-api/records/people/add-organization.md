# Add a second legal entity (ТОВ, ФОП) to the account

**Asks like:** як додати ще одне ТОВ, у нас ще є ФОП - заводити окрему компанію?, добавить второе юрлицо, кнопка "Організацію" сіра, як прибрати старе ТОВ
**In short:** One account can hold several own organizations, each with its own departments. The new organization comes empty: it has no departments, positions or journals, and nobody works in it until you create them.
**Not this:** a company of a partner or client is a counterparty, not an own organization; one person working in both legal entities -> `one-person-two-jobs.md`; a separate account with its own people and documents -> `set-up-new-company.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Організаційна структура" -> "Створити" -> "Організацію".
- API: `CreateOrganization`, `UpdateOrganization`, `DeleteOrganization`; `UpdateOrganizationAllowInterCompanyCommunications` switches the inter-company exchange of an own organization.

## Who can
- Right "Організаційна структура та Співробітники" with change level (by default the owner and the administrator).
- A department administrator does not get this button.
- Switching the inter-company exchange of an organization needs also the right "Зовнішні комунікації" with change level; "Власник" or "Адміністратор" alone does not give it.

## Before you start
- In the web app on the Free plan "Організацію" is inactive and marked "✨ Доступно у" "Pro".
- Leave "Юридична структура" empty when people will work in the new entity, even though it is a real registered company. The checkbox does not mean "this is a legal entity": it makes a list of official names only, which counterparties see instead of the working ones for linked positions.
- **Does not work when:** "Юридична структура" is ticked: positions there take no people, roles or journals, and cannot take part in routes, automation rules or tasks. Several ТОВ or ФОП that take part in approvals are created as ordinary organizations.

## Already filled in
The country is taken from the company. "Юридична структура" is empty.

## Steps
1. Press "Створити" -> "Організацію". The window "Створити нову організацію" opens.
2. Fill in "Назва" (required); if needed the code, "Повна назва" and "Коментар".
3. Leave "Юридична структура" empty (see "Before you start").
4. Press "Створити".
5. Then create departments in it (tick the journals box if it will register its own documents) and positions, and give the same people a second assignment there -> `one-person-two-jobs.md`. Their work in the first entity does not change.

## What it does not do
- Creates only the organization: no departments, journals, roles or assignments.
- Does not create a second account and does not move people or documents.

## What happens by itself and to others
- Official names work through a link: the card of a working position, tab "Відомості", "Пов'язана посада у юридичній структурі"; one legal position links to one working position. Outside parties then see the official names of the position and the organization.
- **Opens access:** an organization created with "Юридична структура" takes part in inter-company exchange at once and partner companies see it. An ordinary one does not: the exchange is switched on for it separately. For a linked position the switch of the official organization decides, not of the working one.

## Limits
The code must not repeat the code of another active organization or counterparty (company) of the same country, whether the organization is created by hand or loaded from a file: "Контрагент або організація з таким ідентифікаційним кодом у цій країні вже є серед активних, тому зберегти неможливо". A record without a country is compared with every country; archived records and private persons are not compared. The same check runs when the code or country is changed and when the organization is activated again.

## Undo
- The checkbox "Юридична структура" cannot be changed after creation. Ticked by mistake: create the organization again without it and archive the wrong one.
- "Архівувати" on the organization card. It is inactive while the organization has active departments ("Організацію … не можна деактивувати, поки в ній є активні підрозділи").
- Archiving an own organization that takes part in inter-company exchange switches that exchange off; activating it again does not switch it on.
- **Another way:** archiving does not close documents to contractors and other counterparties: their external access stays open and is closed separately in each document. Only guest links given to this organization itself or to its contact persons are closed, and they do not come back after activation.
- The documents of the archived organization stay.
- **Cannot be undone:** "Видалити" also erases its departments, positions and journals that nothing refers to; it is unavailable while something refers to the organization or to them (assignments, documents).
- The main organization of the account can be neither archived nor deleted.

## Related
- usually next: `create-department.md`
- usually next: `create-position.md` and `one-person-two-jobs.md` - the same people in the second entity
