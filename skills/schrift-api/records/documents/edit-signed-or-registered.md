# Correct a signed or registered document

**Asks like:** помилка у підписаному договорі, поправить зарегистрированный документ, немає "Відкрити редагування", чому злетіли підписи, документ більше не "Зареєстровано", "Документ уже не чернетка, тому дія недоступна"
**In short:** A signed or registered document is corrected and signed again; after the first change of signed content the old signatures stop counting. A draft signed only by your own employees or by outsiders by link is not locked: the change voids their signatures without asking them.
**Not this:** cancelling the document -> `reject-document.md`; taking it back from signers before they sign -> `../signing/recall-from-signing.md`; only amount or dates after registration -> `amounts-and-validity-dates.md`.

## Where
- Document actions menu -> "Відкрити редагування" (its window is titled "Запитати редагування"); afterwards "Закрити редагування".
- API: `OpenDocumentEditing`, then `CloseDocumentEditing` or `RejectDocumentEditing`.

## Who can
Those who manage the document: the owner, whoever may assign tasks to the owner, participants with the right to edit. "Відкрити редагування" appears only when the content is locked: on a registered document, or on an unregistered one signed both by your company and by a partner company working in Schrift. Not for a document exchanged through an outside service such as Вчасно.

## Before you start
- An unregistered document with no "Відкрити редагування" and only your own employees' or link signatures: edit it directly. Nobody is asked for consent, so agree with the signers before the first change.
- Changing the subject or description breaks signatures only when the card was signed together with the files; if only files were signed, the signatures stay. With a signed card the rows of an open table are signed content too: name the signers to the client and ask before changing them. A document without files always has a signed card.
- A block on a document stops the route: signatures cannot be asked for again until it is lifted (`document-is-blocked.md`).

## Already filled in
none

## Steps
1. Locked document: press "Відкрити редагування". Employees and partner companies who signed are asked; it opens when all agree (if you are a signer yourself, your own consent is given at once). A signer may refuse with a reason. People who signed by a link are not asked.
2. Make the changes.
3. Press "Закрити редагування".
4. Check that the new signing requests went out.

## What it does not do
Does not open the type, the template, the number or the registration mode.

"Документ уже не чернетка, тому дія недоступна": the document is already registered or rejected (a signed but unregistered one still counts as a draft). Then these are closed: changing the type, template, registration mode or sender details, blocking, "Автонаправлення" and the stages of rows, rejecting, registering again. "Відкрити редагування" does not bring them back; for a registered document only undoing the registration does -> `../registration/undo-registration.md`.

## What happens by itself and to others
- **Sends a message:** the signers get the request to allow the change.
- The old signatures are collected again. A registered document leaves the state "Зареєстровано" after the first edit of signed content; when everybody has signed again it returns there by itself with the same number, without a second registration.
- If a change breaks signatures of a draft with stages, "Автонаправлення" switches off: send the rows by hand or switch it on again.
- Signatures of people who signed by a link stop counting too: tell them yourself and ask to sign again.

## Limits
none

## Undo
Signatures that were broken do not come back by restoring the old text: sign again. Old versions of files stay (`../files/file-versions.md`).

## Related
- `../signing/signatures-after-change.md`
- `../registration/undo-registration.md`
