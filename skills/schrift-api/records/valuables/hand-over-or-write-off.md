# Hand over, accept or write off a valuable

**Asks like:** передати ноутбук іншому співробітнику, как принять ценность, списати майно, чому не можу списати чужу цінність, потрібна згода на передачу, блокування переміщення, щоб без мого дозволу не передали оригінал
**In short:** The responsible employee starts a transfer or a write-off. A transfer takes effect only when the receiver accepts it.
**Not this:** putting new property on record -> `register-valuable.md`; handing over documents -> `../documents/hand-over-documents.md`.

## Where
- The valuable's card: "…" menu: "Передати", "Прийняти", "Відмовити у прийнятті", "Списати".
- API: `SendMaterialValuableTransfer`, `ReceiveMaterialValuable`, `RejectMaterialValuableReceipt`, `WriteOffMaterialValuable`, `SetMaterialValuableConfirmer`.

## Who can
- Transfer: the responsible. Someone else, a manager or an administrator included, only when the responsible position is inactive or vacant and the rules give them control; the owner role alone does not allow it. The tool "Змінити доступ до об'єктів" does not move valuables either.
- Write-off: the responsible, such a controlling position, or a company owner who has access to the valuable.

## Before you start
A valuable is held by the position, not by the person. Whoever takes the position later holds it; a person who moves to another position does not carry it along. If it should move with them, or someone is leaving, have them transfer it while still on the position.

## Already filled in
The transfer task gets the company deadline for signing, registration and valuables, 48 hours by default ("Загальні налаштування"). After it the valuable still stays with the sender until accepted.

## Steps
1. "Передати", choose the receiver.
2. The receiver accepts with "Прийняти" or refuses with "Відмовити у прийнятті"; the storage place is checked on receipt.
3. Write-off: "Списати". Without a confirmer it is written off at once.
4. Consent (a movement lock): an employee with access presses "Встановити контроль за переміщенням" in the valuable's menu; transfer and write-off then wait for the consent of each who set it (none is asked from one who is acting or receiving). There is no separate button: the same "Передати" or "Списати" then opens a request for consent with the button "Запросити". "Зняти контроль за переміщенням" removes one's own.

## What it does not do
- Nobody appoints a confirmer: each sets this control for their own position.
- Consent to a write-off does not write off: whoever may write off presses "Списати" again. An approved transfer goes to the receiver by itself.

## What happens by itself and to others
- Until acceptance the previous holder stays responsible. After it the receiver gets the rights of a holder, and open inventories of both sides change.
- Participants get tasks and notifications.

## Limits
Cancelling a plan or a transfer keeps the owner. A completed acceptance is reversed only by the receiver (see Undo) or by a transfer back.

## Undo
"Скасувати передачу" before acceptance, "Скасувати списання цінності" before a planned write-off. A write-off (at once or by an approved plan) or an acceptance is reversed by deleting its event in the valuable's feed: only from the position that did it, and only while no newer movement stands after it; the administrator role does not allow it. A deleted acceptance returns the valuable to the previous holder. A confirmer's refusal returns the task to the plan.

## Related
- `register-valuable.md`
- `inventory.md`
- `../people/employee-leaves.md`
