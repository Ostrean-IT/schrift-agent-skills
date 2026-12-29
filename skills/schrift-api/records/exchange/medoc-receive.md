# Accept a document from M.E.Doc

**Asks like:** прийшов акт із Медка, як підписати вхідний з ПТАХ, чому немає кнопки "Прийняти", відмовити контрагенту з Медка, не всі документи прийшли
**In short:** It arrives as an incoming document with a signing row for your signer; you answer by signing every file or refusing. The answer leaves only when all assigned signers have signed.
**Not this:** send your own -> `medoc-send.md`; from Вчасно -> `vchasno-incoming.md`.

## Where
- The incoming document: "Прийняти" or "Відхилити" at the top of the card; in the route row and in the task the first one is called "Підписати".
- Missed ones: "Адміністрування" -> "Акаунт компанії" -> "Інтеграції" -> "ПТАХ" -> "Додатково": "Завантажити документи за період з ПТАХ", "Оновити документ ПТАХ у Шрифт", "Синхронізувати з ПТАХ документи, не оброблені в Шрифті".
- API: `ResendDocumentPtakhAnswer` to send a failed answer again.

## Who can
Signing: the assigned signers. Loading: "Налаштування інтеграцій". Sending a failed answer again: the executor of the document or a position that manages the executor, with the right "Зовнішні комунікації".

## Before you start
The company is not encrypted. With the agent offline you can still answer: the answer waits in a queue until it is back.

## Already filled in
The default signer of the connection (otherwise the responsible position) gets the signing row on the first stage.

## Steps
1. Open the incoming document and check the files.
2. If your signing row is "Не надіслано", press "Надіслати" in it: it starts by itself only with automatic routing on.
3. "Прийняти" and sign with the key, or "Відхилити".
4. If the answer failed, the tasks reopen: "Повторно надіслати відповідь у ПТАХ". Exception: for a document of several parties whose earlier answer left only partly or with an unknown result a new answer is refused; finish it in M.E.Doc.

## What it does not do
- **Another way:** to take away only the signing task and send the counterparty nothing, use "Скасувати задачу" in the signing window; "Відхилити" is final and goes to them.
- A period load brings only what the agent already passed to Schrift and Schrift did not take in; it does not read M.E.Doc's archive.
- In a read-only organization there is no signing task and neither action is offered.
- **Do not press "Не оновлювати документи, що надійшли з ПТАХ на поточний момент"** without meaning to skip them.

## What happens by itself and to others
- **Cannot be undone:** the sent signature or refusal goes to the sender.
- The sender's recall cancels a document you have not closed.
- Delivery receipts become notes by Schrift Bot.

## Limits
According to the help center tax documents (ПН, РК, ТТН, АН) are not processed by Schrift: keep them in the tax program.

## Undo
none

## Related
- `medoc-connect.md`
- `../documents/reject-document.md`
