# Send one row by hand

**Asks like:** відправити тільки директору, надіслати конкретному підписанту зараз, отправить второму не дожидаясь первого, нема кнопки надіслати на підпис, як нагадати повторно відправивши
**In short:** "Надіслати на підпис" on a row gives the document to that signer at once. It does not wait for earlier stages unless the company has stage control.
**Not this:** all stages by themselves -> `auto-sending.md`; a resolution -> `resolutions.md`.

## Where
Web app: "Процес підписання", the button on the row. API: LaunchDocumentPlanItem.

## Who can
A position with access to the document whose role works with documents (the signing right is not needed), and that is the document owner or may assign tasks to the owner; while "Вільна постановка задач" is on (the default) the second condition holds for everybody.

## Before you start
Check that sending out of order is intended, above all to an outside signer.

## Already filled in
If the exact deadline has passed, a new default one is put before sending.

## Steps
Press "Надіслати на підпис" on the row.

## What it does not do
- It does not wait for earlier stages without stage control, even if an approval before it is not given.
- It does not send the next rows.
- Exception: a counterparty row in ПТАХ exchange is refused while your own earlier ПТАХ signatures are missing. A Вчасно counterparty row does not wait when sent by hand without stage control: only "Автонаправлення" holds it.

## What happens by itself and to others
- **Sends a message:** the signer gets a task and access; an outside contact an e-mail with a link.
- The row shows "Надіслано"; "Увімкнути автонаправлення?" may be offered.

## Limits
**Does not work when:** (no button) you are both the owner and the signer (press "Підписати"); the row is sent or signed; the document is registered or blocked; the signer's position is vacant or has no access; stage control holds it; the deadline passed with recall after it ticked (enter a new date). The button is inactive while "Виконуються правила автоматизації".

## Undo
"Відкликати" on the row -> `recall-from-signing.md`; the access given stays.

## Related
- `order-and-stages.md`
