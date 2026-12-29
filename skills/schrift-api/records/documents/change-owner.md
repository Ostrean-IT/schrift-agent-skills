# Change the owner of a document

**Asks like:** передати документ іншому співробітнику, змінити відповідального, переназначить ответственного за договор, документ створила інтеграція - хто його підпише
**In short:** One document moves to another position. Pending signature requests of the route are withdrawn and have to be sent again.
**Not this:** all the work of a position -> `hand-over-documents.md`; only let someone see it -> `open-access.md`.

## Where
- Document actions menu -> "Змінити відповідального" (window "Змінити власника").
- API: `ChangeDocumentExecutor`; a document made by a program belongs to the position the key acted as, so change it afterwards if needed.

## Who can
The owner or whoever may assign tasks to the owner, while the document is a draft. The owner of a registered document is changed only in super-administrator mode (by API - with a super-administrator key).

## Before you start
Note who was asked to sign in the route: their requests are withdrawn. Requests under "Додаткові підписи" stay.

## Already filled in
none

## Steps
1. Choose the new owner (a position).
2. **Cannot be undone:** the withdrawn requests do not come back; save.

Choosing the current owner changes nothing.

## What it does not do
Apart from the signature requests of the route and the registration task, does not change tasks inside the document; requests under "Додаткові підписи" go on.

## What happens by itself and to others
- **Sends a message:** the new owner is notified, gets the right to edit and watches the document.
- The former owner stays among the participants.
- Signature requests of the route are withdrawn; signing can be started again.
- A registration task is cancelled, and for a fully signed document a new one is created.
- Automation rules that watch the owner run.

## Limits
none

## Undo
Change the owner back; withdrawn requests are not restored, send them again.

## Related
- `../signing/send-for-signing.md`
- automatically by a rule: `../automation/rule-changes-document.md`
