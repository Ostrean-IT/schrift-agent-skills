# Ask one more person to sign an existing document

**Asks like:** додати ще одного підписанта, треба щоб і бухгалтер підписав, документ вже зареєстрований а треба ще підпис, как добавить согласующего, кнопки додати нема
**In short:** Before registration add a row in "Процес підписання"; after it use "Надіслати документ" from the document menu. A row added when its turn has already come switches "Автонаправлення" off.
**Not this:** replace a person -> change the signer in the row, or add the new row before deleting the old one; the new holder of a position -> `new-person-on-position.md`.

## Where
Web app: "Процес підписання" -> "Додати" (before registration), or the document menu -> "Надіслати документ" -> the kind of signature. API: CreateDocumentPlanItem.

## Who can
A row with a stage: a position with the right to sign documents that is the document owner or may assign tasks to the owner; while "Вільна постановка задач" is on (the default) that is every position with access to the document and the signing right. An additional signature (step 2) does not need that control over the owner, but it does need access to the document and a role that both works with documents and signs ("Користувач, усі права"); a read-only role is not enough. Signature rows are not offered to a position without the signing right.

## Before you start
- On a document received from another company or system "Підпис" can be unavailable: "Зміна маршруту недоступна для документів, отриманих із зовнішніх систем".
- One person cannot have two marks among the stages of the route (signature, visa or approval alike): "У плані вже є рядок підпису для цього підписанта. Скористайтеся наявним рядком." The second one is still possible outside the stages: step 2 accepts a person who already has a row in the main route, but not one with a "Рев'ю" row. So whoever only pressed "Погодити" can be asked for a signature and the approval stays.

## Already filled in
The deadline is the company default.

## Steps
1. Route: add the row, choose its stage, then send it -> `send-for-signing.md`.
2. Menu: choose the kind and the person; it goes out at once, and an outside contact gets the e-mail at once, if the contact card has an e-mail.
3. A key signature is needed: unless the company uses only КЕП/УЕП, a new row added by hand does not require a key, and the signer may use a picture. On a row of the route press the icon "Натисніть, щоб вимагати КЕП/УЕП" before it is signed. An additional signature (step 2) cannot be made to require a key: the icon does nothing there. Agree with the person to sign with a key and check afterwards, or switch on keys for the whole company -> `signature-policy.md`.

## What it does not do
- A signature sent by "Надіслати документ" stands outside the stages, under "Додаткові підписи", and does not count as a signature of the route: the document can become signed without it.
- Such a row has no "Відкликати": to take it back the sender, or whoever may assign tasks to the sender (see above), deletes it.
- **Cannot be undone:** a new additional signature can delete earlier additional rows that are signed or not sent yet (a refused one is already gone). Asked of an outside contact, it deletes everybody's; asked again of the same position (possible through the API), that position's. So send to all outside contacts first and together, before anybody signs, and to employees after them; if an additional signature is already there, download it with its files before asking a contact.

## What happens by itself and to others
- Signatures already given stay valid: adding a person changes no signed content.
- **Sends a message:** in a document already sent to Вчасно and not signed yet, adding our own signer recalls it from Вчасно and sends it again.

## Limits
A seal row may repeat a person, and so may a review row beside the main one.

## Undo
Delete the row; a signature already in it disappears with it, and the access given stays. Before deleting a row check that another row of the route is still open: without the last one a document signed by the others goes to registration -> `recall-from-signing.md`.

## Related
- `signatures-after-change.md` - when the text must change too
