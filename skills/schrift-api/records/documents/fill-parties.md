# Fill in the parties of a document

**Asks like:** вказати сторони договору, сторони не заповнюються, нет поля "Сторони", прибрати контрагента з документа, чтобы стороны подставлялись сами
**In short:** "Сторони" are the counterparties and your own organisations the document is about. Adding a party does not send the document to anyone.
**Not this:** signers and recipients -> `../signing/send-for-signing.md`.

## Where
- The field "Сторони" on the card, tab "Деталі".
- API: `UpdateDocumentParties` sets the complete list (a party left out is removed); read it first with `ListDocumentParties`.

## Who can
Those who manage the document. Registration does not close the field.

## Before you start
The field appears only if the company setting for the "Сторони документа" function is on; it is off by default and is switched with the right "Загальні налаштування" (change; by default only the role "Власник"). A template can hide the field.

## Already filled in
Signers are added by themselves; a template can preset parties; documents from exchange services bring their parties.

## Steps
1. Add or remove a counterparty in "Сторони".
2. If the removed party has unsigned rows in the route, the card asks to confirm: yes deletes those rows too.

**Does not work when:** the party's row is already signed or approved, or the party comes with a partner company, an exchange service such as Вчасно, or a letter copy: it cannot be removed. If you refuse the confirmation, that party stays and your other changes are saved.

## What it does not do
By itself a party gives the counterparty no access and sends nothing; a rule that watches parties may add rows that do.

## What happens by itself and to others
- Rules that watch parties run, and lists, filters and reports use the parties.
- Fields that refer to a removed party are cleared.
- A rule can add the counterparty named in the subject (the option "Додавати контрагентів, названих у темі документа" of the change action): whole words, the longer of two overlapping names, without the legal form (ТОВ, ФОП, ПП), names shorter than 3 letters ignored: `../automation/rule-changes-document.md`.

## Limits
Filling parties from the subject does not work in companies with encryption.

## Undo
Add the party back; rows deleted together with it must be added again.

## Related
- `change-card.md`
