# Add a counterparty

**Asks like:** як додати контрагента, завести нового клієнта, как добавить поставщика без ручного заполнения, заповнити картку за кодом ЄДРПОУ, договір зі своїм співробітником як фізособою
**In short:** One card per company or person in "Контрагенти". The costly mistake is a second card for the same code: check first, a repeated name does not stop saving.
**Not this:** your own legal entity -> `../people/add-organization.md`; many at once -> `import-counterparties.md`; another contact of an existing one -> `counterparty-contacts.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Контрагенти" -> button "Контрагент".
- **Another way:** without opening the directory, the window where recipients are chosen can create a counterparty or add a contact to an existing one.
- API: `CreateAgent` (an external key of your own is required).

## Who can
Right "Контрагенти" with change level; by default the owner, administrators and the roles "Управління довідниками" and "Зовнішні комунікації" have it.

## Before you start
Search the list, the archive too.

## Already filled in
- An empty country means the country of your company.
- For Ukraine, typing a code of 8 or 10 digits in the create window loads the data from the state registry by itself; if the registry returns nothing, the fields stay empty, and "Реєстр недоступний, спробуйте пізніше" means try later. Of individuals the registry knows only entrepreneurs.
- For an individual who is your employee the button "Заповнити даними співробітника" copies the employee's data.

## Steps
1. Choose organization or individual.
2. Enter the country and the code, then the name.
3. Fill the required extra fields and add at least one contact with an e-mail if you will write or send to sign.
4. Save.

## What it does not do
- It does not invite anyone and gives them no access.
- An employee is not a counterparty: for a contract with your own person as an individual make a separate counterparty card of the individual type.

## What happens by itself and to others
- Colleagues with the right can choose it at once.
- Writing to an unknown e-mail address creates a counterparty of the individual type with that contact by itself.
- Exchange services look for an active counterparty by country and code and create one if they find none.

## Limits
- "Контрагент або організація з таким ідентифікаційним кодом у цій країні вже є серед активних, тому зберегти неможливо": use the existing card, see `duplicate-code.md`.
- The comment is up to 100 characters (50 in the window inside document creation).

## Undo
Delete the card while nothing refers to it, otherwise archive it: `archive-or-delete-counterparty.md`.

## Related
- usually next: `counterparty-contacts.md`
- see `check-counterparty.md`
