# A new person took the signer's position

**Asks like:** прийшов новий директор чи треба перепідписувати, попередник підписав а тепер інша людина, нова людина не може підписати, как добавить подпись нового руководителя
**In short:** A second row is needed only if the former holder already signed. An unsigned row belongs to the position, so the new holder simply signs it.
**Not this:** another person on another position -> `add-signer.md`; substitution while someone is away -> `../people/substitute-during-absence.md`.

## Where
Web app: "Процес підписання" -> "Додати" with the same position. An automation rule with the trigger "Нове штатне призначення на посаду" and "Додавати, якщо на посаді інший працівник". API: CreateDocumentPlanItem.

## Who can
Whoever can edit the route -> `send-for-signing.md`.

## Before you start
The position has a current permanent holder who has not signed this document. An acting holder does not count as a new person.

## Already filled in
The deadline is the company default.

## Steps
1. Former holder did not sign: do nothing with the route; the new holder opens the document and signs.
2. Former holder signed: add a row for the same position and send it.

## What it does not do
- The former holder's signature stays valid and is not replaced.
- A second row is refused while the earlier one is still unsigned, with "У плані вже є рядок підпису для цього підписанта. Скористайтеся наявним рядком." although nothing is signed yet.

## What happens by itself and to others
A rule with the trigger above adds the row only while no row of the position is waiting for a signature.

## Limits
Every earlier row of the position must hold a valid signature, and the new holder must not have signed any of them.

## Undo
Delete the added row.

## Related
- moving the work: `../people/hand-over-position-work.md`
- `../people/employee-leaves.md`
