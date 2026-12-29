# Who signs first and who at the same time

**Asks like:** спочатку юрист потім директор, щоб підписували по черзі, пусть подписывают одновременно, как поменять очередность подписантов, директору прийшло раніше ніж юристу
**In short:** Rows of one stage go in parallel, stages go from top to bottom. The order is enforced only with "Автонаправлення" on or with the company's stage control; otherwise a row can be sent early by hand, even to a counterparty (ПТАХ rows wait for your own earlier ones).
**Not this:** one of several people is enough -> `any-one-signs.md`; make it move without clicks -> `auto-sending.md`.

## Where
Web app: "Процес підписання" in the document card or creation form, in a template and in an automation rule. API: UpdateDocumentPlanItemStage.

## Who can
The document owner or whoever may assign tasks to the owner, while the document is not registered. While "Вільна постановка задач" is on (the default), every position with access to the document whose role works with documents.

## Before you start
If the order must be guaranteed, the company setting "Увімкнути контроль етапів та правил" (off by default) is the strict way -> `mandatory-approver.md`.

## Already filled in
A new signature row joins the stage of the last signature, in parallel with it; if the route has only one stage and it holds approvals, the signature lands beside them and goes out together with them. A new approval, visa or confirmation joins the last row of its kind and moves the signatures not yet given after itself. With stage control a new row gets a new stage at the end. Check the stage after adding.

## Steps
1. Drag the row: into a stage ("Додати в цей етап (паралельно)") or between stages ("Окремим етапом (послідовно)").
2. Or choose "Черговість" in the opened row, or press "Об'єднати" between stages or "Розділити тут" inside one.
3. Send, or switch on "Автонаправлення".

## What it does not do
- With "Автонаправлення" off, arranging stages sends nothing.
- "Надіслати на підпис" without stage control does not wait for earlier stages.
- Review rows form their own part before the main one and cannot share a stage with signatures.
- A row that is already sent (and not refused), protected (for anyone without "Особливі права в документах") or held by an integration stays in place: "Черговість цього рядка не змінюється: рядок уже надіслано, він захищений або його етап веде інтегра…".
- The order of another company's signers is not changed from your side ("Порядок підписів іншої компанії не змінюється"), with one exception: the owner's company gave your company editing and the document can still be changed. Then unsigned rows of the owner can be moved, and the new order goes back to the owner and the other companies.
- While a rule's "Блокування документа" holds the document, rows are moved only with "Особливі права в документах".

## What happens by itself and to others
- In a document already exchanged through Вчасно, a counterparty's row waits for every open earlier row, your approvals and visas included, and then goes out by itself, even with "Автонаправлення" off. Sent by hand it waits for none of them unless stage control is on.
- **Sends a message:** with "Автонаправлення" on, a row moved into the current stage goes out by itself as soon as it is saved.
- With stage control a row is not placed before a stage that already has a signature of your company, except by a position with "Особливі права в документах".

## Limits
With stage control, a sent signature, approval or visa row that now stands after an unfinished row is recalled by the system (not exchange rows; company automation must be running), and "Автонаправлення" stays on.

## Undo
Move the row back. Signatures already given stay; a task recalled by stage control does not return by itself unless "Автонаправлення" is on, and a message already sent stays sent.

## Related
- usually next: `auto-sending.md`
- to send one row early: `send-row-by-hand.md`
