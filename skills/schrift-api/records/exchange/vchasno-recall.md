# Recall or unlink from Вчасно

**Asks like:** відкликати документ із Вчасно, отозвать отправленный в Вчасно, відв'язати від Вчасно, видалили документ у Шрифт, а у Вчасно він є, куди зникла причина відмови
**In short:** Two different actions: "Відкликати з Вчасно" before any signature deletes it there; "Відв'язати від Вчасно" after signatures only cuts the link and leaves the document in Вчасно.
**Not this:** recall a signing request inside Schrift -> `../signing/recall-from-signing.md`; delete the document -> `../documents/delete-document.md`.

## Where
- The document menu: "Відкликати з Вчасно" or "Відв'язати від Вчасно", depending on whether there are valid signatures.
- API: `WithdrawDocumentVchasnoSending`, `ForceWithdrawDocumentVchasnoSending`, `CheckDocumentDeletedInVchasno`.

## Who can
The executor of the document or a position that manages the executor, with the right "Зовнішні комунікації" (the owner and administrator roles alone do not give it) and the right to add the main file; not for incoming; the integration active.

## Before you start
Copy the text of a refusal if you need it. Before unlinking, delete the document in the Вчасно web interface if it must disappear there.

## Already filled in
none

## Steps
1. Recall: "Відкликати з Вчасно" -> "Відкликати".
2. Unlink: "Відв'язати від Вчасно" and confirm; read that it cannot be reversed.
3. Check in Вчасно that the document is gone.

## What it does not do
- A recall is not a guarantee: if Вчасно refuses to delete, the recall still succeeds here and the document **stays in Вчасно**. If Вчасно is busy or does not answer, the recall fails.
- Unlinking does not delete anything in Вчасно; if that document changes later, it is imported into Schrift again.

## What happens by itself and to others
- **Cannot be undone:** the Вчасно signing and information rows are withdrawn, the automatic launch of the route stops, the refusal events and their text are erased.
- After a rejection a recall or unlinking lifts the cancellation, and the document returns to "Підписання", or to a draft if no signature or signing row is left in it.
- Deleting an outgoing document without valid signatures also deletes it in Вчасно; an incoming one stays there, and so does one with any valid signature, your own included.
- Deleted in Вчасно by someone: Schrift shows "Документ видалено у Вчасно" only after the document is opened, refreshed or sent.

## Limits
- **Does not work when:** the document is incoming, or registered and its main file may no longer be changed: neither action is offered.
- A counterparty keeps whatever they already saw or downloaded.

## Undo
Send again: `vchasno-send.md`.

## Related
- `vchasno-incoming.md`
- `../documents/reject-document.md`
