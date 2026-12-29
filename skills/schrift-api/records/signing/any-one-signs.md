# Any one of several people may sign

**Asks like:** щоб підписав будь-хто з бухгалтерії, хто вільний той і погодить, пусть подпишет кто-то из директоров, треба щоб один із двох, чому в інших зникла задача
**In short:** "Альтернативне виконання" puts several positions in one row: the first to sign, or to refuse, closes it for everybody else.
**Not this:** everybody must sign - a separate row for each in one stage -> `order-and-stages.md`; many people sign their own copies -> `group-signing.md`.

## Where
Web app: the card of a saved document, the opened row, checkbox "Альтернативне виконання"; also a template and an automation rule. The creation form has no such checkbox. API: IsAlternativeExecution in template and rule rows.

## Who can
Whoever can edit the route -> `send-for-signing.md`.

## Before you start
Works for "Віза", "Погодження", "Затвердження", "Підпис" and "До виконання" rows. Not for a seal, group or joint signing, nor in documents exchanged through Вчасно or ПТАХ.

## Already filled in
In the card of a saved document, choosing a recipient group for a signature, visa or approval asks: "Будь-хто один з групи" makes one shared row, "Усі з групи" a row for each. A template or rule takes the group as one shared row without asking; the creation form makes a row for each.

## Steps
1. Tick the checkbox and choose the people, a department, an organisation or a recipient group.
2. Send the row.

## What it does not do
- A member cannot sign the shared row from the document as its owner; each signs from their own task.
- A position already standing in another signature row of this document is left out of the group. If nobody is left, the row is not sent.
- The list cannot be changed after sending: "Відкликати", change, send again.

## What happens by itself and to others
- Every member gets the task and access (a vacant position gets nothing); the row shows "Один з групи".
- After one signs, the others' tasks close.
- A refusal by one member is the answer of the whole group and closes the row as well. Whoever only steps aside uses "Вийти з групи", not "Відмовити".
- With one person left, an ordinary task to them is made.

## Limits
A member may leave the group and return ("Повернутися до участі"); the last remaining one cannot leave.

## Undo
Cancel the winning signature -> `cancel-own-signature.md`, or recall the row before anyone signs -> `recall-from-signing.md` (a "До виконання" row has no recall).

## Related
- `add-signer.md` - one more required signer instead
