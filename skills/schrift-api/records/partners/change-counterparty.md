# Change a counterparty's card

**Asks like:** виправити назву контрагента, змінився код ЄДРПОУ, поля не редагуються, как обновить данные из реестра, латинська назва для іноземних партнерів
**In short:** Fields are saved as soon as you leave them, there is no "Save" button. A card that mirrors a Schrift partner is mostly read-only.
**Not this:** contact persons -> `counterparty-contacts.md`; two cards of one company -> `duplicate-code.md`; remove -> `archive-or-delete-counterparty.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Контрагенти" -> open the row; the name is edited in the card heading.
- API: `UpdateAgent`.

## Who can
Right "Контрагенти" with change level.

## Before you start
- Check that the code you enter is not used by another active card.
- International names are what a partner in another country sees of your side; your own are set in the organization, position and employee cards, not here.

## Already filled in
The registry button in the card **overwrites** with registry data: for a Ukrainian organization the name, full name and comment, adding the address and the head of the company (as a contact person); for an entrepreneur the full name and comment, not the name.

## Steps
1. Open the card.
2. Change the field and leave it.
3. Check the value shown.

## What it does not do
- The name and code of a partner from Schrift Intercompany follow the partner's own card. While the partner gave no code, you may enter the code, country and type yourself.
- An existing duplicate elsewhere does not stop you editing other fields.

## What happens by itself and to others
- Changing one code to another also updates the signing rows that are not sent yet, for an organization only; for an individual, or when a code is entered for the first time or cleared, the rows stay as they were.
- A code of an unusual length only gives the warning to check it, and is saved.
- Sent documents and given signatures keep what was signed.

## Limits
Extra fields have their own rights and required values: `../directories/own-fields.md`.

## Undo
Type the old value back; what the registry button overwrote is not restored by a button, look in "Історія змін" (`counterparty-history.md`).

## Related
- `counterparty-history.md`
- `check-counterparty.md`
