# Reject a document that is not registered

**Asks like:** відхилити документ, зупинити договір, відмінити чернетку, отменить документ до регистрации, документ уже не нужен но удалить не даёт
**In short:** Stops an unregistered document and keeps its history; unsigned signature requests are withdrawn and do not come back by themselves.
**Not this:** remove it from the lists -> `delete-document.md`; the document is already registered -> `../registration/undo-registration.md`; you are a signer who disagrees -> `../signing/refuse-to-sign.md`; refuse to register it -> `../registration/refuse-registration.md`.

## Where
- The menu of the document -> "Відхилити документ" -> window "Відхилити документ?".
- API: `CancelDocument`.

## Who can
The owner of the document, whoever may give tasks to the owner, and a super administrator of the company. A signer or other participant cannot use this item.

## Before you start
There is no item for a registered document, a document already rejected, a document in group signing, in the archive or in the trash. A key "for AI" is refused on a signed document exchanged through СЕВ ОВВ.

## Already filled in
none

## Steps
1. Open the document and choose "Відхилити документ".
2. Write the reason: the comment is mandatory.
3. Press "Відхилити".

## What it does not do
- Does not delete the document: it gets the status "Відхилено" and stays in the list under "Усі".
- Does not remove signatures already put.
- Does not close execution and other tasks: close them separately.

## What happens by itself and to others
- The registration task is closed.
- Signature requests that are not answered yet are withdrawn from the signers.
- **Sends a message:** rejecting a signed document exchanged through СЕВ ОВВ sends a notification there; undoing the rejection does not recall it.
- A refusal to sign in a document exchanged through Вчасно, or by the counterparty in Вчасно or ПТАХ, can reject the whole document without this item.

## Limits
A reason is required.

## Undo
The author of the rejection deletes that action in the tab "Події" ("Видалити подію"). When others see the document, only within the company time limit for changing shared events (24 hours by default, see `delete-document.md`). Withdrawn signature requests do not come back: send for signing again. The registration task does not come back by itself either: register the document yourself (`../registration/register-document.md`).

## Related
- instead: `delete-document.md` - when the document should not be seen at all
- usually next: `../signing/send-for-signing.md` - after the rejection is undone
