# Create a document and sign it at once

**Asks like:** створити і відразу підписати, як підписати свій документ без відправки, немає кнопки "Створити і підписати", создать и сразу подписать
**In short:** One button creates the document and opens your own signature. If you close the signing window, the document is still created and stays unsigned.
**Not this:** signing an existing document -> `../signing/sign-document.md`.

## Where
- The creation form, button "Створити і підписати".
- API: `CreateDocument` with the signing rows, then `SelfAffixDocumentSigning`; look in the OpenAPI file for what each accepts.

## Who can
The person creating, when their own position is in a signing, visa, agreement or approval row of this document.

## Before you start
- "Створити і підписати" is shown only with your own signing, visa, agreement or approval row, and not for an incoming document.
- With the company's stage control ("Увімкнути контроль етапів та правил") it is also hidden while an unsigned row of an earlier stage, a review included, stands before yours: press "Створити" and sign when your stage comes. A row of the same stage does not hide it. The control itself -> `../signing/mandatory-approver.md`.
- **Not on production yet:** this hiding. Today the button is shown there too, but your row cannot be signed until its stage comes.
- With registration by another position or automatic registration, choose the registrar or the journal first; while it is empty the button is inactive. When you register it yourself, this is not needed.
- The other conditions of "Створити" apply too: `create-document.md`.

## Already filled in
The template may already contain your signing row and the registration mode.

## Steps
1. Fill the form and add yourself as a signer.
2. Press "Створити і підписати".
3. Sign in the window that opens. If your row cannot be signed yet, you get a notification with a link instead of the window.

## What it does not do
- Does not undo the creation when you cancel signing: the document stays as an unsigned draft, open it and sign later.
- Does not send the document to the other signers unless automatic sending ("Автонаправлення") is on.

## What happens by itself and to others
If your signature is the only one and automatic registration is chosen, the signed document is then registered and goes on to the mailing by itself.

For an incoming document with automatic registration, a chosen journal and no signers the button is "Створити і зареєструвати".

## Limits
none

## Undo
Your own signature can be taken back: `../signing/cancel-own-signature.md`. The draft can be deleted: `delete-document.md`.

## Related
- usually next: `../signing/send-for-signing.md`
- `../registration/register-document.md`
