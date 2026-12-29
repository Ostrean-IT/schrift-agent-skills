# Take a document back from signing

**Asks like:** відкликати з підпису, знайшов помилку поки не підписали, забрать документ у директора, отозвать отправку, прибрати людину з маршруту
**In short:** "Відкликати" takes back a sent row that is not signed yet, with a comment; "Автонаправлення" switches off. It does not touch signatures already given or the access already received.
**Not this:** remove a signature -> `cancel-own-signature.md`; only replace the signer - pick another one in the sent row.

## Where
Web app: "Процес підписання", button "Відкликати" on the row. API: WithdrawTaskSigning, WithdrawTaskVisaing, WithdrawTaskAgreement, WithdrawTaskApproval.

## Who can
A position with the right to sign documents that is the document owner or may assign tasks to the owner; while "Вільна постановка задач" is on (the default) that is every position with access to the document and the signing right. An outside guest cannot. It works until the row is signed, and before registration.

## Before you start
Decide: correct and resend (recall), another person (change the signer in the row, do not delete it), nobody (delete the row).
- **Cannot be undone:** once the last open row of the route (signature, approval or visa) is deleted, a document signed by the others counts as signed and goes to registration; with "Автоматично" it gets its number without that signature at once and the mailing leaves (`../registration/who-registers.md`). Still need a signature? Add the new row first, then delete the old one.
- **Another way:** only the file is wrong and this signer has not signed: replace the file without a recall. The request stays and the signer sees the new file, with no new request sent; signatures already given break (`signatures-after-change.md`), and a document in Вчасно is recalled from there. Recall first if nobody may sign the wrong text meanwhile.

## Already filled in
none

## Steps
1. "Відкликати", write the reason (required, up to 1000 characters), confirm.

## What it does not do
- **Does not work when:** the row is signed, or it is an additional signature outside the stages: delete that row instead.
- It does not close the access; do that separately -> `../documents/close-access.md`.
- An outside contact keeps the access already received. Sent to a wrong address: the recall itself is a new event and can send that address another letter. First correct the e-mail in the contact, then deactivate the guest link ("Налаштування доступу" of the document -> the contact's row -> "Посилання" -> "Деактивувати"), then recall. The same contact gets the same link back when sent again, so send to a new contact with the right address -> `../documents/guest-link.md`.
- A counterparty's row already sent through Вчасно or ПТАХ has no "Відкликати" (your own signer's row there has it): the exchange is recalled separately, and in ПТАХ the document stays in the counterparty's M.E.Doc unless you use "Відкликати з ПТАХ".
- Another company's signer row is not yours to recall. What that company sent to your own signer you can recall: for you the row reads "Не надіслано", for them still "Надіслано"; you can send it to your signer yourself, and a signature already given is kept.

## What happens by itself and to others
- The signer's task closes and they get your reason; the row returns to "Не надіслано"; "Автонаправлення" switches off.
- A recalled joint signing row disappears.
- **Another way:** to hand the signature to somebody else, pick another signer in the sent row, no recall needed; whoever may edit the route can do it, the current signer too if they may. It recalls the old task itself and keeps "Автонаправлення" on, so with it on the row goes out again by itself at once; an outside contact gets an e-mail.
- With the company's stage control the system itself recalls sent rows that now stand after an unfinished one.

## Limits
Deleting a row is not offered after registration (except an additional row, or when every signer allowed edits after signing), for a protected row without "Особливі права в документах", or for a rule's row while rules work in the document (even with that right).

## Undo
Send the row again or switch "Автонаправлення" on. Deleting a signed row removes its signature, and if one file holds several signatures, all of them.

## Related
- `refuse-to-sign.md`
