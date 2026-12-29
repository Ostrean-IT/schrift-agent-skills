# Send a document for approval and signing

**Asks like:** як відправити документ на підпис, відправити на погодження, отправить договор на подпись директору, чому директор не бачить документ, нажал отправить а дальше не пошло
**In short:** Build the route of people in "Процес підписання" and send it. The send button sends one row only: the rest wait until somebody sends them or "Автонаправлення" is on.
**Not this:** a notice without a signature -> `inform-or-execute-row.md`; a signature after registration -> `add-signer.md`; your own signature -> `sign-document.md`.

## Where
Web app: document card or creation form, block "Процес підписання" -> "Додати" -> choose the kind and the signer -> "Надіслати на підпис" on the row.
API: CreateDocumentPlanItem, LaunchDocumentPlanItem for one row, LaunchDocumentPlan for auto-sending; IsLaunchPlan in CreateDocument.

## Who can
A position with the right to sign documents that is the document owner or may assign tasks to the owner. While "Вільна постановка задач" is on (the default), that is every position with access to the document and the signing right. To send a row already added, the signing right is not needed -> `send-row-by-hand.md`.

## Before you start
- The files to sign are final: a later change of them breaks signatures -> `signatures-after-change.md`.
- A signer's position needs a person with access.

## Already filled in
- A new signing row gets the company's default deadline -> `signing-deadline.md`.
- In the creation form "Автонаправлення" is off, except in a copy of a document where it was on.

## Steps
1. Add the rows and set who signs first -> `order-and-stages.md`.
2. Switch on "Автонаправлення" to have the stages go one after another (the first goes out at once, in the creation form - on saving), or press "Надіслати на підпис" on each row.

## What it does not do
- Stages alone send nothing.
- An additional signature stays possible after registration -> `add-signer.md`.
- Recipients in "Розсилка та резолюції" get nothing from their rows before registration ("Надіслати документ" sends at once).
- There is no send button on your own row when you are the document owner: press "Підписати".
- In the "Надіслати документ" window with "На підпис", a counterparty is chosen only through a contact person: picking the organisation opens its contacts, and one without contacts is not offered; add the contact first.

## What happens by itself and to others
- The signer gets a task and access to the document; the row shows "Надіслано".
- **Sends a message:** an outside contact gets an e-mail with a link once their row is sent.
- A passed exact deadline is replaced by the default one before sending.
- If automatic registration is set for the document, collecting all signatures registers it, and then the mailing rows go out.

## Limits
- One person cannot stand in two rows of the route that ask for a mark (signature, approval, visa, confirmation): "У плані вже є рядок підпису для цього підписанта. Скористайтеся наявним рядком." Exceptions: a review row beside the main one, seal rows, and a new holder of a position -> `new-person-on-position.md`.
- **Does not work when:** (no send button) the row is already sent or signed, the document is registered or blocked, the position is vacant or has no access, company stage control holds it, or the deadline has passed with recall after it ticked.

## Undo
Before the signature: "Відкликати" on the row -> `recall-from-signing.md`. The recipient keeps the access already given.

## Related
- usually next: `auto-sending.md` - so that stages move by themselves
- if it came back: `refuse-to-sign.md`
