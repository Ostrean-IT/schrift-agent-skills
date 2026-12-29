# Cancel a signature given by mistake

**Asks like:** я підписав помилково, скасувати свій підпис, директор подписал не тот вариант, як прибрати чужий підпис, кнопки скасувати підпис нема
**In short:** Delete your own signature event, or a manager with a special right presses "Скасувати підпис" on anyone's. Signatures stored together in one file fall together.
**Not this:** not signed yet -> `recall-from-signing.md` or `refuse-to-sign.md`.

## Where
Own: open the event of your signature and delete it ("Видалити подію?"). Anyone's: "Процес підписання", icon "Скасувати підпис" on the signed row. API: ViolateDocumentPlanItemSignature; own event - the DELETE of an event.

## Who can
Own event: the signer, no special right. "Скасувати підпис": "Особливі права в документах" (by default the company owner and administrators) plus being the document owner or able to assign tasks to the owner; while "Вільна постановка задач" is on (the default) access to the document is enough for the second condition. It cancels anybody's signature of your company.

## Before you start
Deleting your event is not possible: for a signature of the route on a registered document, after exchange with another company, when one file also holds others' signatures, or after the company's time limit ("Ліміт за часом, протягом якого можлива зміна та видалення багатосуб'єктних подій", 24 hours by default; not applied to holders of the right to change "Загальні налаштування", by default only the owner, or to events nobody else sees).

## Already filled in
none

## Steps
1. Ask the person to confirm: the next stage may already have started.
2. Delete your event, or press "Скасувати підпис" and confirm.
3. **Another way:** neither is available (no special right, the time limit passed) - in a document not yet registered the owner, or whoever may assign tasks to the owner (by default every position with access whose role works with documents), can delete the signed row itself (the trash icon on it): the signature goes with the row; then add the row again and send it. First make sure another row of the route is still open: if all the others are finished, the document counts as signed without this one and goes to registration, with "Автоматично" at once under a number. The same person cannot be added before the deletion, so in that case switch "Автоматично" off first (`../registration/who-registers.md`) or add a row for another signer.

No trash icon on a document signed by both companies, on another company's row, in a Вчасно or ПТАХ exchange with a signature already given, on a protected row without "Особливі права в документах" or on a rule's row while rules work.

## What it does not do
- No icon for another company's row, a public signing, an additional signature outside the stages, or a document in Вчасно or ПТАХ exchange ("Скасувати підпис не можна: документом обмінюються через зовнішній сервіс").
- No icon on any row of a file holding several signatures when one of them cannot be cancelled.
- In a registered document, or one signed by both your company and a partner company in Schrift, only if the signers allowed changes ("Дозволено зміну документа" on their rows).
- It does not take access away or undo what others already did.

## What happens by itself and to others
- The row reads "Не надіслано" again. After "Скасувати підпис" the event stays in history.
- With the company's stage control the system recalls rows already sent that stand after this one.
- "Автонаправлення" of a draft switches off.
- "Документ містить пов'язані підписи. У разі підтвердження їх також буде відкликано."

## Limits
Also a visa, an approval and a refusal can be removed by deleting your event.

## Undo
Sign again after sending the row.

## Related
- `signatures-after-change.md`
