# Refuse to sign and say what to fix

**Asks like:** відмовитись підписувати, повернути на доопрацювання, отклонить договор с комментарием, не согласен с суммой как вернуть, що буде з документом після відмови
**In short:** "Відмовити" returns your row with a comment and stops "Автонаправлення". It does not reject the document, except in exchange: any refusal in a Вчасно document, and a refusal of a document received through ПТАХ, is final for the other side.
**Not this:** you already signed -> `cancel-own-signature.md`; the sender takes it back, or somebody else signs instead of you -> `recall-from-signing.md`; reject the whole document -> `../documents/reject-document.md`.

## Where
Web app: your row in "Процес підписання", button "Відмовити". Mobile app: "Відмовити" on the document or while viewing its files. API: RejectTaskSigning, RejectTaskVisaing, RejectTaskAgreement, RejectTaskApproval.

## Who can
The signer of a sent row. No button when you are the document owner and the row is your own, whoever sent it (a document received from another company or through exchange is an exception): recall the row instead (before deleting it read `recall-from-signing.md`).

## Before you start
In a Вчасно document, or one received through ПТАХ, read the warning: the refusal sets "Відхилено" for good on the other side. The same window offers to cancel the task instead, which lets you sign later.

## Already filled in
none

## Steps
1. Press "Відмовити", write what to correct (required, up to 1000 characters), confirm.

## What it does not do
- It does not cancel signatures already given.
- An ordinary document does not get the status "Відхилено", so searching by that status does not find refusals.
- It does not take your access away.
- In an alternative row a refusal answers for the whole group; to step out alone use "Вийти з групи" -> `any-one-signs.md`.

## What happens by itself and to others
- The row shows "Відмовлено в підписанні" with your comment; those with access see it. An additional signature row (outside the stages) disappears instead; the refusal stays as an event.
- If another company on the platform also sees this signature row, they get the refusal with your comment.
- "Автонаправлення" of a draft switches off; the next rows wait.

## Limits
A signer cannot refuse a row after its deadline if recall after the deadline has taken it back.

## Undo
Your own refusal by mistake: open the event of the refusal and delete it ("Видалити подію?"), and the task is yours again; "Автонаправлення" stays off, so ask whoever leads the document to switch it on, or the next signers get nothing; the limits are those of your own signature -> `cancel-own-signature.md`. If that is not offered, the sender corrects the document and sends the row again (the refusal stays in history), or changes the signer in it. Deleting the refused row instead can send a document signed by the others to registration without this signature -> `recall-from-signing.md`. Switching "Автонаправлення" back on re-sends it to the same person.

## Related
- usually next: `auto-sending.md`
- change the text: `signatures-after-change.md`
