# Change the card of a document

**Asks like:** змінити тему документа, виправити відправника або суму, изменить поля в карточке, чому поле сіре і не редагується, де поля компанії
**In short:** The subject, description, sender data, amount, dates and own fields are edited on the card. After signing or registration many of them close.
**Not this:** type -> `change-document-type.md`; template -> `change-document-template.md`; owner -> `change-owner.md`; signed or registered text -> `edit-signed-or-registered.md`.

## Where
- Open the document; the subject is in the header, the rest in "Деталі".
- API: `UpdateDocument`, `UpdateDocumentProperties` (own fields), `UpdateDocumentSenderData` (sender, amount, dates of a draft).

## Who can
- Before registration: those who manage the document - the owner, whoever may assign tasks to the owner, and participants with the right to edit.
- Own fields can have their own list of editors and conditions: `../directories/required-and-restricted-fields.md`.
- Amount and dates after registration: with "Особливі права в документах" or in superadmin mode: `amounts-and-validity-dates.md`.

## Before you start
If only files were signed, a new subject or description breaks no signature. When the card is signed too (always so for a document without files to sign), the subject, the description and the rows of an open table are part of what was signed. Changing them breaks signatures, and on an unregistered document signed only by your own employees or by link the fields are not locked and nobody is asked: tell the signers first, see `edit-signed-or-registered.md`.

## Already filled in
The sender block ("Дані вхідного документа": "Надійшов від", "Підписант", "Номер", "Дата") exists only on an incoming document. It closes at registration.
- **Another way:** to correct the sender's number or date after registration, open editing, change the field and close editing (`edit-signed-or-registered.md`).

## Steps
1. Change the field on the card.
2. The change appears in the history: `document-history.md`.

**Does not work when:** you may only read, the document is registered and not opened for editing, or it is signed both by you and by a partner company: then the subject field is inactive.

## What it does not do
- A name built by a rule is rebuilt: change the field it is built from, or the rule.
- Does not change the registration number.

## What happens by itself and to others
Rules that watch the changed field run again and may change the route or other fields: `../automation/manual-change-and-rules.md`.

## Limits
A required own field that is empty keeps the document from being registered, even if you may not edit it (a list field whose filter leaves nothing to choose is the exception).

## Undo
Type the old value back; the history shows what it was.

## Related
- `fill-parties.md`
- `../directories/own-fields.md`
