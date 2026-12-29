# Send a document to people after registration

**Asks like:** відправити зареєстрований наказ на ознайомлення, надіслати договір ще комусь, разослать приказ сотрудникам, отправить на доп. подпись после регистрации, переслати документ колезі
**In short:** "Надіслати документ" sends at once, without waiting for signing or registration, and a counterparty chosen without a contact person gets no letter, with no warning, unless it is a connected partner company.
**Not this:** only let someone see it -> `open-access.md`; a signer in the order of the route -> `../signing/add-signer.md`; a mailing that starts by itself at registration -> `../automation/template-route.md`.

## Where
- The menu of the document -> "Надіслати документ" -> "Тип напрямку" and recipients.
- API: `CreateDocumentPlanItem` with `IsInitial` false, no stage, `IsLaunchItem` true (otherwise the row is only saved); or `CreateDocumentPlanItemsBySendGroup` for a recipient group.

## Who can
A position that has access to the document and may act on documents ("Об'єкти - Дії").

## Before you start
For documents only; there is no item for a rejected or deleted one. For a counterparty choose the contact person. A send planned in advance is the mailing in "Розсилка та резолюції": it starts at registration, and an error in its row stops auto registration, and the reason is written on that row; deleting the row means that recipient gets nothing by itself. Rows of one stage there go together; the next stage starts when all tasks of the previous one are closed ("До відома" gives no task and does not hold it). Change the order by dragging, "Об'єднати", "Розділити тут" or the field "Черговість".

## Already filled in
Additional signers already on the document are not offered again for signing kinds.

## Steps
1. Choose "Надіслати документ".
2. Choose "Тип напрямку": "До виконання", "До розгляду", "До відома", "На погодження", "На підпис", and "На візу" or "На затвердження" if the company switched them on.
3. Choose recipients; for execution each executor gets a separate row, with the controllers you chose.
4. Add a description and access if needed and send. Files and links are not added here.

## What it does not do
- "Переслати" on a message forwards that message, not the document.
- Does not wait for a stage and does not turn on auto sending.
- A signature asked this way does not replace a mandatory signature of the route; it appears under "Додаткові підписи".

## What happens by itself and to others
- What was sent for execution, review or information appears under "Додаткова розсилка та резолюції", signature kinds under "Додаткові підписи".
- The mailing that starts at registration goes on behalf of the last signer; the owner gets a copy.
- **Sends a message:** it goes out at once; recipient groups are expanded into people.
- Vacant or inactive positions of a chosen department or organisation are left out without notice.

## Limits
A row that fails the route checks is refused.

## Undo
The sender, or whoever may assign tasks to the sender, deletes the row; it has no "Відкликати". What was already read stays with the recipient.

## Related
- instead: `../signing/add-signer.md`
- instead: `open-access.md`
- after: `../signing/recall-from-signing.md`
