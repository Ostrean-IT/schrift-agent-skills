# What the status of a document means

**Asks like:** що означає статус документа, чим відрізняється "Підписання" від "Реєстрація", чому документ застряг у статусі, почему статус изменился сам, договор подписан но не "Зареєстровано"
**In short:** The system status is worked out from what happened in the document: nobody chooses it by hand. After any signature, refusal, recall or registration it is counted again and can also go back.
**Not this:** your own badges such as "Оплачений" -> `custom-status.md`; states of one signing row -> `../signing/row-states-and-errors.md`; the document is not in the list -> `document-vanished.md`.

## Where
- The card header and the list "Документи"; the filter "Статус" (`find-documents.md`).
- API: `ListDocuments` filters by status.

## Who can
Everyone who sees the document sees its status.

## Before you start
none

## Already filled in
A new document is "Чернетка"; if its route starts at creation, it goes on at once. A new incoming document with no unfinished rows is "Реєстрація" from the start.

## Steps
Read the status, then do what it waits for:
1. "Чернетка": no signing row has been sent. Send the route: `../signing/send-for-signing.md`.
2. "Рев'ю": only review rows before the main route have been sent.
3. "Підписання": the main route has started, or the document is exchanged through Вчасно; somebody still has to act.
4. "Реєстрація": every row is finished and there is a signature, but no number yet: `../registration/register-document.md`. An incoming document gets here without signatures.
5. "Зареєстровано": registered, and all signatures are valid.
6. "Групове підписання" and "Групове підписання завершено": each client signs an own copy: `../signing/group-signing.md`.
7. "Відхилено": stopped by hand, by an automation rule or by a refusal in an exchange service: `reject-document.md`.
8. "Архів": archived through the API: `archive-document.md`. "Видалено": in the trash: `restore-or-delete-for-good.md`.

## What it does not do
A status does not name the person the document waits for: look at the signing rows on the card.

**Does not work when:** all have approved or reviewed but nobody has signed: the document does not reach "Реєстрація" until there is at least one signature or seal (incoming ones excepted).

## What happens by itself and to others
- A broken or withdrawn signature can return the document to an earlier status; a signer's refusal leaves it in "Підписання"; a registered document whose signed content was changed leaves "Зареєстровано" and returns there with the same number when everybody has signed again.
- Each change of status clears your own status on the document (`custom-status.md`).
- Automation rules with a condition on the status react to the change.

## Limits
none

## Undo
There is no direct way back: undo the action that caused it, for example `../registration/undo-registration.md`.

## Related
- `custom-status.md`
- `document-history.md` - who did what
- `../signing/recall-from-signing.md`
