# Archive or delete a counterparty

**Asks like:** прибрати контрагента зі списку, архівувати клієнта, как удалить контрагента, чому "Видалити" неактивна, що буде з документами, контрагента деактивовано
**In short:** "Архівувати" keeps the card and its documents but closes the guest access given to the counterparty and its contacts. "Активувати" returns the card, not the closed links. "Видалити" is for ever and works only for an unused card.
**Not this:** stop writing but choose how -> `stop-contact.md`; two cards of one company -> `duplicate-code.md`.

## Where
- "Контрагенти" -> the card -> "Архівувати" / "Активувати"; on a narrow screen they are in the menu "…", where "Видалити" always is.
- API: `UpdateAgent` (active or not), `DeleteAgent`. Archiving that would close guest links is refused to a key "for AI" until irreversible actions are allowed to it.

## Who can
Right "Контрагенти" with change level. While the counterparty or a contact has an open guest link to a document, archiving also needs the role "Зовнішні комунікації", even for an administrator; without it nothing is archived.

## Before you start
- List what is open to them: after archiving they lose it.
- A public link "for everyone" is not theirs and stays open: close it in the document.

## Already filled in
The confirmation "Архівувати контрагента?" can be told not to ask again; then later clicks archive at once.

## Steps
1. "Архівувати" and confirm.
2. To delete: "Видалити", then "Видалити контрагента?".

## What it does not do
- Archiving does not remove documents, parties or history.
- Signatures already given stay; what was downloaded stays with them.
- Archiving does not stop what they send: their next document by Вчасно, ПТАХ or СЕВ ОВВ still arrives and creates a new active card with the same code, and then the old one cannot be activated (`duplicate-code.md`).

## What happens by itself and to others
- Colleagues can no longer choose an archived counterparty, and its contacts cannot be activated or deactivated: "Контрагента … деактивовано". First "Активувати" the counterparty, then the contact, or choose an active one.
- A partner from Schrift Intercompany is also blocked for your whole company, so nobody can write or send to it; "Активувати" lifts the block. Documents already shared keep updating in their copy until you close the access in each: `../documents/close-access.md`.
- **Cannot be undone:** deleting removes the card with its contacts, extra field values and facsimile files. A counterparty entered by hand in "Сторони" of a document or template does not protect the card: it disappears from there with it.

## Limits
"Видалити" is greyed while something else refers to the card, for example access, a route row, a template or a mailing; then archive. A card named in company settings is refused with "Запис не можна видалити або замінити: він використовується в налаштуваннях - …".

## Undo
"Активувати" returns an archived card; it is refused if another active record took its code. "Активувати" opens no closed link by itself, but after it a new event addressed to a contact (a message, a signing request) turns that contact's old link on again and sends the letter; close their access in the document to prevent it (`../documents/close-access.md`). A deleted card cannot be returned.

## Related
- `stop-contact.md`
- `../documents/fill-parties.md`
