# Send a document to M.E.Doc

**Asks like:** відправити акт у Медок, документ завис "готується", как отозвать из M.E.Doc, відв'язати від ПТАХ, результат відправлення невідомий, "документ не було надіслано в ПТАХ або обмін за ним ще не завершено"
**In short:** Two signatures of yours come first, on the file and on the XML, then it goes. "Відкликати з ПТАХ" blocks it at the counterparty; "Відв'язати від ПТАХ" leaves it there.
**Not this:** Вчасно -> `vchasno-send.md`; a state body -> `state-bodies.md`.

## Where
- Signing route: your signers, then exactly one counterparty row with "Платформа" = "ПТАХ"; then "Надіслати в ПТАХ" or automatic routing.
- API: `SendDocumentToPtakh`, `WithdrawDocumentPtakhSending`, `ForceWithdrawDocumentPtakhSending`, `RecallDocumentFromPtakh`, `RetrySendDocumentToPtakh`.

## Who can
The executor of the document (or a position that manages the executor) with the rights "Зовнішні комунікації" (the owner and administrator roles alone do not give it) and "Об'єкти - Дії"; the organization connected, the company not encrypted.

## Before you start
- An outgoing or internal document. Your signers, all from one connected organization, come first; the counterparty is on a later stage and has a ЄДРПОУ in its card.
- The first file to sign becomes the print form: PDF, XML, DOC, DOCX, XLS, XLSX, JPG, JPEG, PNG, TXT or RTF. If it is not a PDF, press "Конвертувати": until then signing and sending are unavailable. If the document is already signed, the window warns "Існуючі підписи документа стануть недійсними."; through the API the refusal "Основний файл змінився або його підписи стануть недійсними…" means the same or a changed file: read the document again and confirm only with the person's consent.
- Qualified signatures, CAdES. Extra attachments: up to 30, up to 50 MB each, unique names with extensions, the same file not twice.
- With the agent offline the document waits in a queue; only "Відкликати з ПТАХ" needs the agent online.

## Already filled in
The file is sent as a PDF print form.

## Steps
1. Wait for "Підготовка XML" to end; over two minutes: check the agent.
2. Sign both XML and PDF ("Очікує підписання XML і PDF"). "Підготувати" appears if ПТАХ was chosen after you signed.
3. Send; watch "Відправлено", "Доставлено отримувачу", "Підписано отримувачем".

## What it does not do
- After it is handed over, the data sent to the counterparty cannot be changed; a change before that cancels the preparation.
- Once the counterparty has signed, neither recall nor unlinking is offered.
- Deleting the document in Schrift takes nothing back from the counterparty, and after deleting or unlinking the recall is no longer offered: recall first, wait for the confirmation, then delete.

## What happens by itself and to others
- **Sends a message:** the document appears in their M.E.Doc.
- "Відкликати з ПТАХ" is offered while the document is sent or delivered and the counterparty has neither signed nor refused; after their refusal only unlinking is left. It asks M.E.Doc to block the document, waits for confirmation and may fail ("Помилка відкликання з ПТАХ").
- **Another way:** before the agent takes it, a change of the document or its route cancels the sending, or use `WithdrawDocumentPtakhSending`. Your signatures already given become invalid, as after a recall: sign and send again.
- **Cannot be undone:** "Відв'язати від ПТАХ" removes your signatures and any refusal text and stops the automatic launch of the route; the counterparty keeps the document.

## Limits
- "Команду вже передано агенту ПТАХ - документ більше неможливо відкликати": wait until it is sent, then "Відкликати з ПТАХ".
- "Результат попереднього відправлення в ПТАХ невідомий…": check with them first; repeating may send twice.
- "Агент ПТАХ недоступний…" may also appear when the exchange service itself is down.
- "Дію за документом неможливо виконати: документ не було надіслано в ПТАХ або обмін за ним ще не завершено": usually the counterparty's row was launched before the preparation (the button hint is "Документ ще не підготовлено для ПТАХ"). Start with your own signers or press "Підготувати", sign both, then send.
- "Основний файл неможливо конвертувати в PDF: потрібна згода підписантів на зміну документа, а для зареєстрованого документа також відкрите редагування.": the document is signed and not every signer allowed changes; a registered one must also be opened for editing (`../documents/edit-signed-or-registered.md`). Then convert; the signatures break and are given again.
- "Помилка надсилання документа в ПТАХ": the reason stands after a colon. "Додайте до документа файл для надсилання в ПТАХ": there is no file to make the print form from; add one.

## Undo
Recall or unlink as above; then send as new.

## Related
- `medoc-connect.md`
- `medoc-receive.md`
