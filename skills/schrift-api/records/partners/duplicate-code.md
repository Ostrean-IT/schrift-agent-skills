# Duplicate counterparties and codes

**Asks like:** два однакових контрагенти, не дає зберегти код ЄДРПОУ, как объединить дубли, один контакт записаний двічі, не можу активувати контрагента з архіву, "вже є серед активних"
**In short:** Schrift refuses a second active record with the same code in the same country. Merging two cards deletes one of them for ever and cannot be taken apart.
**Not this:** remove a card that is just not needed -> `archive-or-delete-counterparty.md`.

## Where
- "Контрагенти" -> open the card that must disappear -> menu "…" -> "Об'єднати з дублікатом".
- Two contact persons of one card: its tab "Контакти" -> the icon "Об'єднати з дублікатом" in the row -> choose the second contact, "Поміняти місцями" if needed, confirm; the removed one cannot be restored.
- API: `MergeAgent` (cards), `MergePerson` (contact persons). Where the removed record may not be merged (employee, own organization, Schrift partner) the call answers success and changes nothing. A key "for AI" needs irreversible actions allowed.

## Who can
Right "Контрагенти" with change level. A missing "Об'єднати з дублікатом" is about the card, not about rights: see the cards that cannot be removed below.

## Before you start
- Decide which card stays. Check both codes and contacts: afterwards the documents of the two cannot be told apart.
- A counterparty from Schrift Intercompany, an employee or your own organization cannot be the card that is removed.

## Already filled in
The window starts with the open card on the "Буде видалено" side. "Поміняти місцями" swaps the sides. Only active counterparties are offered.

## Steps
1. Choose the second card.
2. Check which one is under "Залишиться".
3. Confirm.

## What it does not do
- The uniqueness check compares active counterparties and your own organizations. It does not compare names, cards without a code, archived cards, employees or the cards of partners from Schrift Intercompany (so a hand-made double of a partner is saved without a refusal). A record without a country counts as any country.
- An archived double does not stop you creating a new card, but it blocks entering that code in an existing card and pressing "Активувати" on the old one.

## What happens by itself and to others
**Cannot be undone:** documents, tasks, events, files, their accesses, routes, templates and send groups move to the remaining card, contacts and contact persons too, and the other card is deleted with its own name, code, comment and extra field values: copy what you need first.
- The code in a signing row fills the empty code of the company counterparty that signs the row (itself or through its contact) and never replaces a stored one. Incoming exchange looks a sender up by code, so a card still without a code is not found and a second card can appear.

## Limits
A card used in company settings cannot be merged away: "Запис не можна видалити або замінити: він використовується в налаштуваннях - …". Remove it there first.

## Undo
none

## Related
- see `add-counterparty.md`
- `counterparty-contacts.md`
